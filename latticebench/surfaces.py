"""The curved-surface module: solids bounded by level sets of trigonometric functions.

A solid is given by a formula F(X, Y, Z), with X = 2 pi x / a and so on, and by a rule
such as F <= c (network solid), |F| <= c (sheet solid) or |F| >= c (double network).
Each solid is described twice: once by its usual formula, and once by the sum of plane
waves that the same solid has after a cube operation and a quarter-period shift.
"""
from __future__ import annotations

import itertools
import math
import re
from dataclasses import dataclass

import numpy as np
from scipy import ndimage

from .exact import _lattice_index
from .lattice import OPS

SURFACE_QUESTIONS = ("VOLUME", "SOLIDNETS", "VOIDNETS", "SYMMETRY", "SWAP")
VOLUME_TOLERANCE = 3.0                         # percentage points


@dataclass
class Solid:
    key: str
    formula: str
    rule: str                                  # "<=", ">=", "||<=" or "||>="
    c: float
    group: str
    name: str = ""


SOLIDS = [
    Solid("P-net", "cos(X) + cos(Y) + cos(Z)", "<=", 0.0, "textbook", "Schwarz primitive"),
    Solid("P-double", "cos(X) + cos(Y) + cos(Z)", "||>=", 0.6, "textbook", "double primitive"),
    Solid("G-net", "sin(X)cos(Y) + sin(Y)cos(Z) + sin(Z)cos(X)", "<=", -0.5, "textbook", "gyroid network"),
    Solid("G-sheet", "sin(X)cos(Y) + sin(Y)cos(Z) + sin(Z)cos(X)", "||<=", 0.4, "textbook", "gyroid sheet"),
    Solid("D-net", "cos(X)cos(Y)cos(Z) - sin(X)sin(Y)sin(Z)", "<=", 0.0, "textbook", "Schwarz diamond"),
    Solid("IWP-net", "2cos(X)cos(Y) + 2cos(Y)cos(Z) + 2cos(Z)cos(X) - cos(2X) - cos(2Y) - cos(2Z)",
          "<=", 0.0, "textbook", "I-WP network"),
    Solid("U1", "cos(X) + cos(Y) + cos(X)cos(Z)", "<=", 0.0, "unnamed"),
    Solid("U2", "sin(Y) + 0.5cos(2X) - 2cos(X)cos(Y)cos(Z) + sin(Z)", "||<=", 0.4, "unnamed"),
    Solid("U3", "cos(X)cos(Y) + cos(Z)cos(X) + 2sin(X)cos(Y) - 0.5sin(X)sin(Y)", "||>=", 0.5, "unnamed"),
    Solid("U4", "cos(X) + cos(Y) + 0.5cos(2Z) + cos(X)cos(Y)cos(Z)", ">=", 0.5, "unnamed"),
]


def evaluate(formula, X, Y, Z):
    """Evaluate a printed formula on arrays (only sin, cos, numbers and signs are accepted)."""
    s = formula.replace(" ", "")
    if re.sub(r"sin|cos|[XYZ0-9.+\-()]", "", s):
        raise ValueError("unexpected characters in formula")
    s = re.sub(r"(?<=[\d)])(?=[A-Za-z(])", "*", s)
    return eval(s, {"__builtins__": {}}, {"sin": np.sin, "cos": np.cos, "X": X, "Y": Y, "Z": Z})


def _grid(n, offset=0.0):
    t = 2 * np.pi * (np.arange(n) + offset) / n
    return np.meshgrid(t, t, t, indexing="ij")


