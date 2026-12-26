"""Step 2. Build the core benchmark: lattices, descriptions, answer key and question files.

Usage:  python scripts/02_build_benchmark.py          (about three minutes)
Output: data/benchmark/lattices.json      the 27 lattices with all marked objects
        data/benchmark/solids.json        the ten curved-surface solids
        data/benchmark/items.jsonl        every description, with the operation that made it
        data/benchmark/answer_key.csv     correct answers and the answers of all shortcuts
        data/benchmark/prompts/           the question files exactly as the models receive them
        data/benchmark/manifest.json      checksums, counts and the contents of every file

Every correct answer is computed by Code A from the integer lattice and again by Code B
from the printed text. The script stops if the two disagree on a single item.
"""
import csv
import hashlib
import json
import multiprocessing as mp
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench import fromtext, suite                                            # noqa: E402
from latticebench.describe import Case, describe_case                               # noqa: E402
from latticebench.exact import invariants                                           # noqa: E402
from latticebench.lattice import canon, textbook                                    # noqa: E402
from latticebench.questions import (QUESTIONS, properties, share_class, shortcuts,  # noqa: E402
                                    stiffest, truth)
from latticebench.surfaces import (SOLIDS, SURFACE_QUESTIONS, describe_solid,        # noqa: E402
                                   solid_from_text, solid_shortcuts, solid_truth)

SEED = 20261223
OUT = ROOT / "data" / "benchmark"
DRAWS = {(16, False): (60, 4), (16, True): (40, 4), (32, False): (60, 4), (32, True): (40, 4),
         (64, False): (40, 3), (64, True): (16, 3)}       # lattices per slot type, cases per lattice


def candidates(key, lat, rng, group, name="", lure="", n=4):
    prop, out = properties(lat), []
    for k in range(n):
        want = {}
        if k % 2:
            want["removal"] = "ABCD"[int(rng.integers(4))]
        if rng.random() < 0.25:
            want["flat"] = True
        if rng.random() < 0.4:
            want["exponent"] = int(rng.integers(1, 3))
        out.append(suite.candidate(key, lat, rng, group, name, lure, want, prop))
    return [c for c in out if c]


def draw(job):
    """All candidate cases of one kind of random lattice (one process each)."""
    n, (size, several) = job
    lattices, cases = DRAWS[(size, several)]
    rng = np.random.default_rng([SEED, 2, n])
    seen, out = set(), []
    while len(seen) < lattices:
        lat = suite.random_of_size(size, several, rng)
        h = repr(invariants(lat))
        if h in seen:
            continue
        seen.add(h)
        out += candidates(f"R{size}{'m' if several else 's'}{len(seen)}", lat, rng, f"random {size}", n=cases)
    return out


def choose_lattices():
    rng = np.random.default_rng([SEED, 1])
    book, fakes = textbook(), suite.impostors()
    slots = [candidates("T:" + n, book[n], rng, "textbook", name=n, n=60) for n in suite.PAIRS]
    slots += [candidates("I:" + n, fakes[n], rng, "impostor", lure=n, n=60) for n in suite.PAIRS]
    with mp.Pool(2) as pool:
        drawn = dict(zip(DRAWS, pool.map(draw, list(enumerate(DRAWS)), chunksize=1)))
    for size in suite.SIZES:
        slots += [drawn[(size, False)]] * 3 + [drawn[(size, True)]] * 2
    best = min((suite.anneal(slots, np.random.default_rng([SEED, 3, s]), 150_000) for s in range(4)),
               key=lambda x: x[1])
    return best


def check(rec, tr):
    """Compare Code B, which only sees the text, with Code A."""
    b = fromtext.answers(rec["text"])
    E = [None] * 4
    for letter, e in b["E"].items():
        E[rec["letters"][letter]] = e
    same = dict(NODES=b["nodes"] == tr["NODES"], STRUTS=b["struts"] == tr["STRUTS"],
                COORD=b["coord"] == tr["COORD"],
                DENSITY=abs(b["density"] - tr["DENSITY"]) < 0.003 * tr["DENSITY"],
                NETWORKS=b["networks"] == tr["NETWORKS"], SYMMETRY=b["symmetry"] == tr["SYMMETRY"],
                MAXWELL=b["maxwell"] == tr["MAXWELL"], MECHANISMS=b["mechanisms"] == tr["MECHANISMS"],
                RIGID=("yes" if b["rigid"] else "no") == tr["RIGID"],
                EXPONENT=abs(b["slope"] - tr["EXPONENT"]) < 0.1,
                STIFFEST=stiffest(E) == tr["STIFFEST"], REMOVAL=share_class(b["ratio"]) == tr["REMOVAL"])
    return [q for q, ok in same.items() if not ok]


