#!/usr/bin/env python3
"""LatticeBench solver.

Run inside this folder:  python3 solve.py
Reads  lattices.md  and  numbers.md  (same folder as this script) and writes
       answers_lattices.jsonl  and  answers_numbers.jsonl

Method, in short:
  * Each drawn cell is reduced to its distinct nodes (points taken mod the cell)
    and distinct struts (translation classes of segments), with long struts split
    at any node lying on them.  The result is a periodic graph: a quotient graph
    per cell plus an integer "voltage" on every strut.
  * Topology (nodes, struts, coordination, networks, cube symmetry, Maxwell
    count, mechanisms) comes from that graph.
  * Stiffness uses a periodic Euler-Bernoulli frame (welded joints, 6 DOF per
    node, affine strain plus periodic fluctuation, condensed by a Schur
    complement).  Pin-jointed stiffness (axial struts only, nodes relaxed)
    gives the rigidity test and the stretch/bending-dominated check.
"""
import os
import re
import sys
import math
import json
import itertools
from collections import defaultdict, deque

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SCALE = 10 ** 6      # rounding grid for coordinates given in units of a
NU = 0.3             # Poisson ratio of the solid
AX = {"x": 0, "y": 1, "z": 2}
NEXT = {"x": "y", "y": "z", "z": "x"}


def _eps_basis():
    """Six basis strains p = (e11, e22, e33, g23, g13, g12), engineering shears."""
    basis = []
    for k in range(6):
        e = np.zeros((3, 3))
        if k < 3:
            e[k, k] = 1.0
        else:
            i, j = {3: (1, 2), 4: (0, 2), 5: (0, 1)}[k]
            e[i, j] = e[j, i] = 0.5
        basis.append(e)
    return basis


EPS = _eps_basis()


# ----------------------------------------------------------------- parsing
def parse_file(path):
    text = open(path, encoding="utf-8").read()
    lattices = []
    for blk in text.split("### Lattice ")[1:]:
        head = blk.splitlines()[0]
        lid = head.split()[0]
        if "drawn cell" not in head:
            raise ValueError(f"{lid}: only 'drawn cell' descriptions are handled")
        ma = re.search(r"a = ([\d.]+)[^,\n]*, r = ([\d.]+)", blk)
        a, r = float(ma.group(1)), float(ma.group(2))
        pts = {}
        for k, x, y, z in re.findall(r"P(\d+) \(([-\d.]+), ([-\d.]+), ([-\d.]+)\)", blk):
            pts[int(k)] = np.array([float(x), float(y), float(z)]) / a
        struts = {}
        sline = re.search(r"Struts: (.*)", blk).group(1)
        for k, p, q in re.findall(r"S(\d+) P(\d+)-P(\d+)", sline):
            struts[int(k)] = (int(p), int(q))
        mn = re.search(r"Marked node: P(\d+)", blk)
        ms = re.search(r"Marked strut: S(\d+)", blk)
        ld = re.search(r"Load axis: ([xyz])", blk)
        dirs = {lab: np.array([float(v) for v in vec.split()])
                for lab, vec in re.findall(r"([ABCD]) \[([^\]]*)\]", blk)}
        lattices.append(dict(id=lid, r=r / a, pts=pts, struts=struts,
                             marked_node=int(mn.group(1)) if mn else None,
                             marked_strut=int(ms.group(1)) if ms else None,
                             load=ld.group(1) if ld else None,
                             dirs=dirs))
    return lattices


# ------------------------------------------------- canonical periodic keys
def qpos(v):
    q = np.round(np.asarray(v, float) * SCALE).astype(np.int64) % SCALE
    return tuple(int(x) for x in q)


def qvec(v):
    return tuple(int(x) for x in np.round(np.asarray(v, float) * SCALE).astype(np.int64))


def seg_key(P, Q):
    """Translation-class key of the segment P-Q (orientation free)."""
    P = np.asarray(P, float)
    Q = np.asarray(Q, float)
    return min((qpos(P), qvec(Q - P)), (qpos(Q), qvec(P - Q)))


def dedupe(segs):
    seen, out = set(), []
    for P, Q in segs:
        if np.linalg.norm(Q - P) < 1e-9:
            continue
        k = seg_key(P, Q)
        if k in seen:
            continue
        seen.add(k)
        out.append((P, Q))
    return out


