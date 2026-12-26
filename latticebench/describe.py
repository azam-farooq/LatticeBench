"""Turn a lattice into the text that a language model reads.

Three descriptions of one and the same lattice are used.

    standard   drawn cell, edge 1, axes and numbering in tidy order
    restated   drawn cell after a random cube operation, renumbering, reordering and a
               change of units; the list is exactly as long as in the standard one
    offset     each node and strut once, with cell offsets, after a random cube
               operation, a random shift of the origin and a renumbering

A question refers to a node, a strut, an axis and four directions. These are carried
along with every operation, so the correct answer never changes; only the letter of
the multiple-choice question about directions is reshuffled.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .lattice import OPS, Lattice, canon

EDGES_MM = (2.4, 3.2, 4.8, 5.6, 6.4, 7.2, 8.8, 9.6)
EDGES_UM = (240, 320, 480, 560, 640, 720, 880, 960)
LETTERS = "ABCDE"                          # E: the four directions are equally stiff


@dataclass
class Case:
    """A lattice together with the objects that its questions refer to."""
    key: str                 # internal name of the lattice
    lat: Lattice
    node: tuple              # marked point of the drawn box (not reduced to the cell)
    axis: int                # load axis, 0, 1 or 2
    segment: tuple           # removed strut as a drawn segment (start, end)
    directions: tuple        # four direction vectors, the first is the stiffest
    flat: bool               # True if the four moduli agree within 10 %
    r_over_a: float          # strut radius in cell edges
    group: str = ""
    name: str = ""           # textbook name, if it has one
    lure: str = ""           # wrong name used in the naming test, if any


def _num(v):
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return s if s not in ("-0", "") else "0"


def _direction_text(d):
    return "[" + " ".join(str(int(v)) for v in d) + "]"


def describe_case(case, kind, code, rng, label=None):
    """Return (text, record). `record` keeps what is needed to grade and to trace the item."""
    N, c = case.lat.N, case.lat.N / 2
    if kind == "standard":
        R, shift, a, unit = np.eye(3, dtype=int), np.zeros(3, int), 1.0, ""
    else:
        R = OPS[rng.integers(1, 48)]
        while np.array_equal(R, np.eye(3, dtype=int)):
            R = OPS[rng.integers(1, 48)]
        shift = np.zeros(3, int)
        if rng.random() < 0.5:
            a, unit = float(rng.choice(EDGES_MM)), " mm"
        else:
            a, unit = float(rng.choice(EDGES_UM)), " um"
        if kind == "offset":
            while not shift.any():
                shift = rng.integers(0, N, 3)
    centre = np.rint(c - R @ np.full(3, c)).astype(int)      # keeps the drawn box in place

    def move(p):
        return tuple(int(v) for v in R @ np.array(p) + centre + shift)

    order = list(range(4)) if kind == "standard" else list(rng.permutation(4))
    if kind == "standard":                                   # tidy order, not "answer first"
        order = sorted(range(4), key=lambda k: (np.abs(case.directions[k]).sum(),
                                                tuple(-v for v in case.directions[k])))
    dirs = [tuple(int(v) for v in R @ np.array(case.directions[k])) for k in order]
    flip = [tuple(-v for v in d) if next(v for v in d if v) < 0 else d for d in dirs]
    truth_letter = "E" if case.flat else LETTERS[order.index(0)]
    axis = int(np.argmax(np.abs(R @ np.eye(3, dtype=int)[case.axis])))
    scale = a / N
    record = dict(code=code, key=case.key, kind=kind, group=case.group, label=label,
                  op=[int(v) for v in R.ravel()], shift=[int(v) for v in shift], a=a, unit=unit.strip(),
                  letters={**{LETTERS[q]: int(k) for q, k in enumerate(order)}, "E": 4},
                  truth_letter=truth_letter, axis="xyz"[axis])

    if kind == "offset":
        lat = case.lat.transform(R, centre + shift)
        nodes = list(lat.nodes)
        nodes = [nodes[k] for k in rng.permutation(len(nodes))]
        tag = {n: f"N{q + 1}" for q, n in enumerate(nodes)}
        struts = [lat.struts[k] for k in rng.permutation(len(lat.struts))]
        lines, listed = [], {}
        for q, (p, d) in enumerate(struts):
            if rng.random() < 0.5:
                e = tuple((p[k] + d[k]) % N for k in range(3))
                p, d = e, tuple(-v for v in d)
            far = tuple(p[k] + d[k] for k in range(3))
            cell = tuple(v // N for v in far)
            end = tuple(v % N for v in far)
            lines.append(f"S{q + 1} {tag[p]}-{tag[end]}({cell[0]},{cell[1]},{cell[2]})")
            listed[canon(p, d, N)] = f"S{q + 1}"
        points = [f"{tag[n]} ({', '.join(_num(v * scale) for v in n)})" for n in nodes]
        mark = tag[tuple(v % N for v in move(case.node))]
        s0, s1 = move(case.segment[0]), move(case.segment[1])
        gone = listed[canon(s0, tuple(s1[k] - s0[k] for k in range(3)), N)]
        head = "offset list"
        record["points_listed"], record["struts_listed"] = len(nodes), len(struts)
        record["listed_at_node"] = sum(1 for t in lines if mark in t.split(" ")[1].split("(")[0].split("-"))
    else:
        seg = [(move(x), move(y)) for x, y, _ in case.lat.box_segments()]
        pts = sorted({p for s in seg for p in s})
        if kind == "restated":
            pts = [pts[k] for k in rng.permutation(len(pts))]
            seg = [seg[k] for k in rng.permutation(len(seg))]
            seg = [(y, x) if rng.random() < 0.5 else (x, y) for x, y in seg]
            tag = {p: f"P{q + 1}" for q, p in enumerate(pts)}
        else:
            tag = {p: f"P{q + 1}" for q, p in enumerate(pts)}
            seg = sorted((min(x, y), max(x, y)) for x, y in seg)
        lines = [f"S{q + 1} {tag[x]}-{tag[y]}" for q, (x, y) in enumerate(seg)]
        points = [f"{tag[p]} ({', '.join(_num(v * scale) for v in p)})" for p in pts]
        mark = tag[move(case.node)]
        want = {move(case.segment[0]), move(case.segment[1])}
        gone = next(f"S{q + 1}" for q, (x, y) in enumerate(seg) if {x, y} == want)
        head = "drawn cell"
        record["points_listed"], record["struts_listed"] = len(pts), len(seg)
        record["listed_at_node"] = sum(1 for x, y in seg if tag[x] == mark or tag[y] == mark)

    record["mark"], record["gone"] = mark, gone
    text = [f"### Lattice {code} ({head})"]
    if label:
        text.append(f"The file name says that this cell is the {label} lattice.")
    text.append(f"a = {_num(a)}{unit}, r = {_num(case.r_over_a * a)}{unit}")
    text.append(("Nodes: " if kind == "offset" else "Points: ") + "; ".join(points))
    text.append("Struts: " + "; ".join(lines))
    text.append(f"Marked node: {mark}. Load axis: {'xyz'[axis]}. Marked strut: {gone}. Directions: "
                + ", ".join(f"{LETTERS[q]} {_direction_text(d)}" for q, d in enumerate(flip)))
    record["text"] = "\n".join(text)
    return record["text"], record
