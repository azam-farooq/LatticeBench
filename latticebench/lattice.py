"""Periodic strut lattices on an integer grid.

Every lattice has a cubic cell whose edge is N grid units (N = 4 unless stated),
so that all node positions and strut vectors are integers and every topological
quantity can be computed without rounding.

A strut is stored exactly once as a pair (p, d):
    p  start node, reduced to the cell [0, N)^3
    d  integer vector from p to the other end (it may leave the cell)
The strut and its reverse (p + d, -d) are the same strut, and the smaller of the
two tuples is the stored form.
"""
from __future__ import annotations

import itertools
import math
from dataclasses import dataclass

import numpy as np

# The 48 symmetry operations of a cube: signed permutation matrices.
OPS = []
for _perm in itertools.permutations(range(3)):
    for _sign in itertools.product((1, -1), repeat=3):
        _m = np.zeros((3, 3), dtype=int)
        for _row, _col in enumerate(_perm):
            _m[_row, _col] = _sign[_row]
        OPS.append(_m)
OPS = np.array(OPS)


def canon(p, d, N):
    """Return the stored form of the strut that starts at p with vector d."""
    p0 = (int(p[0]) % N, int(p[1]) % N, int(p[2]) % N)
    d0 = (int(d[0]), int(d[1]), int(d[2]))
    p1 = ((p0[0] + d0[0]) % N, (p0[1] + d0[1]) % N, (p0[2] + d0[2]) % N)
    d1 = (-d0[0], -d0[1], -d0[2])
    return min((p0, d0), (p1, d1))


@dataclass(frozen=True)
class Lattice:
    N: int
    struts: tuple
    name: str = ""

    @staticmethod
    def make(struts, N=4, name=""):
        return Lattice(N, tuple(sorted({canon(p, d, N) for p, d in struts})), name)

    @property
    def nodes(self):
        found = set()
        for p, d in self.struts:
            found.add(p)
            found.add(tuple((p[k] + d[k]) % self.N for k in range(3)))
        return tuple(sorted(found))

    def arrays(self):
        """Start index, end index and vector of every strut."""
        index = {n: i for i, n in enumerate(self.nodes)}
        i = np.array([index[p] for p, _ in self.struts])
        j = np.array([index[tuple((p[k] + d[k]) % self.N for k in range(3))]
                      for p, d in self.struts])
        d = np.array([d for _, d in self.struts])
        return i, j, d

    def transform(self, R, t=(0, 0, 0)):
        """Apply x -> R x + t and store the result."""
        R = np.asarray(R)
        out = []
        for p, d in self.struts:
            out.append((tuple(R @ np.array(p) + np.array(t)), tuple(R @ np.array(d))))
        return Lattice.make(out, self.N, self.name)

    def without(self, strut):
        return Lattice(self.N, tuple(s for s in self.struts if s != strut), self.name)

    def box_segments(self):
        """All copies of the struts that lie in the closed cell box.

        Returns a list of (start, end, strut). A strut on a face, an edge or a corner
        line of the box appears more than once, exactly as in a drawn unit cell.
        Returns None if some strut cannot be placed inside the box."""
        N, found = self.N, []
        for s in self.struts:
            p, d = np.array(s[0]), np.array(s[1])
            hit = False
            for g in itertools.product((-1, 0, 1), repeat=3):
                a = p + N * np.array(g)
                b = a + d
                if a.min() >= 0 and a.max() <= N and b.min() >= 0 and b.max() <= N:
                    found.append((tuple(int(v) for v in a), tuple(int(v) for v in b), s))
                    hit = True
            if not hit:
                return None
        return found


def from_segments(segments, N=4, name=""):
    """Build a lattice from drawn segments given by their two end points."""
    return Lattice.make([(a, tuple(b[k] - a[k] for k in range(3))) for a, b in segments], N, name)


def close_under(segments, ops, N):
    """Images of drawn segments under operations about the centre of the box."""
    c = N / 2
    out = set()
    for a, b in segments:
        for R in ops:
            x = tuple(int(round(v)) for v in R @ (np.array(a) - c) + c)
            y = tuple(int(round(v)) for v in R @ (np.array(b) - c) + c)
            out.add((min(x, y), max(x, y)))
    return sorted(out)


def group_from(generators):
    """Close a list of signed permutation matrices into a group."""
    elements = {tuple(np.eye(3, dtype=int).ravel())}
    frontier = [np.eye(3, dtype=int)]
    gens = [np.asarray(g) for g in generators]
    while frontier:
        nxt = []
        for m in frontier:
            for g in gens:
                q = m @ g
                key = tuple(q.ravel())
                if key not in elements:
                    elements.add(key)
                    nxt.append(q)
        frontier = nxt
    return [np.array(e).reshape(3, 3) for e in sorted(elements)]