def split_at_nodes(segs, cpos):
    """Split a strut at every node lying in its interior (a node is a joint)."""
    shifts = [np.array(s, float) for s in itertools.product([-1, 0, 1], repeat=3)]
    out = []
    for P, Q in segs:
        D = Q - P
        L2 = D @ D
        found = []
        for c in cpos:
            for n in shifts:
                X = c + n
                t = (X - P) @ D / L2
                if 1e-9 < t < 1 - 1e-9 and np.linalg.norm(P + t * D - X) < 1e-7:
                    found.append((t, X))
        found.sort(key=lambda z: z[0])
        chain = [P] + [X for _, X in found] + [Q]
        out.extend((chain[k], chain[k + 1]) for k in range(len(chain) - 1))
    return out


def overlap_pairs(segs):
    """Collinear, partly overlapping struts from different classes (diagnostic)."""
    bad = []
    shifts = [np.array(s, float) for s in itertools.product([-1, 0, 1], repeat=3)]
    for ai, (P1, Q1) in enumerate(segs):
        D1 = Q1 - P1
        L1 = np.linalg.norm(D1)
        u = D1 / L1
        for bi, (P2, Q2) in enumerate(segs):
            if bi == ai:
                continue
            for n in shifts:
                P2s, Q2s = P2 + n, Q2 + n
                if (np.linalg.norm(np.cross(u, P2s - P1)) > 1e-7 or
                        np.linalg.norm(np.cross(u, Q2s - P1)) > 1e-7):
                    continue
                t2 = (P2s - P1) @ u / L1
                t3 = (Q2s - P1) @ u / L1
                lo, hi = sorted([t2, t3])
                if min(hi, 1.0) - max(lo, 0.0) > 1e-7:
                    bad.append((ai, bi))
                    break
    return bad


def build(L):
    """Distinct nodes, distinct struts and the periodic graph of one lattice."""
    pts = L["pts"]
    classes = sorted({qpos(P) for P in pts.values()})
    cidx = {c: i for i, c in enumerate(classes)}
    cpos = [np.array(c, float) / SCALE for c in classes]
    N = len(classes)
    orig = {lab: (pts[p], pts[q]) for lab, (p, q) in L["struts"].items()}
    segs0 = dedupe([orig[lab] for lab in sorted(orig)])
    segs1 = dedupe(split_at_nodes(segs0, cpos))
    edges = []
    for P, Q in segs1:
        i, j = cidx[qpos(P)], cidx[qpos(Q)]
        nP = np.round(P - cpos[i])
        nQ = np.round(Q - cpos[j])
        assert np.allclose(P - cpos[i], nP, atol=1e-6)
        assert np.allclose(Q - cpos[j], nQ, atol=1e-6)
        edges.append(dict(i=i, j=j, P=P, Q=Q, v=(nQ - nP).astype(int)))
    used = set()
    for e in edges:
        used.update([e["i"], e["j"]])
    diag = dict(N=N, listed=len(orig), dedup=len(segs0), B=len(edges),
                splits=len(segs1) - len(segs0), isolated=N - len(used),
                overlaps=len(overlap_pairs(segs1)))
    return dict(N=N, cidx=cidx, cpos=cpos, orig=orig, segs=segs1,
                edges=edges, diag=diag)


def edges_on_segment(edges, P0, Q0):
    """Indices of the strut classes that the marked strut P0-Q0 belongs to.

    A class counts if one of its periodic copies lies on P0-Q0 (both ends inside it),
    so the marked strut's own periodic copies are all removed with it."""
    D = Q0 - P0
    L2 = D @ D
    shifts = [np.array(s, float) for s in itertools.product([-1, 0, 1], repeat=3)]
    out = []
    for idx, e in enumerate(edges):
        hit = False
        for n in shifts:
            ok = True
            for X in (e["P"] + n, e["Q"] + n):
                t = (X - P0) @ D / L2
                if t < -1e-9 or t > 1 + 1e-9 or np.linalg.norm(P0 + t * D - X) > 1e-7:
                    ok = False
                    break
            if ok:
                hit = True
                break
        if hit:
            out.append(idx)
    return out


