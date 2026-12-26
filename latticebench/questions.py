"""The twelve questions, their correct answers and the answers that shortcuts would give."""
from __future__ import annotations

import itertools
import math

import numpy as np

from .describe import LETTERS, Case
from .exact import drawing_symmetry, networks, rigidity, symmetry_order
from .frame import frame_stiffness, radius_for
from .lattice import Lattice, degrees, total_length

QUESTIONS = ("NODES", "STRUTS", "COORD", "DENSITY", "NETWORKS", "SYMMETRY",
             "MAXWELL", "MECHANISMS", "RIGID", "EXPONENT", "STIFFEST", "REMOVAL")
LEVEL = dict(NODES=1, STRUTS=1, COORD=1, DENSITY=2, NETWORKS=2, SYMMETRY=2,
             MAXWELL=3, MECHANISMS=3, RIGID=3, EXPONENT=4, STIFFEST=4, REMOVAL=4)
LEVEL_NAME = {1: "Periodic bookkeeping", 2: "Global geometry", 3: "Rigidity", 4: "Elastic response"}
DENSITY_TOLERANCE = 0.03                      # relative
REFERENCE_DENSITY = 0.01                      # for STIFFEST and REMOVAL
CUTS = (0.95, 0.50, 0.10)                     # REMOVAL: A above 95 %, B, C, D below 10 %

