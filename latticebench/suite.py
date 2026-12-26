"""Choice of the 27 lattices of the core set and of their marked objects.

    6 textbook lattices
    6 impostors: a textbook lattice with a few struts added or removed, so that it still
      looks like the original but behaves differently
   15 random lattices in three sizes: about 16, 32 and 64 struts per cell, five of each,
      two of which consist of several separate networks

The marks and the random lattices are chosen by simulated annealing so that answers are
balanced and shortcuts lead to a different answer as often as possible. No language model
was consulted for this choice.
"""
from __future__ import annotations

import json

import numpy as np

from .describe import describe_case
from .exact import networks
from .lattice import Lattice, canon, grow_lattice, textbook
from .questions import QUESTIONS, make_case, properties, shortcuts, truth

PAIRS = ("simple cubic", "body-centred cubic", "face-centred cubic", "octet truss", "Kelvin", "diamond")
SIZES = (16, 32, 64)


def _with(base, add=(), remove=()):
    S = set(base.struts)
    drop = {canon(a, tuple(b[k] - a[k] for k in range(3)), base.N) for a, b in remove}
    new = {canon(a, tuple(b[k] - a[k] for k in range(3)), base.N) for a, b in add}
    if not drop <= S or new & S:
        raise ValueError("impostor recipe does not fit the base lattice")
    return Lattice(base.N, tuple(sorted((S - drop) | new)))


def impostors():
    """Eight lattices that resemble a textbook lattice, with the name they are mistaken for."""
    t = textbook()
    z_faces = [((2, 2, 0), c) for c in ((0, 0, 0), (4, 0, 0), (0, 4, 0), (4, 4, 0))]
    out = {
        # one diagonal on every face: twelve struts per node instead of six
        "simple cubic": _with(t["simple cubic"], add=[((0, 0, 0), (4, 4, 0)), ((0, 0, 0), (4, 0, 4)),
                                                      ((0, 0, 0), (0, 4, 4))]),
        # cube edges along x and y
        "body-centred cubic": _with(t["body-centred cubic"], add=[((0, 0, 0), (4, 0, 0)),
                                                                  ((0, 0, 0), (0, 4, 0))]),
        # no diagonals on the faces normal to z
        "face-centred cubic": _with(t["face-centred cubic"], remove=z_faces),
        # two parallel struts of the octahedron are missing
        "octahedral": _with(t["octahedral"], remove=[((2, 0, 2), (4, 2, 2)), ((2, 4, 2), (0, 2, 2))]),
        # one of the six strut orientations is missing
        "octet truss": _with(t["octet truss"], remove=[((0, 0, 0), (2, 2, 0)), ((2, 2, 0), (4, 4, 0)),
                                                       ((2, 0, 2), (4, 2, 2)), ((0, 2, 2), (2, 4, 2))]),
        # eight ties from one kind of node to its second neighbours on the side faces
        "diamond": _with(t["diamond"], add=[((0, 0, 0), (2 * u, 0, 2 * w)) for u in (1, -1) for w in (1, -1)]
                         + [((0, 0, 0), (0, 2 * u, 2 * w)) for u in (1, -1) for w in (1, -1)]),
        # one brace across the square rings on the side faces
        "Kelvin": _with(t["Kelvin"], add=[((0, 1, 2), (0, 3, 2)), ((1, 0, 2), (3, 0, 2))]),
        # no diagonals on the side faces, only those normal to z and the body diagonals
        "face- and body-centred cubic": _with(
            t["face- and body-centred cubic"],
            remove=[((0, 0, 0), (2 * u, 0, 2 * w)) for u in (1, -1) for w in (1, -1)]
            + [((0, 0, 0), (0, 2 * u, 2 * w)) for u in (1, -1) for w in (1, -1)]),
    }
    return out


def feature_names():
    names = [f"{q}={v}" for q, vals in (("RIGID", ("yes", "no")), ("EXPONENT", (1, 2)),
                                        ("STIFFEST", (4,)), ("REMOVAL", "ABCD"),
                                        ("SYMMETRY", (48,))) for v in vals]
    names += ["NETWORKS>1", "MECHANISMS=0", "MECHANISMS>3"]
    names += ["wrong:" + s for s in ("COORD.LIT", "NETWORKS.LIT", "SYMMETRY.LIT", "SYMMETRY.DEF",
                                     "MECHANISMS.RULE", "RIGID.RULE-Z", "RIGID.RULE-M", "RIGID.LIT",
                                     "EXPONENT.RULE-Z", "EXPONENT.RULE-M", "EXPONENT.LIT",
                                     "EXPONENT.CLASS", "STIFFEST.AFF", "REMOVAL.AFF")]
    return names