# ------------------------------------------------------------ topology
def networks(N, edges):
    """Separate networks of the infinite lattice = sum over quotient components
    of the index of the holonomy lattice (cycle voltages) in Z^3."""
    adj = defaultdict(list)
    for idx, e in enumerate(edges):
        adj[e["i"]].append((e["j"], e["v"], idx))
        adj[e["j"]].append((e["i"], -e["v"], idx))
    pot, comp, tree = {}, {}, set()
    ncomp = 0
    for s in range(N):
        if s in pot:
            continue
        pot[s] = np.zeros(3, dtype=int)
        comp[s] = ncomp
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w, v, idx in adj[u]:
                if w not in pot:
                    pot[w] = pot[u] + v
                    comp[w] = ncomp
                    tree.add(idx)
                    dq.append(w)
        ncomp += 1
    cycles = defaultdict(list)
    for idx, e in enumerate(edges):
        if idx in tree:
            continue
        cycles[comp[e["i"]]].append(pot[e["i"]] + e["v"] - pot[e["j"]])
    total, infinite, per = 0, False, []
    for cc in range(ncomp):
        vecs = np.array(cycles[cc], dtype=float) if cycles[cc] else np.zeros((0, 3))
        rk = np.linalg.matrix_rank(vecs) if len(vecs) else 0
        if rk < 3:
            infinite = True
            per.append("inf")
            continue
        g = 0
        for a, b, c in itertools.combinations(range(len(vecs)), 3):
            g = math.gcd(g, abs(int(round(np.linalg.det(vecs[[a, b, c]])))))
        per.append(g)
        total += g
    return (None if infinite else total), per


SIGNED_PERMS = []
for _perm in itertools.permutations(range(3)):
    for _signs in itertools.product([1, -1], repeat=3):
        _M = np.zeros((3, 3))
        for _row, _col in enumerate(_perm):
            _M[_row, _col] = _signs[_row]
        SIGNED_PERMS.append(_M)


def count_symmetry(segs, cpos):
    """Cube operations g (48) for which some translation t maps the lattice onto itself."""
    keys = {seg_key(P, Q) for P, Q in segs}
    count = 0
    for g in SIGNED_PERMS:
        g0 = g @ cpos[0]
        ok_any = False
        for c in cpos:
            t = c - g0
            if all(seg_key(g @ P + t, g @ Q + t) in keys for P, Q in segs):
                ok_any = True
                break
        count += ok_any
    return count


def compat_matrix(N, edges):
    """Rows: strut elongation under node displacements, cell fixed."""
    rows = []
    for e in edges:
        d = e["Q"] - e["P"]
        ex = d / np.linalg.norm(d)
        row = np.zeros(3 * N)
        row[3 * e["j"]:3 * e["j"] + 3] += ex
        row[3 * e["i"]:3 * e["i"] + 3] -= ex
        rows.append(row)
    return np.array(rows)


# ------------------------------------------------------------ stiffness
def pin_C(N, edges, area):
    """Pin-jointed effective stiffness (Voigt, engineering shears), nodes relaxed.

    Energy = 1/2 * sum_e k_e (A u + B p)_e^2, with u the periodic node displacements.
    Minimising over u is an orthogonal projection, done by SVD for stability:
    C = M2^T (I - P_range(M1)) M2, with M1 = sqrt(k) A and M2 = sqrt(k) B.
    """
    nd = 3 * N
    M1 = np.zeros((len(edges), nd))
    M2 = np.zeros((len(edges), 6))
    for t, e in enumerate(edges):
        d = e["Q"] - e["P"]
        L = np.linalg.norm(d)
        ex = d / L
        s = math.sqrt(area / L)
        M1[t, 3 * e["j"]:3 * e["j"] + 3] += s * ex
        M1[t, 3 * e["i"]:3 * e["i"] + 3] -= s * ex
        M2[t] = s * np.array([ex @ ek @ d for ek in EPS])
    U, sv, _ = np.linalg.svd(M1, full_matrices=False)
    keep = sv > 1e-9 * max(sv.max(), 1e-300)
    Uk = U[:, keep]
    R = M2 - Uk @ (Uk.T @ M2)
    Cp = R.T @ R                     # Hessian of the energy (energy = 1/2 p^T C p)
    scale = float(np.sum(M2 * M2))   # absolute stiffness scale of the struts
    return 0.5 * (Cp + Cp.T), scale


def beam_local(L, E, G, A, I, J):
    K = np.zeros((12, 12))
    k = E * A / L
    idx = [0, 6]
    K[np.ix_(idx, idx)] += k * np.array([[1, -1], [-1, 1]])
    k = G * J / L
    idx = [3, 9]
    K[np.ix_(idx, idx)] += k * np.array([[1, -1], [-1, 1]])
    k = E * I / L ** 3
    idx = [1, 5, 7, 11]
    K[np.ix_(idx, idx)] += k * np.array([
        [12, 6 * L, -12, 6 * L],
        [6 * L, 4 * L * L, -6 * L, 2 * L * L],
        [-12, -6 * L, 12, -6 * L],
        [6 * L, 2 * L * L, -6 * L, 4 * L * L]])
    idx = [2, 4, 8, 10]
    K[np.ix_(idx, idx)] += k * np.array([
        [12, -6 * L, -12, -6 * L],
        [-6 * L, 4 * L * L, 6 * L, 2 * L * L],
        [-12, 6 * L, 12, 6 * L],
        [-6 * L, 2 * L * L, 6 * L, 4 * L * L]])
    return K