def crossings(lat):
    """True if two struts meet anywhere except at a shared node (exact integer test)."""
    N = lat.N
    P = np.array([p for p, _ in lat.struts])
    D = np.array([d for _, d in lat.struts])
    reach = 2
    shifts = np.array(list(itertools.product(range(-reach, reach + 1), repeat=3))) * N
    b = len(P)
    for e in range(b):
        De, Pe = D[e], P[e]
        W = P[e:, None, :] + shifts[None, :, :] - Pe        # (b - e, shifts, 3)
        Df = D[e:]
        cross = np.cross(De, Df)                            # (b - e, 3)
        cc = (cross ** 2).sum(1)
        coplanar = np.einsum("fgk,fk->fg", W, cross) == 0
        # not parallel
        s = np.einsum("fgk,fk->fg", np.cross(W, Df[:, None, :]), cross)
        t = np.einsum("fgk,fk->fg", np.cross(W, De), cross)
        c2 = cc[:, None]
        inside = (c2 > 0) & coplanar & (s >= 0) & (s <= c2) & (t >= 0) & (t <= c2)
        at_ends = ((s == 0) | (s == c2)) & ((t == 0) | (t == c2))
        if np.any(inside & ~at_ends):
            return True
        # parallel and on one line: overlap beyond a shared end point
        line = (c2 == 0) & (np.abs(np.cross(W, De)).sum(-1) == 0)
        if np.any(line):
            dd = int(De @ De)
            u0 = W @ De
            u1 = u0 + (Df @ De)[:, None]
            lo, hi = np.minimum(u0, u1), np.maximum(u0, u1)
            overlap = np.minimum(hi, dd) - np.maximum(lo, 0)
            same = np.zeros_like(line)
            same[0] = (np.abs(W[0]).sum(-1) == 0)           # the strut itself
            if np.any(line & ~same & (overlap > 0)):
                return True
    return False


def degrees(lat):
    """Number of strut ends at every node (a strut from a node to its own copy counts twice)."""
    count = {n: 0 for n in lat.nodes}
    for p, d in lat.struts:
        count[p] += 1
        count[tuple((p[k] + d[k]) % lat.N for k in range(3))] += 1
    return count


def total_length(lat):
    """Summed strut length per cell in units of the cell edge."""
    return sum(math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) for _, d in lat.struts) / lat.N


# ---------------------------------------------------------------- textbook cells

def _orbit(seed, N=4):
    return close_under(seed, OPS, N)


def textbook():
    """Lattices that have a name in the literature, with a cube of edge 4 (8 for srs)."""
    sc = _orbit([((0, 0, 0), (4, 0, 0))])
    bcc = _orbit([((2, 2, 2), (0, 0, 0))])
    fcc_faces = _orbit([((2, 2, 0), (0, 0, 0))])
    octa = _orbit([((2, 2, 0), (2, 0, 2))])
    zedge = [((x, y, 0), (x, y, 4)) for x in (0, 4) for y in (0, 4)]
    cells = {
        "simple cubic": sc,
        "body-centred cubic": bcc,
        "BCCz": bcc + zedge,
        "face-centred cubic": fcc_faces,
        "FCCz": fcc_faces + zedge,
        "octahedral": octa,
        "octet truss": fcc_faces + octa,
        "reinforced body-centred cubic": bcc + sc,
        "face- and body-centred cubic": fcc_faces + bcc,
        "Kelvin": _orbit([((2, 1, 0), (1, 2, 0)), ((2, 1, 0), (2, 0, 1)), ((2, 1, 0), (3, 2, 0)),
                          ((1, 2, 0), (0, 2, 1))]),
        "rhombic dodecahedron": _orbit([((2, 2, 2), (1, 1, 1)), ((1, 1, 1), (2, 0, 0)),
                                        ((1, 1, 1), (0, 2, 0)), ((1, 1, 1), (0, 0, 2))]),
    }
    fcc = [(0, 0, 0), (2, 2, 0), (2, 0, 2), (0, 2, 2)]
    diamond = []
    for f in fcc:
        q = tuple(f[k] + 1 for k in range(3))
        for v in ((-1, -1, -1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)):
            diamond.append((q, tuple(q[k] + v[k] for k in range(3))))
    cells["diamond"] = diamond
    return {name: from_segments(seg, 4, name) for name, seg in cells.items()}


# ---------------------------------------------------------------- random cells