def features(tr, sc):
    v = {"NETWORKS>1": tr["NETWORKS"] > 1, "MECHANISMS=0": tr["MECHANISMS"] == 0,
         "MECHANISMS>3": tr["MECHANISMS"] > 3}
    out = []
    for name in feature_names():
        if name.startswith("wrong:"):
            q, s = name[6:].split(".")
            out.append(str(sc[q][s]) != str(tr[q]))
        elif "=" in name and name not in v:
            q, val = name.split("=")
            out.append(str(tr[q]) == val)
        else:
            out.append(v[name])
    return np.array(out, float)


# desired number of lattices, out of 27, with each property: (lower, upper)
TARGETS = {
    "RIGID=yes": (12, 14), "EXPONENT=1": (13, 15), "STIFFEST=4": (4, 5),
    "REMOVAL=A": (6, 8), "REMOVAL=B": (6, 8), "REMOVAL=C": (6, 8), "REMOVAL=D": (6, 8),
    "SYMMETRY=48": (5, 7), "MECHANISMS=0": (8, 12), "MECHANISMS>3": (6, 10),
    "wrong:COORD.LIT": (18, 24), "wrong:NETWORKS.LIT": (7, 27), "wrong:SYMMETRY.LIT": (6, 27),
    "wrong:MECHANISMS.RULE": (12, 27), "wrong:RIGID.RULE-Z": (10, 15), "wrong:RIGID.RULE-M": (10, 15),
    "wrong:RIGID.LIT": (10, 15), "wrong:EXPONENT.RULE-Z": (10, 15), "wrong:EXPONENT.RULE-M": (10, 15),
    "wrong:EXPONENT.LIT": (10, 15), "wrong:EXPONENT.CLASS": (6, 10), "wrong:STIFFEST.AFF": (10, 27),
    "wrong:REMOVAL.AFF": (12, 27),
}


def penalty(total):
    p = 0.0
    for k, name in enumerate(feature_names()):
        if name in TARGETS:
            lo, hi = TARGETS[name]
            p += max(0, lo - total[k]) ** 2 + max(0, total[k] - hi) ** 2
    return p


def candidate(key, lat, rng, group, name="", lure="", want=None, prop=None):
    prop = prop or properties(lat)
    case = make_case(key, lat, rng, group, name, lure, want, prop)
    if case is None:
        return None
    tr, extra = truth(case, prop)
    _, rec = describe_case(case, "standard", "X000", np.random.default_rng(0))
    sc = shortcuts(case, rec, prop)
    return dict(case=case, prop=prop, truth=tr, extra=extra, f=features(tr, sc))


def random_of_size(target, several, rng):
    """A random lattice near the target size with one network, or with several."""
    while True:
        lat = grow_lattice(rng, target, double=several and rng.random() < 0.7)
        if lat is None or not 0.8 * target <= len(lat.struts) <= 1.2 * target:
            continue
        n = networks(lat)
        seg = lat.box_segments()
        if n is None or (n > 1) != several or len(seg) > 1.45 * target + 8:
            continue
        return lat


def anneal(slots, rng, steps=60_000):
    """Pick one candidate per slot; slots that share a pool must hold different lattices."""
    pick = [int(rng.integers(len(s))) for s in slots]
    F = [np.array([c["f"] for c in s]) for s in slots]
    total = sum(F[k][pick[k]] for k in range(len(slots)))
    cost = penalty(total)
    best, best_pick = cost, list(pick)
    for step in range(steps):
        T = 3.0 * (1 - step / steps) + 0.02
        k = int(rng.integers(len(slots)))
        new = int(rng.integers(len(slots[k])))
        key = slots[k][new]["case"].key
        if any(slots[q][pick[q]]["case"].key == key for q in range(len(slots)) if q != k):
            continue
        t2 = total - F[k][pick[k]] + F[k][new]
        c2 = penalty(t2)
        if c2 <= cost or rng.random() < np.exp((cost - c2) / T):
            pick[k], total, cost = new, t2, c2
            if cost < best:
                best, best_pick = cost, list(pick)
        if best == 0:
            break
    return [slots[k][best_pick[k]] for k in range(len(slots))], best


def load_pool(path):
    rows = []
    with open(path) as f:
        for line in f:
            r = json.loads(line)
            r["lat"] = Lattice(4, tuple(sorted((tuple(p), tuple(d)) for p, d in r["struts"])))
            rows.append(r)
    return rows