def waves(formula, n=12):
    """Plane-wave coefficients {(h, k, l): (cosine, sine)} of a printed formula."""
    F = evaluate(formula, *_grid(n)) * np.ones((n, n, n))
    c = np.fft.fftn(F) / n ** 3
    out = {}
    for idx in np.argwhere(np.abs(c) > 1e-9):
        k = tuple(int(v) if v <= n // 2 else int(v) - n for v in idx)
        if k > tuple(-v for v in k) or k == (0, 0, 0):
            z = c[tuple(idx)]
            f = 1 if k == (0, 0, 0) else 2
            out[k] = (round(f * z.real, 10) + 0.0, round(-f * z.imag, 10) + 0.0)
    return out


def move(w, R, quarter):
    """Plane waves of F(R^T (x - t)) for t = quarter * (a quarter period)."""
    out = {}
    for k, (A, B) in w.items():
        q = tuple(int(v) for v in np.asarray(R) @ np.array(k))
        turns = int(np.dot(q, quarter)) % 4
        # A cos(q.x - turns*pi/2) + B sin(q.x - turns*pi/2)
        A2, B2 = [(A, B), (-B, A), (-A, -B), (B, -A)][turns]
        if q < tuple(-v for v in q):
            q, B2 = tuple(-v for v in q), -B2
        out[q] = (A2 + 0.0, B2 + 0.0)
    return out


def wave_text(w, order):
    """Print a sum of plane waves."""
    parts = []
    for k in order:
        arg = ""
        for v, s in zip(k, "XYZ"):
            if v:
                arg += ("+" if v > 0 and arg else "-" if v < 0 else "") + (str(abs(v)) if abs(v) > 1 else "") + s
        for value, f in zip(w[k], ("cos", "sin")):
            if abs(value) < 1e-9:
                continue
            size = f"{abs(value):.4f}".rstrip("0").rstrip(".")
            size = "" if size == "1" else size
            sign = " - " if value < 0 else " + "
            parts.append(sign + size + (f"{f}({arg})" if arg else (size or "1")))
    s = "".join(parts).strip()
    return s[2:] if s.startswith("+ ") else s


RULE_TEXT = {"<=": "F <= {c}", ">=": "F >= {c}", "||<=": "|F| <= {c}", "||>=": "|F| >= {c}"}


def describe_solid(solid, kind, code, rng):
    """Return (text, record) for one description of a solid."""
    if kind == "standard":
        formula, rule, c, R, q = solid.formula, solid.rule, solid.c, np.eye(3, dtype=int), (0, 0, 0)
    else:
        R = OPS[rng.integers(1, 48)]
        q = (0, 0, 0)
        while not any(q):
            q = tuple(int(v) for v in rng.integers(0, 4, 3))
        w = move(waves(solid.formula), R, q)
        keys = list(w)
        keys = [keys[k] for k in rng.permutation(len(keys))]
        rule, c = solid.rule, solid.c
        if not rule.startswith("||") and rng.random() < 0.5:           # -F >= -c instead of F <= c
            w = {k: (-A, -B) for k, (A, B) in w.items()}
            rule, c = {"<=": ">=", ">=": "<="}[rule], -c
        formula = wave_text(w, keys)
    text = [f"### Solid {code}",
            f"F = {formula}",
            f"Solid where {RULE_TEXT[rule].format(c=f'{c + 0.0:g}')}"]
    record = dict(code=code, key=solid.key, kind=kind, group=solid.group,
                  op=[int(v) for v in np.asarray(R).ravel()], shift=list(q),
                  text="\n".join(text))
    return record["text"], record


def _mask(F, rule, c):
    return {"<=": F <= c, ">=": F >= c, "||<=": np.abs(F) <= c, "||>=": np.abs(F) >= c}[rule]


def _count_networks(mask):
    """Separate networks of a periodic voxel set (Code A).

    Voxels are joined face to face inside the box, then across the box faces. The cycles
    found on the way give the translation group of every part, as for the struts."""
    lab, n = ndimage.label(mask)
    parent = list(range(n + 1))
    place = [np.zeros(3, int) for _ in range(n + 1)]
    cycles = {}

    def find(x):
        shift = np.zeros(3, int)
        while parent[x] != x:
            shift = shift + place[x]
            x = parent[x]
        return x, shift
    for axis in range(3):
        lo, hi = np.take(lab, 0, axis), np.take(lab, -1, axis)
        both = (lo > 0) & (hi > 0)
        for a, b in {(int(u), int(v)) for u, v in zip(hi[both], lo[both])}:
            step = np.eye(3, dtype=int)[axis]          # going up from a in this box reaches b in the next
            ra, sa = find(a)
            rb, sb = find(b)
            if ra == rb:
                cycles.setdefault(ra, []).append(tuple(sa + step - sb))
            else:
                parent[rb] = ra
                place[rb] = sa + step - sb
                cycles.setdefault(ra, []).extend(cycles.pop(rb, []))
    total, loose = 0, 0
    for r in {find(x)[0] for x in range(1, n + 1)}:
        rk, index = _lattice_index(cycles.get(r, []))
        if rk == 3:
            total += index
        else:
            loose += 1
    return total, loose


def solid_symmetry(w, rule, c, swap=False):
    """Cube operations (with a translation on an eighth-period grid) that keep the solid.

    With swap=True, operations that exchange solid and void are counted instead."""
    keys = list(w)
    sheet = rule.startswith("||")
    if swap and (sheet or abs(c) > 1e-12 or abs(w.get((0, 0, 0), (0, 0))[0]) > 1e-12):
        return 0
    signs = (-1,) if swap else ((1, -1) if sheet else (1,))
    shifts = np.array(list(itertools.product(range(8), repeat=3)))
    z = {k: complex(A, -B) for k, (A, B) in w.items()}      # Re[z exp(i k.x)]
    count = 0
    for R in OPS:
        moved = {}
        for k in keys:
            q = tuple(int(v) for v in R @ np.array(k))
            phase = np.exp(-1j * np.pi / 4 * (shifts @ np.array(q)))
            val = z[k] * phase
            if q < tuple(-v for v in q):
                q, val = tuple(-v for v in q), np.conj(val)
            moved[q] = val
        if set(moved) != set(z):
            continue
        for s in signs:
            ok = np.ones(len(shifts), bool)
            for q, val in moved.items():
                ok &= np.abs(val - s * z[q]) < 1e-7
            if ok.any():
                count += 1
                break
    return count


def solid_truth(solid, n=96):
    """Correct answers (Code A)."""
    F = evaluate(solid.formula, *_grid(n, 0.5)) * np.ones((n, n, n))
    mask = _mask(F, solid.rule, solid.c)
    w = waves(solid.formula)
    solid_n, solid_loose = _count_networks(mask)
    void_n, void_loose = _count_networks(~mask)
    return dict(VOLUME=100 * float(mask.mean()), SOLIDNETS=solid_n, VOIDNETS=void_n,
                SYMMETRY=solid_symmetry(w, solid.rule, solid.c),
                SWAP="yes" if solid_symmetry(w, solid.rule, solid.c, swap=True) else "no"), \
        dict(solid_loose=solid_loose, void_loose=void_loose)


def solid_from_text(text, seed=0):
    """Correct answers re-derived from the printed text alone (Code B).

    Volume by low-discrepancy sampling, networks by labelling a 2 x 2 x 2 block and a
    3 x 3 x 3 block with periodic faces, symmetry by comparing the solid at random points."""
    from scipy.stats import qmc
    formula = re.search(r"F = (.*)", text).group(1)
    m = re.search(r"Solid where (\|?)F\|? (<=|>=) (-?[\d.]+)", text)
    rule, c = ("||" if m.group(1) else "") + m.group(2), float(m.group(3))
    u = qmc.Sobol(3, seed=seed).random_base2(17) * 2 * np.pi
    vol = 100 * float(_mask(evaluate(formula, *u.T), rule, c).mean())

    def count(mask):
        lab, k = ndimage.label(mask)
        import scipy.sparse as sp
        rows, cols = [], []
        for axis in range(3):
            lo, hi = np.take(lab, 0, axis).ravel(), np.take(lab, -1, axis).ravel()
            both = (lo > 0) & (hi > 0)
            rows.append(lo[both] - 1)
            cols.append(hi[both] - 1)
        r, q = np.concatenate(rows), np.concatenate(cols)
        g = sp.coo_matrix((np.ones(len(r)), (r, q)), shape=(k, k))
        _, part = sp.csgraph.connected_components(g, directed=False)
        size = np.bincount(part, weights=np.bincount(lab.ravel())[1:])
        return int((size > 0.002 * lab.size).sum())
    nets = []
    for block, n in ((2, 40), (3, 36)):
        t = 2 * np.pi * (np.arange(block * n) + 0.37) / n
        X, Y, Z = np.meshgrid(t, t, t, indexing="ij")
        mask = _mask(evaluate(formula, X, Y, Z) * np.ones(X.shape), rule, c)
        nets.append((count(mask), count(~mask)))
    rng = np.random.default_rng(seed)
    P = rng.random((60, 3)) * 2 * np.pi
    f0 = evaluate(formula, *P.T) * np.ones(60)
    shifts = np.array(list(itertools.product(range(8), repeat=3))) * np.pi / 4
    sheet = rule.startswith("||")
    keep = swap = 0
    for R in OPS:
        Q = (P @ R.T)[None, :, :] + shifts[:, None, :]
        f1 = evaluate(formula, Q[..., 0], Q[..., 1], Q[..., 2]) * np.ones(Q.shape[:2])
        same = np.abs(f1 - f0).max(1).min() < 1e-6
        flipped = np.abs(f1 + f0).max(1).min() < 1e-6
        keep += bool(same or (sheet and flipped))
        swap += bool(flipped and not sheet and abs(c) < 1e-12)
    return dict(VOLUME=vol, SOLIDNETS=nets[0][0], VOIDNETS=nets[0][1], SYMMETRY=keep,
                SWAP="yes" if swap else "no", nets=nets)


def solid_shortcuts(solid, truth_values):
    """DEF: the default picture of a cubic, single, balanced network."""
    return dict(VOLUME={"DEF": 50.0}, SOLIDNETS={"DEF": 1}, VOIDNETS={"DEF": 1},
                SYMMETRY={"DEF": 48}, SWAP={"DEF": "yes" if solid.name else "no"})


def grade_solid(question, answer, correct):
    if answer is None:
        return 0
    try:
        if question == "VOLUME":
            return int(abs(float(answer) - correct) <= VOLUME_TOLERANCE)
        if question == "SWAP":
            return int(str(answer).strip().lower() == correct)
        return int(float(answer) == float(correct))
    except (TypeError, ValueError):
        return 0
