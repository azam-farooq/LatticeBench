"""The numerical tier: three elastic numbers instead of twelve short answers."""
from __future__ import annotations

import math
import re

import numpy as np

from .describe import describe_case
from .exact import rigidity
from .frame import (frame_compliance, frame_stiffness, modulus, pin_stiffness, quotient_parts, radius_for)
from .fromtext import FloatLattice, _build, _numbers
from .lattice import canon
from .questions import REFERENCE_DENSITY, affine_modulus, young

QUANTITIES = ("MODULUS", "POISSON", "SHARE")
TOLERANCE = dict(MODULUS=0.10, POISSON=0.05, SHARE=5.0)      # relative, absolute, percentage points


def grade_quantity(name, answer, correct):
    try:
        x = float(answer)
    except (TypeError, ValueError):
        return 0
    slack = TOLERANCE[name] * abs(correct) if name == "MODULUS" else TOLERANCE[name]
    return int(abs(x - correct) <= slack + 1e-12)


def describe_numbers(case, code, rng):
    """A restated drawing that ends with the load axis and the marked strut only."""
    text, rec = describe_case(case, "restated", code, rng)
    lines = text.split("\n")
    lines[-1] = f"Load axis: {rec['axis']}. Marked strut: {rec['gone']}"
    rec["text"] = "\n".join(lines)
    rec["kind"] = "numbers"
    return rec


def _moved(case, rec):
    """The lattice in the frame of the printed text, its load axis and its marked strut."""
    N = case.lat.N
    R = np.array(rec["op"]).reshape(3, 3)
    centre = np.rint(N / 2 - R @ np.full(3, N / 2)).astype(int)
    lat = case.lat.transform(R, centre)
    p, q = (R @ np.array(s) + centre for s in case.segment)
    return lat, "xyz".index(rec["axis"]), canon(p, q - p, N)


def truth_quantities(case, rec):
    """Code A: one Euler-Bernoulli beam per strut, strain-driven."""
    lat, axis, gone = _moved(case, rec)
    r = radius_for(lat, REFERENCE_DENSITY)
    e = np.eye(3)[axis]
    C = frame_stiffness(lat, r)
    S = np.linalg.inv(C)
    E = young(C, e)
    return dict(MODULUS=1e6 * E, POISSON=-S[(axis + 1) % 3, axis] / S[axis, axis],
                SHARE=100 * young(frame_stiffness(lat.without(gone), r), e) / E)


def quantities_from_text(text):
    """Code B: several Timoshenko beams per strut, stress-driven, from the printed text."""
    a = float(re.search(r"\ba = ([\d.]+)", text).group(1))
    pts = {k: np.array(_numbers(v)) / a for k, v in re.findall(r"\b(P\d+) \(([^)]*)\)", text)}
    struts = {s: (pts[x], pts[y]) for s, x, y in re.findall(r"\b(S\d+) (P\d+)-(P\d+)", text)}
    axis = "xyz".index(re.search(r"Load axis: ([xyz])", text).group(1))
    gone = re.search(r"Marked strut: (S\d+)", text).group(1)
    nodes, i, j, d, group = _build(struts)
    lat = FloatLattice(nodes, i, j, d)
    r = math.sqrt(REFERENCE_DENSITY / (math.pi * np.linalg.norm(d, axis=1).sum()))
    S = frame_compliance(lat, r, 3, quotient_parts(lat))
    keep = np.arange(len(i)) != group[gone]
    left = np.unique(np.r_[i[keep], j[keep]])
    new = {v: u for u, v in enumerate(left)}
    cut = FloatLattice(nodes[left], np.array([new[v] for v in i[keep]]), np.array([new[v] for v in j[keep]]), d[keep])
    e = np.eye(3)[axis]
    S2 = frame_compliance(cut, r, 3, quotient_parts(cut), soft=1e-12)
    return dict(MODULUS=1e6 * modulus(S, e), POISSON=-S[(axis + 1) % 3, axis] / S[axis, axis],
                SHARE=100 * modulus(S2, e) / modulus(S, e))


def shortcut_quantities(case, rec):
    """What simpler procedures would answer.

    AFF    every strut follows the overall strain, sides held (affine estimate)
    TRUSS  ball joints instead of welded ones: exact in the limit if n = 1, zero if n = 2
    DEF    a customary value: one third of the density, a Poisson's ratio of 0.3"""
    lat, axis, gone = _moved(case, rec)
    r, e = radius_for(lat, REFERENCE_DENSITY), np.eye(3)[axis]
    length = sum(np.linalg.norm(d) for _, d in lat.struts)
    aff = affine_modulus(lat, e) / length * REFERENCE_DENSITY
    aff_cut = affine_modulus(lat, e, gone) / length * REFERENCE_DENSITY

    def truss(x):
        if rigidity(x)["exponent"]["xyz"[axis]] == 2:
            return 0.0, 0.0
        C = pin_stiffness(x, math.pi * r * r)
        w, V = np.linalg.eigh(C)
        keep = w > 1e-9 * w[-1]
        S = (V[:, keep] / w[keep]) @ V[:, keep].T
        return 1 / S[axis, axis], -S[(axis + 1) % 3, axis] / S[axis, axis]
    t, nu = truss(lat)
    t2, _ = truss(lat.without(gone))
    return dict(MODULUS={"AFF": 1e6 * aff, "TRUSS": 1e6 * t, "DEF": 1e6 * REFERENCE_DENSITY / 3},
                POISSON={"TRUSS": nu, "DEF": 0.3},
                SHARE={"AFF": 100 * aff_cut / aff if aff > 0 else 0.0, "TRUSS": 100 * t2 / t if t > 0 else 0.0})
