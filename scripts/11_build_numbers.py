"""Step 11. The numerical tier: three elastic numbers for the 15 random lattices of the core set.

This tier was added after the first round of model answers had shown that short answers to
the elastic questions were the only ones that the larger models still got wrong. The core
set stays untouched.

Usage:  python scripts/11_build_numbers.py
Output: data/numbers/items.jsonl, answer_key.csv, manifest.json and
        data/numbers/prompts/closed/F_numbers_1..3.md, prompts/code/F_numbers_1.md
"""
import csv
import hashlib
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench.describe import Case                                                   # noqa: E402
from latticebench.frame import frame_stiffness, radius_for                                # noqa: E402
from latticebench.lattice import Lattice                                                  # noqa: E402
from latticebench.quantities import (QUANTITIES, describe_numbers, quantities_from_text,  # noqa: E402
                                     shortcut_quantities, truth_quantities)
from latticebench.questions import REFERENCE_DENSITY, young                               # noqa: E402

SEED = 20261224
OUT = ROOT / "data" / "numbers"
AGREE = dict(MODULUS=0.02, POISSON=0.01, SHARE=1.0)          # allowed gap of the two codes


def main():
    rng = np.random.default_rng(SEED)
    core = json.loads((ROOT / "data" / "benchmark" / "lattices.json").read_text())
    used = {json.loads(line)["code"] for line in open(ROOT / "data" / "benchmark" / "items.jsonl")}

    def code():
        while True:
            c = str(rng.choice(list("BCDFGHJKMQRTVW"))) + str(rng.integers(100, 1000))
            if c not in used:
                used.add(c)
                return c

    items, key, gaps = [], [], {q: [] for q in QUANTITIES}
    for c in core:
        if not c["group"].startswith("random"):
            continue
        lat = Lattice(4, tuple(sorted((tuple(p), tuple(d)) for p, d in c["struts"])))
        axis = "xyz".index(c["load_axis"])
        r, e = radius_for(lat, REFERENCE_DENSITY), np.eye(3)[axis]
        full = young(frame_stiffness(lat, r), e)
        seg = lat.box_segments()
        share = np.array([100 * young(frame_stiffness(lat.without(s), r), e) / full for _, _, s in seg])
        goal = rng.uniform(15, 85)                         # a strut that matters, but not everything
        x, y, _ = seg[int(np.argmin(np.abs(share - goal)))]
        case = Case(c["key"], lat, tuple(c["marked_node"]), axis, (x, y), tuple(map(tuple, c["directions"])),
                    c["equally_stiff"], c["r_over_a"], c["group"])
        rec = describe_numbers(case, code(), rng)
        a, b = truth_quantities(case, rec), quantities_from_text(rec["text"])
        for q in QUANTITIES:
            gap = abs(b[q] / a[q] - 1) if q == "MODULUS" else abs(b[q] - a[q])
            gaps[q].append(gap)
            if gap > AGREE[q]:
                raise SystemExit(f"{c['key']}: the two codes differ on {q}: {a[q]} and {b[q]}")
        rec.update(module="numbers", item=f"{c['key']}-numbers", name="", lure="", label=None)
        items.append(rec)
        for q, s in shortcut_quantities(case, rec).items():
            key.append(dict(item=rec["item"], question=q, truth=float(f"{a[q]:.6g}"), code_b=float(f"{b[q]:.6g}"),
                            shortcuts=json.dumps({k: float(f"{v:.6g}") for k, v in s.items()})))
    (OUT / "prompts" / "closed").mkdir(parents=True, exist_ok=True)
    (OUT / "prompts" / "code").mkdir(parents=True, exist_ok=True)
    with open(OUT / "items.jsonl", "w") as f:
        for r in items:
            f.write(json.dumps(r, default=int) + "\n")
    with open(OUT / "answer_key.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["item", "question", "truth", "code_b", "shortcuts"])
        w.writeheader()
        w.writerows(key)
    # every file holds the same mixture of sizes
    order = {g: list(rng.permutation([k for k, r in enumerate(items) if r["group"] == g]))
             for g in ("random 16", "random 32", "random 64")}
    flat = [k for g in order.values() for k in g]
    files = [[items[k] for k in flat[n::3]] for n in range(3)]
    brief = (ROOT / "prompts" / "brief_numbers.md").read_text()
    manifest = dict(seed=SEED, items=len(items), questions=len(key),
                    largest_gap_of_the_two_codes={q: float(f"{max(v):.3g}") for q, v in gaps.items()}, files={})
    everything = [items[k] for k in rng.permutation(len(items))]
    for cond, groups in (("closed", files), ("code", [everything])):
        for n, recs in enumerate(groups):
            recs = [recs[k] for k in rng.permutation(len(recs))]
            body = brief + "\n## The lattices\n\n" + "\n\n".join(r["text"] for r in recs) + "\n"
            name = f"F_numbers_{n + 1}.md"
            (OUT / "prompts" / cond / name).write_text(body)
            manifest["files"][f"{cond}/{name}"] = dict(sha256=hashlib.sha256(body.encode()).hexdigest(),
                                                       items=[r["item"] for r in recs], codes=[r["code"] for r in recs])
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print({k: v for k, v in manifest.items() if k != "files"})


if __name__ == "__main__":
    main()
