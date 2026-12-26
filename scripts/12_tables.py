"""Step 12. LaTeX tables, written from the CSV files so that no number is typed by hand.

Usage:  python scripts/12_tables.py [folder]        (default: paper/tables)
"""
import csv
import json
import pathlib
import sys
from decimal import ROUND_HALF_UP, Decimal

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench.quantities import QUANTITIES, grade_quantity                     # noqa: E402
from latticebench.questions import LEVEL, QUESTIONS                                # noqa: E402
from latticebench.stats import cluster_ci                                          # noqa: E402
from latticebench.surfaces import SURFACE_QUESTIONS                                # noqa: E402

RES = ROOT / "data" / "results"
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "paper" / "tables"
NAME = {"claude-haiku-5-5-medium": "Haiku 5.5", "claude-sonnet-5-6-medium": "Sonnet 5.6", "claude-opus-5-6-medium": "Opus 5.6",
        "gpt-6-3-medium": "GPT-6.3"}
Q = lambda s: f"\\q{{{s}}}"
US = lambda s: s.replace("centred", "centered")                                 # the paper uses American spelling
pc = lambda v: "--" if v is None or v != v else f"{100 * v:.1f}"
minus = lambda v: f"${v}$" if isinstance(v, (int, np.integer)) else str(v)


def models(names):
    return [m for m in NAME if m in names] + sorted(m for m in names if m not in NAME)


def label(m):
    return NAME.get(m, m.replace("_", "\\_"))


def write(name, cols, head, rows, caption=""):
    """A complete tabular (or, with a caption, a longtable that can run over several pages).

    head: list of header lines; rows: list of lists, or a string that is copied as it is."""
    top = ["\\toprule", *head, "\\midrule"]
    if caption:
        begin = [f"\\begin{{longtable}}{{{cols}}}", f"\\caption{{{caption}}}\\\\", *top, "\\endfirsthead",
                 *top, "\\endhead", "\\bottomrule", "\\endfoot"]
        end = ["\\end{longtable}"]
    else:
        begin, end = [f"\\begin{{tabular}}{{{cols}}}", *top], ["\\bottomrule", "\\end{tabular}"]
    out = ["% written by scripts/12_tables.py", *begin]
    out += [r if isinstance(r, str) else " & ".join(map(str, r)) + " \\\\" for r in rows]
    out += end
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.tex").write_text("\n".join(out) + "\n")


def main_table(d, s):
    """Accuracy by level, with the baselines and the runs with code."""
    rows = []

    def line(name, g, gn):
        a, lo, hi = cluster_ci(g.correct, g.key)
        lev = [100 * g[g.question.map(LEVEL) == k].correct.mean() for k in (1, 2, 3, 4)]
        full = int(g.groupby("key").correct.min().sum())
        n = f"{100 * gn.correct.mean():.1f}" if gn is not None and len(gn) else "--"
        return [name, f"{100 * a:.1f}", f"{100 * lo:.1f}--{100 * hi:.1f}"] + [f"{v:.1f}" for v in lev] + [f"{full}/27", n]
    L = d[(d.module == "lattices") & (d.kind == "restated")]
    N = d[d.module == "numbers"]
    for cond, title in (("closed", "Reasoning alone"), ("code", "With a program of their own")):
        here = L[L.condition == cond]
        if not len(here):
            continue
        rows.append(f"\\multicolumn{{9}}{{@{{}}l}}{{\\emph{{{title}}}}} \\\\")
        for m in models(set(here.model)):
            rows.append(line(label(m), here[here.model == m], N[(N.model == m) & (N.condition == cond)]))
        rows.append("\\addlinespace")
    b = pd.read_csv(RES / "baselines.csv")
    rows.append("\\multicolumn{9}{@{}l}{\\emph{Without a language model}} \\\\")
    for name in ("trained model", "textbook rules", "literal reader", "best constant"):
        rows.append(line({"textbook rules": "textbook reader"}.get(name, name).capitalize(), b[b.baseline == name], None))
    truss = s["numbers_shortcuts"]["TRUSS"]
    right, n = sum(v[0] for v in truss.values()), sum(v[1] for v in truss.values())
    rows.append(["Analysis with ball joints", "--", "--", "--", "--", "--", "--", "--", f"{100 * right / n:.1f}"])
    write("main", "@{}lrlrrrrrr@{}", ["& \\multicolumn{7}{c}{Core set} & Numbers \\\\ \\cmidrule(lr){2-8}\\cmidrule(l){9-9}",
                   "& All & 95\\% interval & Level 1 & Level 2 & Level 3 & Level 4 & All twelve & All \\\\"], rows)


