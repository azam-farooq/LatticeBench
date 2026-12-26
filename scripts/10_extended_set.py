"""Step 10. A larger question set, which is also the main test of the two codes.

Draws lattices from the random pool, writes all three descriptions, computes every answer
with Code A and again with Code B from the printed text, and compares them.

Usage:  python scripts/10_extended_set.py [lattices] [workers]      (1,000 lattices: about one minute on two cores)
Output: data/extended/items.jsonl.gz, data/extended/answer_key.csv.gz
        data/results/validation.json     agreement of the two codes and closed-form checks
"""
import csv
import gzip
import json
import math
import multiprocessing as mp
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from latticebench import fromtext, suite                                              # noqa: E402
from latticebench.describe import describe_case                                       # noqa: E402
from latticebench.frame import frame_compliance, frame_stiffness, modulus, quotient_parts, radius_for  # noqa: E402
from latticebench.lattice import textbook                                             # noqa: E402
from latticebench.questions import QUESTIONS, share_class, shortcuts, stiffest, truth, young  # noqa: E402

SEED = 77


def one(job):
    k, r = job
    rng = np.random.default_rng([SEED, k])
    prop = {a: b for a, b in r.items() if a not in ("lat", "id", "E1pct", "struts")}
    case = suite.make_case(f"X{k:04d}", r["lat"], rng, "extended", prop=prop)
    if case is None:
        return None
    tr, extra = truth(case, prop)
    items, rows, bad, share_gap = [], [], [], 0.0
    for n, kind in enumerate(("standard", "restated", "offset")):
        _, rec = describe_case(case, kind, f"{'BCD'[n]}{k:04d}", rng)
        b = fromtext.answers(rec["text"])
        share_gap = max(share_gap, 100 * abs(b["ratio"] - extra["ratio"]))
        E = [None] * 4
        for letter, e in b["E"].items():
            E[rec["letters"][letter]] = e
        got = dict(NODES=b["nodes"], STRUTS=b["struts"], COORD=b["coord"], DENSITY=b["density"], NETWORKS=b["networks"],
                   SYMMETRY=b["symmetry"], MAXWELL=b["maxwell"], MECHANISMS=b["mechanisms"],
                   RIGID="yes" if b["rigid"] else "no", EXPONENT=int(round(b["slope"])), STIFFEST=stiffest(E),
                   REMOVAL=share_class(b["ratio"]))
        for q in QUESTIONS:
            same = abs(got[q] - tr[q]) < 0.003 * tr[q] if q == "DENSITY" else got[q] == tr[q]
            if not same:
                bad.append(dict(item=f"{case.key}-{kind}", question=q, code_a=str(tr[q]), code_b=str(got[q])))
        rec.update(module="lattices", item=f"{case.key}-{kind}", source=r["id"][:12])
        items.append(rec)
        sc = shortcuts(case, {**rec, "kind": "offset" if kind == "offset" else "drawn"}, prop)
        rows += [dict(item=rec["item"], question=q, truth=tr[q], shortcuts=json.dumps(sc[q])) for q in QUESTIONS]
    lat = r["lat"]
    r1 = radius_for(lat, 0.01)
    Sa, Sb = np.linalg.inv(frame_stiffness(lat, r1)), frame_compliance(lat, r1, 3, quotient_parts(lat))
    gap = [abs(modulus(Sb, e) / modulus(Sa, e) - 1) for e in np.eye(3)]
    return items, rows, bad, share_gap, max(gap)


def closed_forms():
    """Published or elementary results for named lattices, against Code A at a density of 1e-5."""
    t, rho, out = textbook(), 1e-5, []

    def E(name, direction):
        lat = t[name]
        return young(frame_stiffness(lat, radius_for(lat, rho)), direction)
    out.append(("simple cubic, E along [001]", E("simple cubic", (0, 0, 1)) / rho, 1 / 3, "three equal strut families, one of them loaded"))
    out.append(("octet truss, E along [001]", E("octet truss", (0, 0, 1)) / rho, 1 / 9, "Deshpande, Fleck and Ashby 2001"))
    out.append(("octet truss, E along [111]", E("octet truss", (1, 1, 1)) / rho, 1 / 5, "Deshpande, Fleck and Ashby 2001"))
    C = frame_stiffness(t["octet truss"], radius_for(t["octet truss"], rho))
    out.append(("octet truss, shear modulus", C[3, 3] / rho, 1 / 12, "Deshpande, Fleck and Ashby 2001"))
    # Kelvin cell, round struts: E = 6 sqrt(2) E_s I / l^4 and density = 3 A / (2 sqrt(2) l^2)
    kelvin = 6 * math.sqrt(2) / (4 * math.pi) * (2 * math.sqrt(2) / 3) ** 2
    out.append(("Kelvin, E along [001] over density squared", E("Kelvin", (0, 0, 1)) / rho ** 2, kelvin, "Zhu, Knott and Mills 1997"))
    return [dict(case=a, code_a=float(f"{b:.6g}"), reference=float(f"{c:.6g}"), error_percent=float(f"{100 * abs(b / c - 1):.2g}"),
                 source=d) for a, b, c, d in out]


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    pool = suite.load_pool(ROOT / "data" / "pool.jsonl")
    pick = np.random.default_rng(SEED).permutation(len(pool))[:n]
    with mp.Pool(workers) as p:
        done = [d for d in p.map(one, [(k, pool[i]) for k, i in enumerate(pick)], chunksize=10) if d]
    out = ROOT / "data" / "extended"
    out.mkdir(parents=True, exist_ok=True)
    with gzip.open(out / "items.jsonl.gz", "wt") as f:
        for items, *_ in done:
            for r in items:
                f.write(json.dumps(r, default=int) + "\n")
    with gzip.open(out / "answer_key.csv.gz", "wt", newline="") as f:
        w = csv.DictWriter(f, ["item", "question", "truth", "shortcuts"])
        w.writeheader()
        for _, rows, *_ in done:
            w.writerows(rows)
    bad = [b for _, _, wrong, *_ in done for b in wrong]
    share = np.array([s for *_, s, _ in done])
    gaps = np.array([g for *_, g in done])
    res = dict(lattices=len(done), skipped=len(pick) - len(done), descriptions=3 * len(done), answers=36 * len(done),
               disagreements=len(bad), list=bad[:50],
               beam_theories=dict(what="largest difference of Young's modulus along x, y, z at 1 % density, Euler-Bernoulli "
                                       "one element against Timoshenko three elements", median=round(float(np.median(gaps)), 5),
                                  p95=round(float(np.percentile(gaps, 95)), 5), largest=round(float(gaps.max()), 5)),
               removal=dict(what="largest difference of the share of the modulus that is left without the marked strut, in percentage points",
                            median=round(float(np.median(share)), 4), largest=round(float(share.max()), 4)),
               closed_forms=closed_forms())
    results = ROOT / "data" / "results"
    results.mkdir(parents=True, exist_ok=True)
    (results / "validation.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1)[:4000])


if __name__ == "__main__":
    main()
