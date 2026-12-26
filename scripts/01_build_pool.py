"""Step 1. Draw a large pool of random lattices and compute their properties.

Usage:  python scripts/01_build_pool.py [draws_per_worker] [workers]
Output: data/pool.jsonl  one lattice per line, with its struts and all properties
"""
import hashlib
import json
import multiprocessing as mp
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench.exact import invariants, networks            # noqa: E402
from latticebench.frame import frame_stiffness, radius_for     # noqa: E402
from latticebench.lattice import random_lattice                # noqa: E402
from latticebench.questions import properties, young           # noqa: E402

SEED = 20261223


def work(job):
    worker, draws = job
    rng = np.random.default_rng([SEED, worker])
    seen, out = set(), []
    for _ in range(draws):
        lat = random_lattice(rng)
        if lat is None:
            continue
        key = hashlib.sha1(repr(invariants(lat)).encode()).hexdigest()
        if key in seen:
            continue
        seen.add(key)
        if networks(lat) is None:                              # layers or rods, not a 3D lattice
            continue
        p = properties(lat)
        C = frame_stiffness(lat, radius_for(lat, 0.01))
        p["E1pct"] = [float(young(C, d)) for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))]
        out.append(dict(id=key, struts=lat.struts, **p))
    return out


def main():
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 250_000
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    with mp.Pool(workers) as pool:
        parts = pool.map(work, [(w, draws) for w in range(workers)])
    merged = {}
    for part in parts:
        for row in part:
            merged.setdefault(row["id"], row)
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "pool.jsonl", "w") as f:
        for key in sorted(merged):
            f.write(json.dumps(merged[key], default=int) + "\n")
    print(f"{draws * workers} draws, {len(merged)} distinct 3-periodic lattices")


if __name__ == "__main__":
    main()