def accuracy(d):
    a = pd.read_csv(RES / "accuracy_by_question.csv")
    a = a[a.condition == "closed"]
    ms = models(set(a.model))
    rows = []
    for q in QUESTIONS:
        r = [LEVEL[q], Q(q)]
        for m in ms:
            h = a[(a.model == m) & (a.question == q)].iloc[0]
            r += [f"{int(h.right)}/{int(h.n)}", f"{100 * h.lo:.0f}--{100 * h.hi:.0f}"]
        rows.append(r)
    head = ["& & " + " & ".join(f"\\multicolumn{{2}}{{c}}{{{label(m)}}}" for m in ms) + " \\\\ "
            + "".join(f"\\cmidrule(lr){{{3 + 2 * k}-{4 + 2 * k}}}" for k in range(len(ms))),
            "Level & Question" + " & right & interval (\\%)" * len(ms) + " \\\\"]
    write("accuracy", "@{}cl" + "r" * (2 * len(ms)) + "@{}", head, rows)


def lattices():
    core = json.loads((ROOT / "data" / "benchmark" / "lattices.json").read_text())
    rows, last = [], None
    for c in core:
        p, t = c["properties"], c["truth"]
        if last is not None and c["group"] != last:
            rows.append("\\addlinespace")
        last = c["group"]
        name = c["name"] or (c["looks_like"] + ", altered" if c["looks_like"] else c["group"])
        z = f"{p['z_min']}" if p["z_min"] == p["z_max"] else f"{p['z_min']}--{p['z_max']}"
        rows.append([c["key"], US(name), p["j"], p["b"], z, minus(p["maxwell"]), p["mechanisms"], p["selfstress"], p["soft_strains"],
                     t["RIGID"], "".join(str(p["exponent"][a]) for a in "xyz"), p["networks"], p["symmetry"],
                     f"{100 * c['removal_ratio']:.1f}"])
    write("lattices", "@{}llrrlrrrrlcrrr@{}", ["Key & Lattice & $j$ & $b$ & $Z$ & $b-3j+3$ & $m$ & $s$ & $k$ & rigid & $n_{x,y,z}$ & $n_{\\mathrm{net}}$ & sym. & left (\\%) \\\\"], rows)


def numbers(d):
    L = d[d.module == "numbers"]
    key = pd.read_csv(ROOT / "data" / "numbers" / "answer_key.csv")
    core = {c["key"]: c for c in json.loads((ROOT / "data" / "benchmark" / "lattices.json").read_text())}
    ms = models(set(L[L.condition == "closed"].model))
    rows = []
    fmt = {"MODULUS": lambda v: f"{v:,.0f}".replace(",", "{,}") if v >= 100 else f"{v:.1f}", "POISSON": lambda v: f"{v:.2f}",
           "SHARE": lambda v: f"{v:.0f}" if v < 99 else f"{v:.1f}"}
    for item in key.item.unique():
        k = item.split("-")[0]
        r = [k, core[k]["properties"]["b"], core[k]["truth"]["EXPONENT"]]
        for q in QUANTITIES:
            t = float(key[(key.item == item) & (key.question == q)].truth.iloc[0])
            r.append(fmt[q](t))
            for m in ms:
                h = L[(L.model == m) & (L.condition == "closed") & (L.item == item) & (L.question == q)].iloc[0]
                v = pd.to_numeric(h.answer, errors="coerce")
                s = "--" if v != v else fmt[q](v)
                r.append(f"\\textbf{{{s}}}" if grade_quantity(q, v, t) else s)
        rows.append(r)
    c = 1 + len(ms)
    head = ["& & & " + " & ".join(f"\\multicolumn{{{c}}}{{c}}{{{Q(q)}}}" for q in QUANTITIES) + " \\\\ "
            + "".join(f"\\cmidrule(lr){{{4 + c * i}-{3 + c * (i + 1)}}}" for i in range(3)),
            "Key & $b$ & $n$" + (" & exact" + "".join(f" & {label(m).split()[0]}" for m in ms)) * 3 + " \\\\"]
    write("numbers_items", "@{}lrr" + "r" * (3 * c) + "@{}", head, rows)


