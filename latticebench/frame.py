"""Effective elasticity of periodic lattices with welded joints.

Two separate solvers are given.

frame_stiffness   (Code A)  One Euler-Bernoulli beam per strut, strain-driven, with the
                            periodic unknowns eliminated by static condensation.
frame_compliance  (Code B)  Timoshenko beams, several per strut, stress-driven, with the
                            six macroscopic strains kept as unknowns of a sparse system.

Lengths are in units of the cell edge a, stresses in units of the solid modulus E_s.
"""
from __future__ import annotations

import math
import warnings

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from .lattice import total_length

NU = 0.3

# engineering strain vector (xx, yy, zz, yz, xz, xy) -> displacement of the strut end
def _strain_map(L):
    x, y, z = L
    return np.array([[x, 0, 0, 0, z / 2, y / 2],
                     [0, y, 0, z / 2, 0, x / 2],
                     [0, 0, z, y / 2, x / 2, 0]])


def _axes(L):
    l = np.linalg.norm(L)
    e1 = L / l
    ref = np.array([0.0, 0.0, 1.0]) if abs(e1[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    e2 = np.cross(ref, e1)
    e2 /= np.linalg.norm(e2)
    return l, np.array([e1, e2, np.cross(e1, e2)])


def _beam(l, r, nu=NU, shear=False):
    """12 x 12 stiffness of a round beam with modulus 1 (local axes, u then rotation)."""
    A = math.pi * r ** 2
    I = math.pi * r ** 4 / 4
    G = 1 / (2 * (1 + nu))
    J = 2 * I
    phi = 0.0
    if shear:
        kappa = 6 * (1 + nu) / (7 + 6 * nu)
        phi = 12 * I / (kappa * G * A * l ** 2)
    a = 12 * I / (l ** 3 * (1 + phi))
    b = 6 * I / (l ** 2 * (1 + phi))
    c = (4 + phi) * I / (l * (1 + phi))
    d = (2 - phi) * I / (l * (1 + phi))
    k = np.zeros((12, 12))
    k[0, 0] = k[6, 6] = A / l
    k[0, 6] = k[6, 0] = -A / l
    k[3, 3] = k[9, 9] = G * J / l
    k[3, 9] = k[9, 3] = -G * J / l
    # bending in the 1-2 plane: v = dof 1, rotation about axis 3 = dof 5
    for v, t, s in ((1, 5, 1.0), (2, 4, -1.0)):
        k[v, v] = k[v + 6, v + 6] = a
        k[v, v + 6] = k[v + 6, v] = -a
        k[v, t] = k[t, v] = s * b
        k[v, t + 6] = k[t + 6, v] = s * b
        k[v + 6, t] = k[t, v + 6] = -s * b
        k[v + 6, t + 6] = k[t + 6, v + 6] = -s * b
        k[t, t] = k[t + 6, t + 6] = c
        k[t, t + 6] = k[t + 6, t] = d
    return k


def radius_for(lat, density):
    """Strut radius (in cell edges) that gives a first-order relative density."""
    return math.sqrt(density / (math.pi * total_length(lat)))


def frame_stiffness(lat, r):
    """Code A: 6 x 6 effective stiffness C / E_s for strut radius r."""
    i, j, d = lat.arrays()
    n = len(lat.nodes)
    K = np.zeros((6 * n, 6 * n))
    F = np.zeros((6 * n, 6))
    W = np.zeros((6, 6))
    for e in range(len(i)):
        L = d[e] / lat.N
        l, Q = _axes(L)
        T = np.kron(np.eye(4), Q)
        k = T.T @ _beam(l, r) @ T
        dof = np.r_[6 * i[e]:6 * i[e] + 6, 6 * j[e]:6 * j[e] + 6]
        H = np.zeros((12, 6))
        H[6:9] = _strain_map(L)
        np.add.at(K, (dof[:, None], dof[None, :]), k)
        np.add.at(F, dof, k @ H)
        W += H.T @ k @ H
    w, V = np.linalg.eigh(K)
    keep = w > w[-1] * 1e-13
    X = V[:, keep] @ ((V[:, keep].T @ F) / w[keep][:, None])
    C = W - F.T @ X
    return (C + C.T) / 2


def frame_compliance(lat, r, elements=3, groups=None, soft=0.0):
    """Code B: 6 x 6 effective compliance S * E_s from unit macroscopic stresses.

    A tiny stiffness `soft` on the six strains keeps the system solvable when the lattice
    carries no load in some direction; the compliance of that direction is then huge."""
    i, j, d = lat.arrays()
    n, b = len(lat.nodes), len(i)
    total = n + b * (elements - 1)
    size = 6 * total + 6
    rows, cols, vals = [], [], []
    for e in range(b):
        L = d[e] / lat.N
        l, Q = _axes(L)
        T = np.kron(np.eye(4), Q)
        k = T.T @ _beam(l / elements, r, shear=True) @ T
        chain = [i[e]] + [n + e * (elements - 1) + q for q in range(elements - 1)] + [j[e]]
        for q in range(elements):
            dof = np.r_[6 * chain[q]:6 * chain[q] + 6, 6 * chain[q + 1]:6 * chain[q + 1] + 6,
                        6 * total:6 * total + 6]
            G = np.zeros((12, 18))
            G[:, :12] = np.eye(12)
            if q == elements - 1:                      # the last piece reaches the periodic copy
                G[6:9, 12:] = _strain_map(L)
            ke = G.T @ k @ G
            rows.append(np.repeat(dof, 18))
            cols.append(np.tile(dof, 18))
            vals.append(ke.ravel())
    K = sp.coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                      shape=(size, size)).tocsc()
    # hold one node of every separate network against translation
    fixed = []
    for part in (groups or [[0]]):
        fixed += [6 * part[0], 6 * part[0] + 1, 6 * part[0] + 2]
    free = np.setdiff1d(np.arange(size), fixed)
    if soft:
        K = K + sp.diags(np.r_[np.zeros(6 * total), np.full(6, soft)]).tocsc()
    rhs = np.zeros((size, 6))
    rhs[6 * total:, :] = np.eye(6)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", spla.MatrixRankWarning)
        sol = spla.spsolve(K[free][:, free], rhs[free])
    if soft and not np.isfinite(sol).all():
        # Without the marked strut a finite piece can come loose. It carries no load but may turn
        # freely, so the system has no unique solution. Very weak springs hold such a piece.
        weak = K + sp.diags(np.full(size, soft)).tocsc()
        sol = spla.spsolve(weak[free][:, free], rhs[free])
    if not np.isfinite(sol).all():
        raise ValueError("The frame equations have no unique solution.")
    full = np.zeros((size, 6))
    full[free] = sol
    S = full[6 * total:, :]
    return (S + S.T) / 2


def quotient_parts(lat):
    """Node indices of each connected part of the quotient graph."""
    i, j, _ = lat.arrays()
    n = len(lat.nodes)
    g = sp.coo_matrix((np.ones(len(i)), (i, j)), shape=(n, n))
    k, lab = sp.csgraph.connected_components(g, directed=False)
    return [list(np.nonzero(lab == q)[0]) for q in range(k)]


def modulus(S, direction):
    """Young's modulus along a direction from a compliance matrix."""
    n = np.asarray(direction, float)
    n = n / np.linalg.norm(n)
    v = np.array([n[0] ** 2, n[1] ** 2, n[2] ** 2, n[1] * n[2], n[0] * n[2], n[0] * n[1]])
    return 1.0 / float(v @ S @ v)


def pin_stiffness(lat, area=1.0):
    """Stiffness of the pin-jointed lattice, divided by strut area (floating point)."""
    i, j, d = lat.arrays()
    n, b = len(lat.nodes), len(i)
    L = d / lat.N
    l = np.linalg.norm(L, axis=1)
    C = np.zeros((b, 3 * n))
    for e in range(b):
        C[e, 3 * j[e]:3 * j[e] + 3] += L[e] / l[e]
        C[e, 3 * i[e]:3 * i[e] + 3] -= L[e] / l[e]
    x, y, z = (L / np.sqrt(l)[:, None]).T
    B = np.stack([x * x, y * y, z * z, y * z, x * z, x * y], axis=1)
    k = np.sqrt(area / l)
    Ck, Bk = C * k[:, None], B * k[:, None]
    U, w, _ = np.linalg.svd(Ck, full_matrices=False)
    U = U[:, w > w.max() * 1e-10] if w.max() > 0 else U[:, :0]
    Bp = Bk - U @ (U.T @ Bk)
    return Bp.T @ Bp
