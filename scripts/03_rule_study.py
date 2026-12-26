"""Step 3. How reliable are the textbook counting rules on thousands of random lattices?

Usage:  python scripts/03_rule_study.py
Input:  data/pool.jsonl
Output: data/results/rule_study.csv      accuracy, precision and recall of every rule
        data/results/pool_table.csv      one row per lattice with the numbers behind the figure
"""
import csv
import json
import pathlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]


def wilson(k, n, z=1.959964):
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def main():
    rows = [json.loads(line) for line in open(ROOT / "data" / "pool.jsonl")]
    out = ROOT / "data" / "results"
    out.mkdir(parents=True, exist_ok=True)
    table = []
    for r in rows:
        table.append(dict(id=r["id"][:12], struts=r["b"], nodes=r["j"], maxwell_periodic=r["maxwell"],
                          maxwell_drawn=r["b_drawn"] - 3 * r["j_drawn"] + 6, mean_connectivity=round(r["z_mean"], 4),
                          min_connectivity=r["z_min"], mechanisms=r["mechanisms"], selfstress=r["selfstress"],
                          soft_strains=r["soft_strains"], rigid=int(r["stretching"]), networks=r["networks"],
                          symmetry=r["symmetry"], n_x=r["exponent"]["x"], n_y=r["exponent"]["y"],
                          n_z=r["exponent"]["z"], drawn_struts=r["b_drawn"], drawn_points=r["j_drawn"]))
    with open(out / "pool_table.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(table[0]))
        w.writeheader()
        w.writerows(table)
    get = lambda k: np.array([t[k] for t in table])
    rigid = get("rigid").astype(bool)
    axes = np.concatenate([get("n_x"), get("n_y"), get("n_z")]) == 1
    three = lambda v: np.concatenate([v] * 3)
    rules = {
        "drawn cell: b - 3j + 6 >= 0": get("maxwell_drawn") >= 0,
        "periodic: b - 3j + 3 >= 0": get("maxwell_periodic") >= 0,
        "periodic: b - 3j + 3 >= 6": get("maxwell_periodic") >= 6,
        "mean connectivity >= 6": get("mean_connectivity") >= 6,
        "mean connectivity >= 12": get("mean_connectivity") >= 12,
    }
    res = []
    for name, says in rules.items():
        for target, truth, pred in (("rigid under every strain", rigid, says),
                                    ("exponent 1 along an axis", axes, three(says))):
            tp, fp = int((pred & truth).sum()), int((pred & ~truth).sum())
            fn, tn = int((~pred & truth).sum()), int((~pred & ~truth).sum())
            lo, hi = wilson(tp, tp + fp)
            rlo, rhi = wilson(tp, tp + fn)
            res.append(dict(rule=name, target=target, n=len(truth), tp=tp, fp=fp, fn=fn, tn=tn,
                            accuracy=round((tp + tn) / len(truth), 4),
                            precision=round(tp / max(tp + fp, 1), 4), precision_lo=round(lo, 4), precision_hi=round(hi, 4),
                            recall=round(tp / max(tp + fn, 1), 4), recall_lo=round(rlo, 4), recall_hi=round(rhi, 4)))
    with open(out / "rule_study.csv", "w", newline="") as f:
        w = csv.DictWriter(f, list(res[0]))
        w.writeheader()
        w.writerows(res)
    M, m = get("maxwell_periodic"), get("mechanisms")
    summary = dict(lattices=len(table), rigid=int(rigid.sum()), rigid_share=round(float(rigid.mean()), 4),
                   exponent1_share=round(float(axes.mean()), 4),
                   not_rigid_but_exponent1_on_some_axis=round(float(((~rigid) & (axes.reshape(3, -1).any(0))).mean()), 4),
                   maxwell_gives_right_number_of_mechanisms=round(float((np.maximum(0, -M) == m).mean()), 4),
                   nonnegative_count=int((M >= 0).sum()), nonnegative_count_with_mechanisms=int(((M >= 0) & (m > 0)).sum()),
                   negative_count_but_rigid=int(((M < 0) & rigid).sum()),
                   several_networks=int((get("networks") > 1).sum()),
                   minimum_selfstress_of_rigid=int(get("selfstress")[rigid].min()))
    (out / "rule_study_summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))
    for r in res:
        print(r["rule"].ljust(32), r["target"].ljust(26), "acc", r["accuracy"], "prec", r["precision"], "rec", r["recall"])


if __name__ == "__main__":
    main()