def invariance():
    t = pd.read_csv(RES / "invariance.csv")
    what = {"same text again": "same text again", "offset list instead of drawing": "offset list", "misleading name": "false name",
            "scrambling the drawing": "standard to restated drawing"}
    rows = []
    for m in models(set(t.model)):
        for c, short in what.items():
            h = t[(t.model == m) & (t.change == c)]
            if len(h):
                h = h.iloc[0]
                rows.append([label(m), short, h.lattices, pc(h.accuracy_first), pc(h.accuracy_second),
                             f"${100 * h.difference:+.1f}$", f"${100 * h.lo:.1f}$ to ${100 * h.hi:.1f}$",
                             f"{h.p:.3f}" if h.p >= 0.001 else "$<0.001$", f"{h.p_holm:.3f}" if h.p_holm >= 0.001 else "$<0.001$",
                             pc(h.same_answer)])
        rows.append("\\addlinespace")
    write("invariance", "@{}llrrrrlrrr@{}", ["Model & Change & Lattices & before & after & difference & 95\\% interval & $p$ & $p$ (Holm) & same \\\\"],
          rows[:-1])


def rules():
    r = pd.read_csv(RES / "rule_study.csv")
    nice = {"drawn cell: b - 3j + 6 >= 0": "drawn cell, $b-3j+6\\ge0$", "periodic: b - 3j + 3 >= 0": "periodic, $b-3j+3\\ge0$",
            "periodic: b - 3j + 3 >= 6": "periodic, $b-3j+3\\ge6$", "mean connectivity >= 6": "mean connectivity $\\ge6$",
            "mean connectivity >= 12": "mean connectivity $\\ge12$"}
    rows = []
    for t, title in (("rigid under every strain", "Rigid under every strain"), ("exponent 1 along an axis", "Exponent $n=1$ along a cube axis")):
        rows.append(f"\\multicolumn{{8}}{{@{{}}l}}{{\\emph{{{title}}}}} \\\\")
        for _, h in r[r.target == t].iterrows():
            rows.append([nice[h.rule], f"{h.tp:,}", f"{h.fp:,}", f"{h.fn:,}", f"{h.tn:,}", pc(h.accuracy), pc(h.precision), pc(h.recall)])
        rows.append("\\addlinespace")
    write("rules", "@{}lrrrrrrr@{}", ["Rule & true pos. & false pos. & false neg. & true neg. & accuracy & precision & recall \\\\"], rows[:-1])


def cells():
    """Common unit cells: count of the drawing against the exact properties."""
    t = pd.read_csv(RES / "common_cells.csv")
    rows = [[h.cell, h.struts_drawn, h.nodes_drawn, minus(int(h.count_drawn)), h.struts, h.nodes, minus(int(h.count_periodic)), h.mechanisms,
             h.selfstress, h.free_strains, h.rigid, f"{h.nx}{h.ny}{h.nz}", f"{1e6 * h.Ex:,.0f}", f"{1e6 * h.Ez:,.0f}"] for h in t.itertuples()]
    write("cells", "@{}lrrrrrrrrrlcrr@{}",
          ["Cell & $b_{\\mathrm d}$ & $j_{\\mathrm d}$ & $b_{\\mathrm d}-3j_{\\mathrm d}+6$ & $b$ & $j$ & $b-3j+3$ & $m$ & $s$ & $k$ & rigid & $n_{x,y,z}$ & $E_x$ & $E_z$ \\\\"], rows)


def solids(d):
    s = d[(d.module == "solids") & (d.condition == "closed") & (d.kind == "restated")]
    ms = models(set(s.model))
    meta = json.loads((ROOT / "data" / "benchmark" / "solids.json").read_text())
    rows = []
    for c in meta:
        t = c["truth"]
        r = [c["key"], c["name"] or "unnamed", f"{t['VOLUME']:.1f}", t["SOLIDNETS"], t["VOIDNETS"], t["SYMMETRY"], t["SWAP"]]
        for m in ms:
            h = s[(s.model == m) & (s.key == c["key"])]
            r.append(f"{int(h.correct.sum())}/5")
        rows.append(r)
    rows.append("\\midrule")
    rows.append(["", "right answers", "", "", "", "", ""] + [f"{int(s[s.model == m].correct.sum())}/{len(s[s.model == m])}" for m in ms])
    write("solids", "@{}llrrrrl" + "r" * len(ms) + "@{}", ["Key & Solid & vol.\\ (\\%) & solid nets & void nets & sym. & swap & " + " & ".join(label(m) for m in ms) + " \\\\"], rows)


