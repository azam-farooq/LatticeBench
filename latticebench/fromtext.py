"""Code B: answer all twelve questions from the printed description alone.

This module never sees the integer lattice that produced the text. It reads the same
characters as the language model, works in floating point, and uses other algorithms
than Code A wherever there is a choice:

    nodes, struts     clustering of folded positions and strut mid-points
    networks          connected components of a 12 x 12 x 12 block with periodic faces
    symmetry          matching of rotated mid-points and directions with a k-d tree
    mechanisms        singular values of the compatibility matrix
    rigidity          eigenvalues of the pin-jointed stiffness
    exponent          slope of the welded-joint modulus between two small densities
    stiffest, removal stress-driven Timoshenko frame with several elements per strut
"""
from __future__ import annotations

import math
import re

import numpy as np
import scipy.sparse as sp
from scipy.spatial import cKDTree

from .frame import frame_compliance, modulus, pin_stiffness, quotient_parts
from .lattice import OPS

TOL = 1e-6


class FloatLattice:
    """The minimum that the frame solvers need, built from floating-point data."""

    def __init__(self, nodes, i, j, d):
        self.nodes, self._i, self._j, self._d = nodes, i, j, d
        self.N = 1

    def arrays(self):
        return self._i, self._j, self._d

    @property
    def struts(self):
        return [(None, tuple(v)) for v in self._d]


def _numbers(s):
    return tuple(float(v) for v in s.split(","))


def parse(text):
    title, text = text.split("\n", 1)
    head = re.search(r"\((drawn cell|offset list)\)", title).group(1)
    a = float(re.search(r"\ba = ([\d.]+)", text).group(1))
    r = float(re.search(r"\br = ([\d.]+)", text).group(1))
    pts = {k: np.array(_numbers(v)) / a
           for k, v in re.findall(r"\b([PN]\d+) \(([^)]*)\)", text)}
    struts = {}
    if head == "drawn cell":
        for s, x, y in re.findall(r"\b(S\d+) (P\d+)-(P\d+)", text):
            struts[s] = (pts[x], pts[y])
    else:
        for s, x, y, off in re.findall(r"\b(S\d+) (N\d+)-(N\d+)\(([^)]*)\)", text):
            struts[s] = (pts[x], pts[y] + np.array(_numbers(off)))
    mark = re.search(r"Marked node: ([PN]\d+)", text).group(1)
    axis = "xyz".index(re.search(r"Load axis: ([xyz])", text).group(1))
    gone = re.search(r"Marked strut: (S\d+)", text).group(1)
    dirs = {k: np.array([int(v) for v in t.split()])
            for k, t in re.findall(r"\b([ABCD]) \[([^\]]*)\]", text)}
    return dict(r=r / a, pts=pts, struts=struts, mark=pts[mark], axis=axis, gone=gone, dirs=dirs)


def _fold(x):
    y = np.asarray(x) % 1.0
    return np.where(y > 1 - TOL, 0.0, y)


def _unique(points):
    """Cluster points of the unit torus; returns representatives and the label of each point."""
    tree = cKDTree(np.where(points >= 1, 0, points), boxsize=1.0)
    label = -np.ones(len(points), int)
    reps = []
    for k in range(len(points)):
        if label[k] < 0:
            near = tree.query_ball_point(points[k], 10 * TOL)
            label[near] = len(reps)
            reps.append(points[k])
    return np.array(reps), label


def _build(struts):
    """Distinct struts by mid-point and direction, distinct nodes by position."""
    names = list(struts)
    X = np.array([struts[s][0] for s in names])
    Y = np.array([struts[s][1] for s in names])
    D = Y - X
    mid = _fold((X + Y) / 2)
    _, mlab = _unique(mid)
    keep, group = [], {}
    for k in range(len(names)):
        for q in keep:
            if mlab[q] == mlab[k] and min(np.abs(D[k] - D[q]).max(), np.abs(D[k] + D[q]).max()) < 1e-5:
                group[names[k]] = group[names[q]]
                break
        else:
            group[names[k]] = len(keep)
            keep.append(k)
    ends = np.vstack([_fold(X[keep]), _fold(Y[keep])])
    nodes, lab = _unique(ends)
    n = len(keep)
    return nodes, lab[:n], lab[n:], D[keep], group