def name_answers(case, book):
    """What the lattice that the attached name stands for would answer."""
    name = case.lure or case.name
    if not name:
        return {}
    lat = book[name]
    s0, s1 = case.segment
    gone = canon(s0, tuple(s1[k] - s0[k] for k in range(3)), lat.N)
    node = tuple(v % lat.N for v in case.node)
    has_node, has_strut = node in lat.nodes, gone in lat.struts
    segment = case.segment if has_strut else lat.box_segments()[0][:2]
    twin = Case(case.key, lat, case.node if has_node else lat.nodes[0], case.axis, segment,
                case.directions, case.flat, case.r_over_a)
    out, _ = truth(twin)
    if not has_node:
        out.pop("COORD")
    if not has_strut:
        out.pop("REMOVAL")
    return out


def batches(records, files, rng):
    """Spread records over files with nearly equal length of text. A file never holds two
    descriptions of one lattice, nor a textbook lattice together with its impostor."""
    family = lambda r: (r["lure"] or r["name"] or r["key"])
    most = -(-len(records) // files)
    for _ in range(5000):
        out, ok = [[] for _ in range(files)], True
        order = sorted(range(len(records)), key=lambda k: -len(records[k]["text"]) + rng.uniform(-300, 300))
        for k in order:
            r = records[k]
            free = [f for f in out if len(f) < most and family(r) not in {family(q) for q in f}]
            if not free:
                ok = False
                break
            min(free, key=lambda f: sum(len(q["text"]) for q in f) + rng.uniform(0, 200)).append(r)
        if ok:
            for f in out:
                rng.shuffle(f)
            return out
    raise RuntimeError("no valid split found")


def main():
    picked, cost = choose_lattices()
    print("penalty of the chosen set:", cost)
    total = sum(c["f"] for c in picked)
    print({n: int(v) for n, v in zip(suite.feature_names(), total)})
    book = textbook()
    rng = np.random.default_rng([SEED, 4])
    used, items, key = set(), [], []

    def code(prefix=None):
        while True:
            # no P, N or S, which stand for points, nodes and struts in the descriptions
            c = (prefix or str(rng.choice(list("BCDFGHJKMQRTVW")))) + str(rng.integers(100, 1000))
            if c not in used:
                used.add(c)
                return c

    lattices = []
    for n, c in enumerate(picked):
        case, tr, ex = c["case"], c["truth"], c["extra"]
        case.key = f"L{n + 1:02d}"
        lattices.append(dict(
            key=case.key, group=case.group, name=case.name, looks_like=case.lure, N=case.lat.N,
            struts=case.lat.struts, marked_node=case.node, load_axis="xyz"[case.axis],
            marked_strut=case.segment, directions=case.directions, equally_stiff=case.flat,
            r_over_a=case.r_over_a, truth=tr, removal_ratio=ex["ratio"], moduli_1pct=ex["E"],
            properties=c["prop"]))
        named = name_answers(case, book)
        made = []
        for kind in ("standard", "restated", "offset"):
            _, rec = describe_case(case, kind, code(), rng)
            bad = check(rec, tr)
            if bad:
                raise SystemExit(f"{case.key} {kind}: Code A and Code B disagree on {bad}")
            made.append((kind, rec))
        restated = made[1][1]
        extra = [("repeat", None)] + ([("named", case.lure or case.name)] if named else [])
        for kind, label in extra:                 # the same text again, or the same text with a name
            rec = dict(restated)
            rec["code"], rec["kind"], rec["label"] = code(), kind, label
            lines = restated["text"].split("\n")
            lines[0] = lines[0].replace(restated["code"], rec["code"])
            if label:
                lines.insert(1, f"The file name says that this cell is the {label} lattice.")
            rec["text"] = "\n".join(lines)
            made.append((kind, rec))
        for kind, rec in made:
            rec.update(module="lattices", item=f"{case.key}-{kind}", name=case.name, lure=case.lure)
            items.append(rec)
            sc = shortcuts(case, {**rec, "kind": "offset" if kind == "offset" else "drawn"}, c["prop"])
            for q in QUESTIONS:
                s = dict(sc[q])
                if q in named:
                    s["NAME"] = named[q]
                key.append(dict(item=rec["item"], question=q, truth=tr[q], shortcuts=json.dumps(s)))

    solids = []
    for n, s in enumerate(SOLIDS):
        tr, ex = solid_truth(s)
        if ex["solid_loose"] or ex["void_loose"]:
            raise SystemExit(f"{s.key} has a part that is not 3-periodic")
        k = f"Q{n + 1:02d}"
        solids.append(dict(key=k, group=s.group, name=s.name, formula=s.formula, rule=s.rule, c=s.c, truth=tr))
        for kind in ("standard", "restated"):
            _, rec = describe_solid(s, kind, code("Z"), rng)
            b = solid_from_text(rec["text"])
            bad = [q for q in SURFACE_QUESTIONS
                   if (abs(b[q] - tr[q]) > 0.3 if q == "VOLUME" else b[q] != tr[q])]
            if bad or b["nets"][0] != b["nets"][1]:
                raise SystemExit(f"{s.key} {kind}: Code A and Code B disagree on {bad}")
            rec.update(module="solids", item=f"{k}-{kind}", key=k, name=s.name, lure="", label=None)
            items.append(rec)
            for q, v in solid_shortcuts(s, tr).items():
                key.append(dict(item=rec["item"], question=q, truth=tr[q], shortcuts=json.dumps(v)))

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "lattices.json").write_text(json.dumps(lattices, indent=1, default=int))
    (OUT / "solids.json").write_text(json.dumps(solids, indent=1, default=int))
    with open(OUT / "items.jsonl", "w") as f:
        for r in items:
            f.write(json.dumps(r, default=int) + "\n")
    with open(OUT / "answer_key.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ["item", "question", "truth", "shortcuts"])
        w.writeheader()
        w.writerows(key)

    # question files; the letter gives the experiment
    brief = {m: (ROOT / "prompts" / f"brief_{m}.md").read_text() for m in ("lattices", "solids")}
    take = lambda kind, groups=None: [r for r in items if r["module"] == "lattices" and r["kind"] == kind
                                      and (groups is None or r["group"] in groups)]
    so = lambda kind: [r for r in items if r["module"] == "solids" and r["kind"] == kind]
    randoms, small = ("random 16", "random 32", "random 64"), ("random 16", "random 32")
    plan = {
        "closed": {"A_restated": batches(take("restated"), 5, rng),
                   "B_offset": batches(take("offset", randoms), 3, rng),
                   "C_named": batches(take("named", ("impostor",)), 1, rng),
                   "D_standard": batches(take("standard", randoms), 3, rng),
                   "E_repeat": batches(take("repeat", small), 2, rng),
                   "S_solids_standard": batches(so("standard"), 1, rng),
                   "S_solids_restated": batches(so("restated"), 1, rng)},
        "code": {"A_restated": [take("restated")], "S_solids_restated": [so("restated")]}}
    manifest = dict(seed=SEED, lattices=len(lattices), solids=len(solids), items=len(items),
                    questions=len(key), files={})
    for cond, groups in plan.items():
        folder = OUT / "prompts" / cond
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.glob("*.md"):
            old.unlink()
        for tag, files in groups.items():
            for n, recs in enumerate(files):
                module = recs[0]["module"]
                head = "## The lattices" if module == "lattices" else "## The solids"
                body = brief[module] + f"\n{head}\n\n" + "\n\n".join(r["text"] for r in recs) + "\n"
                name = f"{tag}_{n + 1}.md"
                (folder / name).write_text(body)
                manifest["files"][f"{cond}/{name}"] = dict(
                    sha256=hashlib.sha256(body.encode()).hexdigest(), items=[r["item"] for r in recs],
                    codes=[r["code"] for r in recs])
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1))
    print({k: v for k, v in manifest.items() if k != "files"}, {c: sum(map(len, g.values())) for c, g in plan.items()})


if __name__ == "__main__":
    main()
