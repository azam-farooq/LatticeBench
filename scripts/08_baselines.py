"""Step 8. Four baselines without a language model, on the same questions.

    literal reader    counts what is printed and ignores that the cell repeats
    textbook rules    correct counts, then rules of thumb: twelve struts per node means rigid,
                      rigid means n = 1, Maxwell's shortfall gives the mechanisms, full cubic
                      symmetry, one network, and the affine estimate for stiffness
    best constant     the most frequent correct answer of every question
    trained model     correct counts, then gradient-boosted trees trained on the random pool

Ten lattices of the core set also occur in the random pool, some of them rotated, reflected or
shifted.  Every pool lattice whose descriptor equals that of a core lattice is therefore left out
before the training.  Script 16 shows how much this matters.

Usage:  python scripts/08_baselines.py          (about half a minute)
Output: data/results/baselines.csv, data/results/baselines_summary.json
"""
import ast
import csv
import json
import pathlib
import sys
from collections import Counter

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench.exact import invariants                                                 # noqa: E402
from latticebench.frame import frame_stiffness, radius_for                               # noqa: E402
from latticebench.lattice import Lattice, canon, degrees                                 # noqa: E402
from latticebench.questions import LEVEL, QUESTIONS, grade, share_class, stiffest, young  # noqa: E402
from latticebench.stats import cluster_ci                                                # noqa: E402
from latticebench.suite import load_pool                                                 # noqa: E402

SEED = 11


def value(text):
    try:
        return ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return text


def general(lat):
    """Numbers that describe a lattice without solving any mechanics."""
    deg = degrees(lat)
    z = np.array(list(deg.values()), float)
    D = np.array([d for _, d in lat.struts], float)
    l = np.linalg.norm(D, axis=1)
    n = D / l[:, None]
    ends = {}
    for p, d in lat.struts:
        q = tuple((p[k] + d[k]) % lat.N for k in range(3))
        ends.setdefault(p, []).append(np.array(d) / np.linalg.norm(d))
        ends.setdefault(q, []).append(-np.array(d) / np.linalg.norm(d))
    through = []                                    # does a strut continue straight through its nodes?
    for p, d in lat.struts:
        u = np.array(d) / np.linalg.norm(d)
        q = tuple((p[k] + d[k]) % lat.N for k in range(3))
        through.append((any(np.dot(v, u) < -0.9999 for v in ends[p]) + any(np.dot(v, u) > 0.9999 for v in ends[q])) / 2)
    b, j = len(l), len(z)
    return dict(b=b, j=j, M=b - 3 * j + 3, z=z.mean(), zmin=z.min(), zmax=z.max(), zstd=z.std(),
                through=np.mean(through), through_all=np.mean(np.array(through) == 1), lmean=l.mean(), lstd=l.std(),
                kinds=len({tuple(sorted(np.abs(v).round(6))) for v in n}),
                lines=len({tuple(v if tuple(v) > tuple(-v) else -v) for v in n.round(6)})), n, l, np.array(through)


def along(n, l, through, axis):
    c = n @ (np.asarray(axis, float) / np.linalg.norm(axis))
    w = l / l.sum()
    return [float((w * c ** 2).sum()), float((w * c ** 4).sum()), float((w * (np.abs(c) > 0.999)).sum()),
            float((w * (np.abs(c) < 1e-6)).sum()), float((w * through * c ** 4).sum())]


def like_core(core, pool):
    """The pool lattices that have the descriptor of a core lattice: {index in the pool: key of the core lattice}.

    The descriptor does not change when a lattice is rotated, reflected or shifted, so no core lattice can stay
    among the training lattices.  Two different lattices can share a descriptor; then one lattice too many is left out."""
    seen = {invariants(Lattice.make(c["struts"], N=c["N"])): c["key"] for c in core}
    return {i: seen[v] for i, v in enumerate(invariants(r["lat"]) for r in pool) if v in seen}


def train(pool, feats, seed=SEED):
    """One model per question, from the pool lattices and the numbers that general() gives for them."""
    from sklearn.ensemble import HistGradientBoostingClassifier as Clf
    from sklearn.ensemble import HistGradientBoostingRegressor as Reg
    X = np.array([list(f[0].values()) for f in feats])
    eye = np.eye(3)
    fit = {}
    opt = dict(max_iter=300, learning_rate=0.06, random_state=seed)
    fit["RIGID"] = Clf(**opt).fit(X, [r["stretching"] for r in pool])
    fit["MECHANISMS"] = Reg(**opt).fit(X, [r["mechanisms"] for r in pool])
    Xs = np.array([list(f[0].values()) + sorted(sum((along(*f[1:], eye[k])[:2] for k in range(3)), [])) for f in feats])
    fit["SYMMETRY"] = Clf(**opt).fit(Xs, [r["symmetry"] for r in pool])
    fit["NETWORKS"] = Clf(**opt).fit(Xs, [min(r["networks"], 5) for r in pool])
    XA = np.array([list(f[0].values()) + along(*f[1:], eye[k]) for f in feats for k in range(3)])
    fit["EXPONENT"] = Clf(**opt).fit(XA, [r["exponent"]["xyz"[k]] for r in pool for k in range(3)])
    dirs = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]
    XD = np.array([list(f[0].values()) + along(*f[1:], d) for f in feats for d in dirs])
    fit["MODULUS"] = Reg(**opt).fit(XD, [np.log(max(e, 1e-9)) for r in pool for e in r["E1pct"]])
    rng = np.random.default_rng(seed)
    XR, yR = [], []
    for k in rng.choice(len(pool), 3000, replace=False):
        lat, f, axis = pool[k]["lat"], feats[k], int(rng.integers(3))
        s = lat.struts[rng.integers(len(lat.struts))]
        r1 = radius_for(lat, 0.01)
        ratio = young(frame_stiffness(lat.without(s), r1), eye[axis]) / young(frame_stiffness(lat, r1), eye[axis])
        XR.append(removal_features(lat, f, s, axis))
        yR.append(share_class(ratio))
    fit["REMOVAL"] = Clf(**opt).fit(np.array(XR), yR)
    return fit


