"""Step 16. How much do the lattices that occur in the core set and in the random pool help the trained model?

The trained model of script 08 is fitted again with twenty random seeds on three sets of lattices:

    all                  the whole pool of 6,856 lattices
    without core         without the eleven lattices that share a descriptor with a core lattice (used in the paper)
    without eleven       without eleven other lattices, drawn at random (a control of the same size)

Ten of the eleven lattices are the same as a core lattice up to a rotation, a reflection or a shift.
The table therefore counts right answers separately for these ten core lattices and for the other 17.

Usage:  python scripts/16_baseline_sensitivity.py [number of seeds]      (about 15 minutes on two cores)
Output: data/results/baseline_sensitivity.csv      one row per fit
        data/results/core_in_pool.csv              the matching lattices with the operation that maps one onto the other
"""
import csv
import importlib
import json
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

base = importlib.import_module("08_baselines")
from latticebench.lattice import OPS, Lattice                            # noqa: E402
from latticebench.questions import grade                                 # noqa: E402
from latticebench.suite import load_pool                                 # noqa: E402

ASKED = ("NETWORKS", "SYMMETRY", "MECHANISMS", "RIGID", "EXPONENT", "STIFFEST", "REMOVAL")   # the counts are given
STATE = {}


def same_lattice(core, other):
    """A cube operation and a shift (in grid units) that map the first lattice onto the second, or None."""
    for op in OPS:
        op = np.array(op)
        moved = [(op @ np.array(p), op @ np.array(d)) for p, d in core.struts]
        for node in other.nodes:
            shift = (np.array(node) - moved[0][0]) % core.N
            if Lattice.make([((p + shift) % core.N, d) for p, d in moved], N=core.N).struts == other.struts:
                return op.tolist(), shift.tolist()
    return None


def prepare():
    bench = ROOT / "data" / "benchmark"
    core = json.loads((bench / "lattices.json").read_text())
    pool = load_pool(ROOT / "data" / "pool.jsonl")
    out_of = base.like_core(core, pool)
    equal = {}
    for i, k in out_of.items():
        c = next(c for c in core if c["key"] == k)
        equal[k] = (i, same_lattice(Lattice.make(c["struts"], N=c["N"]), pool[i]["lat"]))
    STATE.update(core=core, key=base.load_key(bench), pool=pool, feats=[base.general(r["lat"]) for r in pool],
                 out_of=sorted(out_of), equal=equal)


def one_fit(job):
    training, seed = job
    if not STATE:
        prepare()
    pool, feats, out_of = STATE["pool"], STATE["feats"], set(STATE["out_of"])
    if training == "all":
        out = set()
    elif training == "without core":
        out = out_of
    else:
        rest = [i for i in range(len(pool)) if i not in out_of]
        out = set(np.random.default_rng(1000 + seed).choice(rest, len(out_of), replace=False).tolist())
    keep = [i for i in range(len(pool)) if i not in out]
    fit = base.train([pool[i] for i in keep], [feats[i] for i in keep], seed)
    twin = {k for k, (_, how) in STATE["equal"].items() if how}
    row = dict(training=training, seed=seed, lattices=len(keep), right=0, right_in_pool=0, right_others=0)
    row.update({q: 0 for q in ASKED})
    for c in STATE["core"]:
        got = base.predict(fit, c)
        n = 12 - len(ASKED)                                              # the five counts are given, hence right
        for q in ASKED:
            ok = int(grade(q, got[q], STATE["key"][(f"{c['key']}-restated", q)][0]))
            row[q] += ok
            n += ok
        row["right"] += n
        row["right_in_pool" if c["key"] in twin else "right_others"] += n
    return row


def main():
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    prepare()
    res = ROOT / "data" / "results"
    with open(res / "core_in_pool.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["key", "pool_id", "same_lattice", "same_record", "operation", "shift"])
        for k in sorted(STATE["equal"]):
            i, how = STATE["equal"][k]
            c = next(c for c in STATE["core"] if c["key"] == k)
            record = Lattice.make(c["struts"], N=c["N"]).struts == STATE["pool"][i]["lat"].struts
            w.writerow([k, STATE["pool"][i]["id"], int(bool(how)), int(record), *(json.dumps(v) for v in (how or ("", "")))])
    jobs = [(t, s) for s in range(1, seeds + 1) for t in ("all", "without core", "without eleven")]
    with ProcessPoolExecutor(2) as ex:
        rows = list(ex.map(one_fit, jobs))
    with open(res / "baseline_sensitivity.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for t in ("all", "without core", "without eleven"):
        g = [r for r in rows if r["training"] == t]
        for name, of in (("right", 324), ("right_in_pool", 120), ("right_others", 204)):
            v = np.array([r[name] for r in g])
            print(f"{t:16s}{name:16s}{v.mean():7.1f} of {of}   from {v.min()} to {v.max()}")


if __name__ == "__main__":
    main()