def procedures():
    p = pd.read_csv(RES / "procedures.csv")
    short = {"correct procedure": "correct", "LIT": "literal", "RULE": "rule", "RULE-Z": "rule, 12 struts", "RULE-M": "rule, count",
             "CLASS": "class", "DEF": "default", "AFF": "affine", "unexplained": "none of these"}
    ms = models(set(p.model))
    rows = []
    for q in QUESTIONS:
        order = [x for x in short if x in set(p[p.question == q].procedure)]
        for k, name in enumerate(order):
            r = [Q(q) if k == 0 else "", short[name]]
            for m in ms:
                h = p[(p.model == m) & (p.question == q) & (p.procedure == name)]
                r.append("--" if not len(h) else f"{100 * h.weight.iloc[0]:.0f} ({100 * h.lo.iloc[0]:.0f}--{100 * h.hi.iloc[0]:.0f})")
            rows.append(r)
        rows.append("\\addlinespace")
    write("procedures", "@{}ll" + "r" * len(ms) + "@{}", ["Question & Procedure & " + " & ".join(label(m) for m in ms) + " \\\\"], rows[:-1])


def trained():
    """Right answers of the trained model for three sets of training data (script 16)."""
    t = pd.read_csv(RES / "baseline_sensitivity.csv")
    nice = {"all": "whole pool", "without core": "without the 11 lattices (main text)",
            "without eleven": "without 11 random lattices (control)"}
    mean = lambda v: (Decimal(int(v.sum())) / len(v)).quantize(Decimal("0.1"), ROUND_HALF_UP)       # 270.45 gives 270.5
    rows = []
    for k, name in nice.items():
        h = t[t.training == k]
        rows.append([name, f"{int(h.lattices.iloc[0]):,}"] + [f"{mean(h[c])} ({h[c].min()}--{h[c].max()})" for c in
                                                              ("right", "right_in_pool", "right_others")])
    write("trained", "@{}lrrrr@{}", ["Training data & Lattices & All (324) & In the pool (120) & Others (204) \\\\"], rows)


def runs():
    r = pd.read_csv(ROOT / "data" / "responses" / "run_log.csv", keep_default_na=False)
    g = pd.read_csv(RES / "runs.csv")
    full = dict(haiku="claude-haiku-5-5-medium", sonnet="claude-sonnet-5-6-medium", opus="claude-opus-5-6-medium",
                gpt="gpt-6-3-medium")
    rows = []
    for m in full:
        for _, h in r[r.model == m].sort_values(["condition", "file"]).iterrows():
            stem = h.file.replace("_again", "")
            t = g[(g.model == full[m]) & (g.condition == h.condition) & (g.file == stem)]
            both = "both\\_sets" if h.file == "both_sets" else h.file.replace("_", "\\_")
            if h.file == "both_sets":
                t = g[(g.model == full[m]) & (g.condition == "code")]
            acc = "--" if "_again" in h.file or not len(t) else pc(t.accuracy.iloc[0])
            rows.append([label(full[m]), both, h.condition, f"{int(h.tokens):,}" if h.tokens else "--",
                         h.tool_uses or "--", f"{float(h.seconds):.0f}" if h.seconds else "--", acc])
        rows.append("\\addlinespace")
    write("runs", "@{}lllrrrr@{}", ["Model & Question file & Condition & Tokens & Tool calls & Time (s) & Right (\\%) \\\\"], rows[:-1],
          "\\textbf{All runs of the evaluation} (December 2026).\\label{tab:runs}")


def pilot():
    t = pd.read_csv(RES / "pilot.csv")
    nm = {"claude-haiku-5-5": "Haiku 5.5", "claude-sonnet-5-6": "Sonnet 5.6", "claude-opus-5-6": "Opus 5.6"}
    rows = [[nm[m], *(f"{int(h.right.iloc[0])}/72 ({pc(h.accuracy.iloc[0])}\\%)" for h in
                      (t[(t.model == m) & (t.effort == e)] for e in ("low", "medium")))] for m in nm]
    write("pilot", "@{}lrr@{}", ["Model & Low effort & Medium effort \\\\"], rows)


def main():
    d = pd.read_csv(RES / "graded.csv", keep_default_na=False)
    d["correct"] = d.correct.astype(int)
    s = json.loads((RES / "summary.json").read_text())
    main_table(d, s)
    accuracy(d)
    lattices()
    numbers(d)
    invariance()
    rules()
    cells()
    solids(d)
    procedures()
    trained()
    runs()
    pilot()
    print("tables in", OUT, sorted(p.name for p in OUT.glob("*.tex")))


if __name__ == "__main__":
    main()