def random_lattice(rng, N=4, max_points=27, max_struts=40, max_nodes=14):
    """Draw one random lattice, or None if the draw breaks a rule.

    A random subgroup of the cube group acts on the drawn box. One to three orbits of
    grid points serve as sites, and one to five orbits of struts join neighbouring sites.
    One draw in ten overlays a second, shifted copy, which can give separate networks.

    Rules: every strut fits in the drawn box, at least three strut ends at every node,
    no two struts cross or overlap, and the drawing stays short enough to print."""
    ops = group_from([OPS[k] for k in rng.integers(0, 48, rng.choice([0, 1, 1, 2, 2, 3]))])
    c = N / 2
    sites = set()
    for _ in range(rng.choice([1, 2, 2, 3])):
        p = rng.integers(0, N + 1, 3)
        if rng.random() < 0.6:
            p = 2 * (p // 2)
        for R in ops:
            q = np.rint(R @ (p - c) + c).astype(int) % N
            sites.add(tuple(int(v) for v in q))
    if len(sites) > max_nodes:
        return None
    box = np.array([q for q in itertools.product(range(N + 1), repeat=3)
                    if tuple(v % N for v in q) in sites])
    segments = []
    for _ in range(rng.choice([1, 2, 2, 3, 3, 4, 5])):
        a = box[rng.integers(len(box))]
        gap = box - a
        length = np.sqrt((gap ** 2).sum(1))
        weight = np.where(length > 0, np.exp(-1.3 * length), 0.0)
        if weight.sum() == 0:
            continue
        b = box[rng.choice(len(box), p=weight / weight.sum())]
        segments.append((tuple(int(v) for v in a), tuple(int(v) for v in b)))
    if not segments:
        return None
    lat = from_segments(close_under(segments, ops, N), N)
    if rng.random() < 0.1:
        t = rng.integers(0, N, 3)
        moved = lat.transform(np.eye(3, dtype=int), t)
        if set(moved.nodes) & set(lat.nodes):
            return None
        lat = Lattice.make(lat.struts + moved.struts, N)
    if not 3 <= len(lat.struts) <= max_struts or len(lat.nodes) > max_nodes:
        return None
    if min(degrees(lat).values()) < 3:
        return None
    seg = lat.box_segments()
    if seg is None or len(seg) > max_struts:
        return None
    points = {a for a, _, _ in seg} | {b for _, b, _ in seg}
    if len(points) > max_points or crossings(lat):
        return None
    return lat


def grow_lattice(rng, target, ratio=None, double=False, N=4, max_order=8, max_len2=9):
    """Draw a random lattice with about `target` struts per cell, or None.

    `ratio` is the wanted number of struts per node (random if None). With `double`, a
    lattice of half the size is overlaid with a shifted copy of itself.

    Strut orbits of a small random group are added one by one, short ones first in
    probability, and an orbit that would cross an existing strut is skipped. Unlike
    random_lattice this also reaches large cells of low symmetry."""
    if double:
        half = grow_lattice(rng, target / 2, ratio, False, N, max_order, max_len2)
        if half is None:
            return None
        for _ in range(12):
            moved = half.transform(np.eye(3, dtype=int), rng.integers(0, N, 3))
            if not set(moved.nodes) & set(half.nodes):
                lat = Lattice.make(half.struts + moved.struts, N)
                if lat.box_segments() is not None and not crossings(lat):
                    return lat
        return None
    for _ in range(50):
        ops = group_from([OPS[k] for k in rng.integers(0, 48, rng.choice([1, 1, 2]))])
        if 2 <= len(ops) <= max_order:
            break
    c = N / 2
    want = max(1, int(round(target / (ratio or rng.uniform(1.9, 4.5)))))          # nodes per cell
    sites = set()
    for _ in range(200):
        if len(sites) >= want:
            break
        p = rng.integers(0, N, 3)
        orbit = {tuple(int(v) for v in np.rint(R @ (p - c) + c).astype(int) % N) for R in ops}
        if len(sites | orbit) <= want + 2:
            sites |= orbit
    box = [q for q in itertools.product(range(N + 1), repeat=3) if tuple(v % N for v in q) in sites]
    orbits, seen = [], set()
    for x, y in itertools.combinations(box, 2):
        d2 = sum((x[k] - y[k]) ** 2 for k in range(3))
        if d2 > max_len2:
            continue
        o = frozenset(canon(u, tuple(v[k] - u[k] for k in range(3)), N) for u, v in close_under([(x, y)], ops, N))
        if o not in seen:
            seen.add(o)
            orbits.append((d2, sorted(o)))
    if not orbits:
        return None
    w = np.array([math.exp(-0.45 * math.sqrt(d2)) for d2, _ in orbits])
    order = rng.choice(len(orbits), len(orbits), replace=False, p=w / w.sum())
    have = ()
    for k in order:
        trial = Lattice(N, tuple(sorted(set(have) | set(orbits[k][1]))))
        if len(trial.struts) > 1.25 * target or crossings(trial):
            continue
        have = trial.struts
        if len(have) >= 0.8 * target:
            lat = Lattice(N, have)
            if len(lat.nodes) >= 1 and min(degrees(lat).values()) >= 3 and lat.box_segments() is not None:
                return lat
    return None