def predict(fit, c):
    """The answers of the trained models to the seven questions that need more than the counts."""
    lat = Lattice(c["N"], tuple(sorted((tuple(p), tuple(d)) for p, d in c["struts"])))
    f, axis, eye = general(lat), "xyz".index(c["load_axis"]), np.eye(3)
    x = list(f[0].values())
    xs = x + sorted(sum((along(*f[1:], eye[k])[:2] for k in range(3)), []))
    s0, s1 = c["marked_strut"]
    s = canon(s0, [s1[k] - s0[k] for k in range(3)], lat.N)
    return dict(
        RIGID="yes" if fit["RIGID"].predict([x])[0] else "no",
        MECHANISMS=max(0, int(round(fit["MECHANISMS"].predict([x])[0]))),
        SYMMETRY=int(fit["SYMMETRY"].predict([xs])[0]), NETWORKS=int(fit["NETWORKS"].predict([xs])[0]),
        EXPONENT=int(fit["EXPONENT"].predict([x + along(*f[1:], eye[axis])])[0]),
        STIFFEST=stiffest(np.exp(fit["MODULUS"].predict([x + along(*f[1:], d) for d in c["directions"]]))),
        REMOVAL=str(fit["REMOVAL"].predict([removal_features(lat, f, s, axis)])[0]))


def load_key(bench):
    key = {}
    for row in csv.DictReader(open(bench / "answer_key.csv")):
        key[(row["item"], row["question"])] = (value(row["truth"]), json.loads(row["shortcuts"]))
    return key


def main():
    bench = ROOT / "data" / "benchmark"
    core = json.loads((bench / "lattices.json").read_text())
    key = load_key(bench)
    pool = load_pool(ROOT / "data" / "pool.jsonl")
    out_of = like_core(core, pool)
    total = len(pool)
    print("left out of the training because a core lattice has the same descriptor:", " ".join(sorted(out_of.values())))
    pool = [r for i, r in enumerate(pool) if i not in out_of]
    print(f"training on {len(pool)} of {total} lattices")
    fit = train(pool, [general(r["lat"]) for r in pool])

    rows = []
    commonest = {q: Counter(str(key[(f"{c['key']}-restated", q)][0]) for c in core).most_common(1)[0][0] for q in QUESTIONS}
    # for STIFFEST the constant answer is a printed letter, whose meaning changes from item to item
    letters = {r["item"]: r["letters"] for r in map(json.loads, open(bench / "items.jsonl")) if r["module"] == "lattices"}
    printed = Counter()
    for c in core:
        item = f"{c['key']}-restated"
        printed[next(a for a, k in letters[item].items() if k == key[(item, "STIFFEST")][0])] += 1
    letter = printed.most_common(1)[0][0]
    for c in core:
        item = f"{c['key']}-restated"
        learned = predict(fit, c)
        for q in QUESTIONS:
            truth, cut = key[(item, q)]
            counts = q in ("NODES", "STRUTS", "COORD", "DENSITY", "MAXWELL")
            answers = {
                "literal reader": cut.get("LIT", cut.get("AFF", cut.get("DEF"))),
                "textbook rules": truth if counts else cut.get("RULE-Z", cut.get("DEF", cut.get("RULE", cut.get("AFF")))),
                "best constant": letters[item][letter] if q == "STIFFEST" else value(commonest[q]),
                "trained model": truth if counts else learned[q]}
            for name, a in answers.items():
                rows.append(dict(baseline=name, key=c["key"], group=c["group"], question=q, answer=a, truth=truth,
                                 correct=grade(q, a, truth)))
    out = ROOT / "data" / "results"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "baselines.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    res = {}
    for name in ("literal reader", "textbook rules", "best constant", "trained model"):
        g = [r for r in rows if r["baseline"] == name]
        a, lo, hi = cluster_ci([r["correct"] for r in g], [r["key"] for r in g])
        res[name] = dict(accuracy=round(a, 4), lo=round(lo, 4), hi=round(hi, 4),
                         by_question={q: round(float(np.mean([r["correct"] for r in g if r["question"] == q])), 4) for q in QUESTIONS},
                         by_level={v: round(float(np.mean([r["correct"] for r in g if LEVEL[r["question"]] == v])), 4) for v in (1, 2, 3, 4)})
    res["trained model"]["training"] = dict(lattices=len(pool), left_out=sorted(out_of.values()), pool=total)
    (out / "baselines_summary.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


def removal_features(lat, f, s, axis):
    base, n, l, through = f
    k = lat.struts.index(s)
    e = np.eye(3)[axis]
    c4 = l * (n @ e) ** 4
    deg = degrees(lat)
    p, d = s
    q = tuple((p[i] + d[i]) % lat.N for i in range(3))
    return list(base.values()) + along(n, l, through, e) + [
        float(c4[k] / max(c4.sum(), 1e-9)), float(abs(n[k] @ e)), float(l[k]), float(through[k]),
        min(deg[p], deg[q]), max(deg[p], deg[q])]


if __name__ == "__main__":
    main()