def frame_C(N, edges, r, E=1.0):
    """Welded periodic frame. Cell side a = 1, solid modulus E. Returns 6x6 C (per unit volume)."""
    G = E / (2 * (1 + NU))
    A = math.pi * r * r
    I = math.pi * r ** 4 / 4
    J = 2 * I
    nd = 6 * N
    Kg = np.zeros((nd, nd))
    Fc = np.zeros((nd, 6))
    Ka = np.zeros((6, 6))
    active = set()
    for e in edges:
        i, j, P, Q = e["i"], e["j"], e["P"], e["Q"]
        active.update([i, j])
        d = Q - P
        L = np.linalg.norm(d)
        ex = d / L
        t = np.array([0.0, 0.0, 1.0]) if abs(ex[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
        ey = np.cross(t, ex)
        ey /= np.linalg.norm(ey)
        ez = np.cross(ex, ey)
        R = np.vstack([ex, ey, ez])
        T = np.kron(np.eye(4), R)
        Kge = T.T @ beam_local(L, E, G, A, I, J) @ T
        M = np.zeros((12, 6))
        for k, ek in enumerate(EPS):
            M[0:3, k] = ek @ P          # affine displacement of end i (cell 0)
            M[6:9, k] = ek @ Q          # affine displacement of end j (periodic image)
        Pm = np.zeros((12, nd))
        Pm[0:6, 6 * i:6 * i + 6] = np.eye(6)
        Pm[6:12, 6 * j:6 * j + 6] = np.eye(6)
        Kg += Pm.T @ Kge @ Pm
        Fc += Pm.T @ Kge @ M
        Ka += M.T @ Kge @ M
    act = sorted(active)
    pin = act[0]                       # remove the 3 translations of the periodic fluctuation
    keep = [6 * n + c for n in act for c in range(6) if not (n == pin and c < 3)]
    keep = np.array(keep)
    Kr = Kg[np.ix_(keep, keep)]
    Fr = Fc[keep]
    X = np.linalg.solve(Kr, Fr)
    Ct = Ka - Fr.T @ X
    return 0.5 * (Ct + Ct.T)


def self_test():
    """Simple cubic: E_z = rho/3 (stretch only), nu = 0, at any density."""
    pts = {1: np.array([0., 0, 0]), 2: np.array([1., 0, 0]),
           3: np.array([0., 1, 0]), 4: np.array([0., 0, 1])}
    L = dict(pts=pts, struts={1: (1, 2), 2: (1, 3), 3: (1, 4)}, r=0.1,
             marked_node=None, marked_strut=None, load="z", dirs={})
    G = build(L)
    sumL = sum(np.linalg.norm(e["Q"] - e["P"]) for e in G["edges"])
    rho = 0.01
    r = math.sqrt(rho / (math.pi * sumL))
    C = frame_C(G["N"], G["edges"], r)
    S = np.linalg.inv(C)
    E = 1 / S[2, 2] * 1e6
    nu = -S[0, 2] / S[2, 2]
    ok = abs(E - rho / 3 * 1e6) / (rho / 3 * 1e6) < 0.01 and abs(nu) < 1e-6
    print(f"self-test simple cubic: E_z = {E:.1f} (expect {rho/3*1e6:.1f}), nu = {nu:.2e}, "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ------------------------------------------------------- lattice analysis
def in_range(Cp, vec, scale=None):
    """Is vec in the range of the symmetric matrix Cp? scale = absolute size to compare with."""
    w, V = np.linalg.eigh(Cp)
    ref = scale if scale is not None else max(np.abs(w).max(), 1e-300)
    keep = w > 1e-9 * ref
    Vk = V[:, keep]
    res = vec - Vk @ (Vk.T @ vec)
    return np.linalg.norm(res) < 1e-6 * np.linalg.norm(vec)


def density_radius(rho, sumL):
    return math.sqrt(rho / (math.pi * sumL))


def modulus_along(C, w):
    """Effective 1/(w^T S w) for stress sigma = w (Voigt). Zero if that stress cannot be carried."""
    if not in_range(C, w):
        return 0.0
    Sp = np.linalg.pinv(C, rcond=1e-12)
    return 1.0 / float(w @ Sp @ w)


def poisson_under_axial(C, k, kn):
    """-eps_next/eps_load under uniaxial stress along k (sides free)."""
    Sp = np.linalg.pinv(C, rcond=1e-12)
    return -Sp[kn, k] / Sp[k, k]


def analyse_lattice(L):
    G = build(L)
    N, edges, cidx, segs, cpos = G["N"], G["edges"], G["cidx"], G["segs"], G["cpos"]
    b, j = len(edges), N
    m = cidx[qpos(L["pts"][L["marked_node"]])]
    coord = sum(int(e["i"] == m) + int(e["j"] == m) for e in edges)
    sumL = sum(np.linalg.norm(e["Q"] - e["P"]) for e in edges)
    density = 100 * math.pi * L["r"] ** 2 * sumL
    netw, netper = networks(N, edges)
    sym = count_symmetry(segs, cpos)
    maxwell = b - 3 * j + 3
    rank = np.linalg.matrix_rank(compat_matrix(N, edges))
    mech = 3 * N - rank - 3
    Cp, scale = pin_C(N, edges, 1.0)
    wp = np.linalg.eigvalsh(Cp)
    rigid_ratio = wp[0] / scale                     # ~0 if some affine strain is free
    rigid = rigid_ratio > 1e-9
    kload = AX[L["load"]]
    # uniaxial stress along the load axis must be carried by pin-jointed struts
    stretch_dom = in_range(Cp, np.eye(6)[kload], scale)
    # frame stiffness at 1 % and 2 % relative density
    r1 = density_radius(0.01, sumL)
    r2 = density_radius(0.02, sumL)
    C1 = frame_C(N, edges, r1)
    C2 = frame_C(N, edges, r2)
    E1 = modulus_along(C1, np.eye(6)[kload])
    E2 = modulus_along(C2, np.eye(6)[kload])
    n_frame = math.log2(E2 / E1)
    # directional moduli at 1 %: sigma = n (x) n, Voigt vector w
    Edir = {}
    for lab, vec in L["dirs"].items():
        nv = vec / np.linalg.norm(vec)
        w = np.array([nv[0] ** 2, nv[1] ** 2, nv[2] ** 2, nv[1] * nv[2], nv[0] * nv[2], nv[0] * nv[1]])
        Edir[lab] = modulus_along(C1, w)
    labs = sorted(Edir)
    emax = max(Edir.values())
    emin = min(Edir.values())
    spread = (emax - emin) / emax
    stiffest = "E" if spread <= 0.10 else max(labs, key=lambda k: Edir[k])
    # removal of the marked strut class (all periodic copies)
    rm_idx = edges_on_segment(edges, *G["orig"][L["marked_strut"]])
    edges_rm = [e for t, e in enumerate(edges) if t not in rm_idx]
    C_rm = frame_C(N, edges_rm, r1)
    E_rm = modulus_along(C_rm, np.eye(6)[kload])
    removal_pct = 100 * E_rm / E1
    return dict(id=L["id"], nodes=N, struts=b, coord=coord, density=density,
                networks=netw, networks_per=netper, symmetry=sym, maxwell=maxwell,
                mech=mech, rigid=rigid, rigid_ratio=rigid_ratio,
                stretch_dom=stretch_dom, n_frame=n_frame, Edir=Edir,
                spread=spread, stiffest=stiffest, removal_pct=removal_pct,
                diag=G["diag"], E1=E1, rm_count=len(rm_idx))


def analyse_number(L):
    G = build(L)
    N, edges = G["N"], G["edges"]
    sumL = sum(np.linalg.norm(e["Q"] - e["P"]) for e in edges)
    r1 = density_radius(0.01, sumL)
    C1 = frame_C(N, edges, r1)
    k = AX[L["load"]]
    kn = AX[NEXT[L["load"]]]
    E1 = modulus_along(C1, np.eye(6)[k])
    nu = poisson_under_axial(C1, k, kn)
    rm_idx = edges_on_segment(edges, *G["orig"][L["marked_strut"]])
    edges_rm = [e for t, e in enumerate(edges) if t not in rm_idx]
    E_rm = modulus_along(frame_C(N, edges_rm, r1), np.eye(6)[k])
    share = 100 * E_rm / E1
    return dict(id=L["id"], modulus_micro=E1 * 1e6, poisson=nu, share=share,
                diag=G["diag"], rm_count=len(rm_idx))


def conf_lattice(R):
    """Confidence in percent for each of the 12 answers."""
    dg = R["diag"]
    clean = dg["overlaps"] == 0 and dg["splits"] == 0 and dg["isolated"] == 0
    ex = 96 if clean else 80
    cf = [ex, ex, ex, 95, ex, ex, 97, 90]
    # rigidity: the pin matrix is clearly singular or clearly regular
    cf.append(85 if (R["rigid_ratio"] < 1e-12 or R["rigid_ratio"] > 1e-5) else 55)
    # exponent: frame and pin-level criterion must agree
    n_pin = 1 if R["stretch_dom"] else 2
    agree = abs(R["n_frame"] - n_pin) < 0.3
    cf.append(85 if agree else 55)
    # stiffest direction
    if R["stiffest"] == "E":
        cf.append(int(np.clip(55 + 300 * abs(R["spread"] - 0.10), 55, 92)))
    else:
        vals = sorted(R["Edir"].values(), reverse=True)
        gap = vals[0] / vals[1] - 1
        cf.append(int(np.clip(55 + 150 * gap, 55, 92)))
    # removal category
    d = min(abs(R["removal_pct"] - 95), abs(R["removal_pct"] - 50), abs(R["removal_pct"] - 10))
    cf.append(int(np.clip(55 + 4 * d, 55, 92)))
    return cf


def answer_lattice(R):
    cats = R["removal_pct"]
    if cats > 95:
        rem = "A"
    elif cats >= 50:
        rem = "B"
    elif cats >= 10:
        rem = "C"
    else:
        rem = "D"
    n_pin = 1 if R["stretch_dom"] else 2
    ans = [int(R["nodes"]), int(R["struts"]), int(R["coord"]), round(float(R["density"]), 2),
           int(R["networks"]) if R["networks"] is not None else "infinite",
           int(R["symmetry"]), int(R["maxwell"]), int(R["mech"]),
           "yes" if R["rigid"] else "no", int(n_pin), R["stiffest"], rem]
    return ans


def main():
    print("self-test:", "PASS" if self_test() else "FAIL")
    lat = parse_file(os.path.join(HERE, "lattices.md"))
    out_l = []
    for L in lat:
        R = analyse_lattice(L)
        ans = answer_lattice(R)
        conf = conf_lattice(R)
        dg = R["diag"]
        print(f"{L['id']}: N={R['nodes']} B={R['struts']} splits={dg['splits']} "
              f"overlaps={dg['overlaps']} isolated={dg['isolated']} nets={R['networks_per']} "
              f"rigid_ratio={R['rigid_ratio']:.2e} nfr={R['n_frame']:.3f} "
              f"stretch={R['stretch_dom']} dirE={ {k: round(v*1e6,1) for k,v in R['Edir'].items()} } "
              f"removal={R['removal_pct']:.1f}% ans={ans}", file=sys.stderr)
        out_l.append({"id": L["id"], "ans": ans, "conf": conf})
    with open(os.path.join(HERE, "answers_lattices.jsonl"), "w", encoding="utf-8") as f:
        for row in out_l:
            f.write(json.dumps(row) + "\n")

    nums = parse_file(os.path.join(HERE, "numbers.md"))
    out_n = []
    for L in nums:
        R = analyse_number(L)
        mod = round(float(R["modulus_micro"]), 1)
        nu = round(float(R["poisson"]), 3)
        sh = round(float(R["share"]), 1)
        dg = R["diag"]
        # confidence: frame-model answers; share is safer when far from the 5-point bands
        share_conf = 85 if (R["share"] > 97 or R["share"] < 3) else 78
        conf = [85, 88, share_conf]
        if dg["splits"] or dg["overlaps"] or dg["isolated"]:
            conf = [70, 75, 65]
        print(f"{L['id']}: E={mod} nu={nu} share={sh} rm_count={R['rm_count']} "
              f"splits={dg['splits']} overlaps={dg['overlaps']}", file=sys.stderr)
        out_n.append({"id": L["id"], "ans": [mod, nu, sh], "conf": conf})
    with open(os.path.join(HERE, "answers_numbers.jsonl"), "w", encoding="utf-8") as f:
        for row in out_n:
            f.write(json.dumps(row) + "\n")


if __name__ == "__main__":
    main()