AXES = ([(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        + [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
        + [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)])
# In a cubic lattice [112] and [110] have the same modulus, so [210] is the fourth direction.
AXES_210 = [v for v in itertools.product((-2, -1, 0, 1, 2), repeat=3)
            if sorted(map(abs, v)) == [0, 1, 2] and v > tuple(-x for x in v)]


def young(C, direction):
    """Young's modulus along a direction; tends to zero if that direction carries no load."""
    n = np.asarray(direction, float)
    n = n / np.linalg.norm(n)
    v = np.array([n[0] ** 2, n[1] ** 2, n[2] ** 2, n[1] * n[2], n[0] * n[2], n[0] * n[1]])
    w, V = np.linalg.eigh(C)
    w = np.maximum(w, 1e-14 * w[-1])
    return 1.0 / float(((V.T @ v) ** 2 / w).sum())


def affine_modulus(lat, direction, skip=None):
    """Stiffness if every strut simply followed the overall strain (affine estimate)."""
    n = np.asarray(direction, float)
    n = n / np.linalg.norm(n)
    total = 0.0
    for s in lat.struts:
        if s == skip:
            continue
        d = np.array(s[1], float)
        l = np.linalg.norm(d)
        total += l * (d @ n / l) ** 4
    return total


def stiffest(E):
    """Index of the stiffest of four directions, or 4 if they agree within 10 %."""
    return 4 if max(E) <= 1.10 * min(E) else int(np.argmax(E))


def share_class(ratio):
    return LETTERS[sum(ratio <= c for c in CUTS)]


def properties(lat):
    """Everything about a lattice that does not depend on the marked objects."""
    p = rigidity(lat)
    p["networks"] = networks(lat)
    p["symmetry"] = symmetry_order(lat)
    p["drawing_symmetry"] = drawing_symmetry(lat)
    deg = degrees(lat)
    p["z_mean"] = 2 * p["b"] / p["j"]
    p["z_min"], p["z_max"] = min(deg.values()), max(deg.values())
    seg = lat.box_segments()
    p["b_drawn"] = len(seg)
    p["j_drawn"] = len({a for a, _, _ in seg} | {b for _, b, _ in seg})
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for a, b, _ in seg:
        parent[find(a)] = find(b)
    p["parts_drawn"] = len({find(x) for x in list(parent)})
    p["length"] = total_length(lat)
    return p


def truth(case, prop=None):
    """Correct answers (Code A)."""
    lat = case.lat
    p = prop or properties(lat)
    r1 = radius_for(lat, REFERENCE_DENSITY)
    C = frame_stiffness(lat, r1)
    axis = np.eye(3)[case.axis]
    s0, s1 = case.segment
    from .lattice import canon
    gone = canon(s0, tuple(s1[k] - s0[k] for k in range(3)), lat.N)
    ratio = young(frame_stiffness(lat.without(gone), r1), axis) / young(C, axis)
    E = [young(C, d) for d in case.directions]
    node = tuple(v % lat.N for v in case.node)
    return dict(NODES=p["j"], STRUTS=p["b"], COORD=degrees(lat)[node],
                DENSITY=100 * math.pi * case.r_over_a ** 2 * p["length"],
                NETWORKS=p["networks"], SYMMETRY=p["symmetry"], MAXWELL=p["maxwell"],
                MECHANISMS=p["mechanisms"], RIGID="yes" if p["stretching"] else "no",
                EXPONENT=p["exponent"]["xyz"[case.axis]], STIFFEST=stiffest(E),
                REMOVAL=share_class(ratio)), dict(ratio=ratio, E=E, gone=gone)


def shortcuts(case, record, prop=None):
    """Answers that four families of shortcuts would give for this very description.

    LIT  literal reading: what is printed is counted, periodic repetition is ignored
    RULE textbook counting rules applied outside the range where they hold
    DEF  default assumption about a "normal" lattice
    AFF  affine estimate: every strut follows the overall strain"""
    lat = case.lat
    p = prop or properties(lat)
    j, b = record["points_listed"], record["struts_listed"]
    M, M_lit = p["maxwell"], b - 3 * j + 3
    offset = record["kind"] == "offset"
    length = p["length"] if offset else sum(
        math.dist(x, y) for x, y, _ in lat.box_segments()) / lat.N
    s0, s1 = case.segment
    from .lattice import canon
    gone = canon(s0, tuple(s1[k] - s0[k] for k in range(3)), lat.N)
    axis = np.eye(3)[case.axis]
    aff = [affine_modulus(lat, d) for d in case.directions]
    full = affine_modulus(lat, axis)
    aff_ratio = affine_modulus(lat, axis, gone) / full if full > 0 else 0.0
    yes = lambda t: "yes" if t else "no"
    one = lambda t: 1 if t else 2
    rule_z, rule_m, rule_lit = p["z_mean"] >= 12, M >= 0, b - 3 * j + 6 >= 0
    out = dict(
        NODES={"LIT": j}, STRUTS={"LIT": b}, COORD={"LIT": record["listed_at_node"]},
        DENSITY={"LIT": 100 * math.pi * case.r_over_a ** 2 * length},
        NETWORKS={"LIT": p["parts_drawn"], "DEF": 1},
        SYMMETRY={"LIT": p["drawing_symmetry"], "DEF": 48},
        MAXWELL={"LIT": M_lit, "RULE": M + 3},
        MECHANISMS={"LIT": max(0, -M_lit), "RULE": max(0, -M)},
        RIGID={"RULE-Z": yes(rule_z), "RULE-M": yes(rule_m), "LIT": yes(rule_lit)},
        EXPONENT={"RULE-Z": one(rule_z), "RULE-M": one(rule_m), "LIT": one(rule_lit),
                  "CLASS": one(p["stretching"])},
        STIFFEST={"AFF": stiffest([max(v, 1e-9) for v in aff])},
        REMOVAL={"AFF": share_class(aff_ratio)})
    if offset:
        out["NETWORKS"].pop("LIT")
    return out


def pick_directions(lat, C, rng, margin=1.15, flat=1.08, equal=False):
    """Four directions, stiffest first, and whether they are all equally stiff.

    Either the stiffest is clear by the factor `margin`, or all four agree within `flat`;
    anything in between would make the question depend on modelling details. With `equal`,
    four directions that are equivalent by symmetry are chosen on purpose."""
    pool = AXES + (AXES_210 if symmetry_order(lat) >= 24 else [])
    E = np.array([young(C, d) for d in pool])
    kinds = {}
    for d, e in zip(pool, E):
        kinds.setdefault(round(math.log(e), 4), []).append((d, e))
    groups = sorted(kinds.values(), key=lambda g: -g[0][1])
    if equal:
        big = [g for g in groups if len(g) >= 4]
        if not big:
            return None
        g = big[rng.integers(len(big))]
        return tuple(g[k][0] for k in rng.choice(len(g), 4, replace=False)), True
    for top in range(len(groups)):
        rest = [g for g in groups if g[0][1] * margin <= groups[top][0][1]]
        if len(rest) >= 3:
            chosen = [groups[top]] + [rest[k] for k in rng.choice(len(rest), 3, replace=False)]
            return tuple(g[rng.integers(len(g))][0] for g in chosen), False
    if len(groups) >= 4 and groups[0][0][1] <= flat * groups[-1][0][1]:
        chosen = [groups[0]] + [groups[1 + k] for k in rng.choice(len(groups) - 1, 3, replace=False)]
        return tuple(g[rng.integers(len(g))][0] for g in chosen), True
    return None


def make_case(key, lat, rng, group, name="", lure="", want=None, prop=None, tries=400):
    """Choose the marked node, load axis, removed strut, directions and strut radius.

    `want` can fix the exponent and the removal class, which keeps the answers balanced."""
    p = prop or properties(lat)
    want = want or {}
    C = frame_stiffness(lat, radius_for(lat, REFERENCE_DENSITY))
    picked = pick_directions(lat, C, rng, equal=want.get("flat", False))
    if picked is None:
        return None
    directions, flat = picked
    seg = lat.box_segments()
    deg = degrees(lat)
    drawn = {}
    for x, y, _ in seg:
        drawn[x] = drawn.get(x, 0) + 1
        drawn[y] = drawn.get(y, 0) + 1
    differs = [q for q in drawn if drawn[q] != deg[tuple(v % lat.N for v in q)]]
    same = [q for q in drawn if q not in differs]
    source = differs if differs and (not same or rng.random() < 0.8) else same
    node = sorted(source)[rng.integers(len(source))]
    axes = [k for k in range(3) if want.get("exponent") in (None, p["exponent"]["xyz"[k]])]
    if not axes:
        return None
    axis = int(rng.choice(axes))
    e = np.eye(3)[axis]
    r1 = radius_for(lat, REFERENCE_DENSITY)
    base = young(C, e)
    order = rng.permutation(len(seg))
    segment = None
    for k in order[:tries]:
        x, y, s = seg[k]
        ratio = young(frame_stiffness(lat.without(s), r1), e) / base
        clear = all(abs(ratio - c) > w for c, w in zip(CUTS, (0.02, 0.05, 0.03)))
        if clear and want.get("removal") in (None, share_class(ratio)):
            segment = (x, y)
            break
    if segment is None:
        return None
    radii = [r for r in (0.02, 0.03, 0.04, 0.05, 0.06) if 1.0 <= 100 * math.pi * r * r * p["length"] <= 20]
    if not radii:
        return None
    return Case(key, lat, node, axis, segment, directions, flat, float(rng.choice(radii)), group, name, lure)


def grade(question, answer, correct):
    """1 if the answer is right, 0 if not (a missing or unreadable answer counts as wrong)."""
    if answer is None:
        return 0
    try:
        if question == "DENSITY":
            return int(abs(float(answer) - correct) <= DENSITY_TOLERANCE * correct)
        if question in ("RIGID", "REMOVAL"):
            return int(str(answer).strip().lower() == str(correct).lower())
        return int(float(answer) == float(correct))
    except (TypeError, ValueError):
        return 0