def _networks(nodes, i, j, d, block=12):
    n = len(nodes)
    cells = np.array(np.meshgrid(*[range(block)] * 3, indexing="ij")).reshape(3, -1).T
    step = np.rint(nodes[i] + d - nodes[j]).astype(int)      # cell offset of the far end
    code = lambda c: (c[:, 0] * block + c[:, 1]) * block + c[:, 2]
    rows, cols = [], []
    base = code(cells)
    for e in range(len(i)):
        rows.append(base * n + i[e])
        cols.append(code((cells + step[e]) % block) * n + j[e])
    size = n * block ** 3
    g = sp.coo_matrix((np.ones(len(i) * block ** 3), (np.concatenate(rows), np.concatenate(cols))),
                      shape=(size, size))
    return sp.csgraph.connected_components(g, directed=False)[0]


def _symmetry(nodes, i, d):
    mid = _fold(nodes[i] + d / 2)
    tree = cKDTree(mid, boxsize=1.0)
    length = np.round((d ** 2).sum(1), 6)
    values, counts = np.unique(length, return_counts=True)
    anchor = int(np.nonzero(length == values[np.argmin(counts)])[0][0])
    total = 0
    for R in OPS:
        m2, d2 = mid @ R.T, d @ R.T
        for target in np.nonzero(length == length[anchor])[0]:
            q = _fold(m2 + mid[target] - m2[anchor])
            dist, _ = tree.query(q)
            if dist.max() > 1e-5:
                continue
            ok = True
            for e in range(len(d)):
                near = tree.query_ball_point(q[e], 1e-5)
                if not any(min(np.abs(d2[e] - d[k]).max(), np.abs(d2[e] + d[k]).max()) < 1e-5
                           for k in near):
                    ok = False
                    break
            if ok:
                total += 1
                break
    return total


def answers(text):
    """Every quantity behind the twelve answers, from the text alone."""
    q = parse(text)
    nodes, i, j, d, group = _build(q["struts"])
    lat = FloatLattice(nodes, i, j, d)
    b, n = len(i), len(nodes)
    far = _fold(nodes[i] + d)
    mark = _fold(q["mark"])

    def close(p):
        w = np.abs(p - mark)
        return (np.minimum(w, 1 - w).max(1) < 1e-5)

    coord = int(close(_fold(nodes[i])).sum() + close(far).sum())
    l = np.linalg.norm(d, axis=1)
    C = np.zeros((b, 3 * n))
    for e in range(b):
        C[e, 3 * j[e]:3 * j[e] + 3] += d[e] / l[e]
        C[e, 3 * i[e]:3 * i[e] + 3] -= d[e] / l[e]
    sv = np.linalg.svd(C, compute_uv=False)
    rank = int((sv > 1e-9 * max(1.0, sv.max())).sum())
    w = np.linalg.eigvalsh(pin_stiffness(lat) / l.sum())
    parts = quotient_parts(lat)
    k = q["axis"]
    ax = np.eye(3)[k]
    radius = lambda rho, length: math.sqrt(rho / (math.pi * length))
    e1, e2 = (modulus(frame_compliance(lat, radius(rho, l.sum()), 1, parts), ax)
              for rho in (1e-5, 1e-4))
    slope = math.log(e2 / e1) / math.log(10.0)
    r1 = radius(0.01, l.sum())
    S = frame_compliance(lat, r1, 3, parts)
    E = {letter: modulus(S, v) for letter, v in q["dirs"].items()}
    e_full = modulus(S, ax)
    keep = np.array([e for e in range(b) if e != group[q["gone"]]])
    cut = FloatLattice(nodes, i[keep], j[keep], d[keep])
    left = np.unique(np.r_[cut._i, cut._j])
    new = {v: u for u, v in enumerate(left)}
    cut = FloatLattice(nodes[left], np.array([new[v] for v in cut._i]),
                       np.array([new[v] for v in cut._j]), cut._d)
    ratio = modulus(frame_compliance(cut, r1, 3, quotient_parts(cut), soft=1e-12), ax) / e_full
    return dict(nodes=n, struts=b, coord=coord, density=100 * math.pi * q["r"] ** 2 * l.sum(),
                networks=_networks(nodes, i, j, d), symmetry=_symmetry(nodes, i, d),
                maxwell=b - 3 * n + 3, mechanisms=3 * n - 3 - rank,
                rigid=bool(w.min() > 1e-9), slope=slope, E=E, ratio=float(ratio))
