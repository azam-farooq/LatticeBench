"""Step 7. All data figures, drawn from the CSV files in data/results.

Usage:  python scripts/07_figures.py [fig3 fig4 ...]
Output: figures/svg/<name>.svg   text stays text, so every label can be edited
        figures/pdf/<name>.pdf   the same drawing for LaTeX

Models that you add with 04_run_models.py appear in all figures by themselves.
"""
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                    # noqa: E402
import numpy as np                                                 # noqa: E402
import pandas as pd                                                # noqa: E402
from matplotlib.colors import LinearSegmentedColormap              # noqa: E402
from matplotlib.lines import Line2D                                # noqa: E402
from matplotlib.patches import Patch                               # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench.questions import LEVEL, LEVEL_NAME, QUESTIONS     # noqa: E402

RES, FIG = ROOT / "data" / "results", ROOT / "figures"
INK, GREY, PALE = "#1F2933", "#6B6B6B", "#C9CED6"
GREEN, RED = "#007A5A", "#D55E00"
KNOWN = {"claude-haiku-5-5-medium": ("Haiku 5.5", "#E69F00", "o"),
         "claude-sonnet-5-6-medium": ("Sonnet 5.6", "#56B4E9", "s"),
         "claude-opus-5-6-medium": ("Opus 5.6", "#0072B2", "D"),
         "gpt-6-3-medium": ("GPT-6.3", "#C2588F", "^")}
SPARE = [("#009E73", "v"), ("#8C6D31", "P"), ("#7F3C8D", "X"), ("#444444", "<"), ("#A05195", ">")]
LEVEL_COLOUR = {1: "#0072B2", 2: "#007A5A", 3: "#D55E00", 4: "#A8488C"}
SHORTCUT = {"LIT": "literal reading", "RULE": "counting rule", "RULE-M": "counting rule", "RULE-Z": "12 struts per node",
            "CLASS": "rigid means n = 1", "DEF": "default value", "AFF": "affine estimate"}

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "Helvetica", "DejaVu Sans"],
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 9, "legend.fontsize": 8, "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5, "axes.titlelocation": "left", "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 0.7, "xtick.major.width": 0.7, "ytick.major.width": 0.7, "xtick.major.size": 3, "ytick.major.size": 3,
    "legend.frameon": False, "text.color": INK, "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK,
    "ytick.color": INK, "svg.fonttype": "none", "pdf.fonttype": 42, "mathtext.default": "regular", "savefig.dpi": 300,
    "svg.hashsalt": "latticebench"})


def style(models):
    """Name, colour and marker of every model, in a fixed order."""
    out, spare = {}, iter(SPARE)
    order = [m for m in KNOWN if m in models] + sorted(m for m in models if m not in KNOWN)
    for m in order:
        if m in KNOWN:
            out[m] = KNOWN[m]
        else:
            c, k = next(spare, ("#888888", "o"))
            out[m] = (m, c, k)
    return out


def letter(ax, s, dx=-0.02, dy=1.0, pad=(-6, 5)):
    ax.annotate(s, xy=(dx, dy), xycoords="axes fraction", xytext=pad, textcoords="offset points",
                fontsize=10, fontweight="bold", ha="right", va="bottom")


def save(fig, name):
    for kind in ("svg", "pdf"):
        (FIG / kind).mkdir(parents=True, exist_ok=True)
        # no date in the files, so that a second run gives identical files
        fig.savefig(FIG / kind / f"{name}.{kind}", metadata={"svg": {"Date": None}, "pdf": {"CreationDate": None}}[kind])
    return fig


# ------------------------------------------------------------------ Figure 3: counting rules on random lattices

def fig3():
    t = pd.read_csv(RES / "pool_table.csv")
    r = pd.read_csv(RES / "rule_study.csv")
    fig = plt.figure(figsize=(7.2, 5.7))
    gs = fig.add_gridspec(2, 2, height_ratios=(1, 1), width_ratios=(1.18, 1), hspace=0.62, wspace=0.34,
                          left=0.085, right=0.985, top=0.895, bottom=0.08)

    # a  count against behaviour
    ax = fig.add_subplot(gs[0, 0])
    some = (t[["n_x", "n_y", "n_z"]] == 1).any(axis=1)
    kind = np.where(t.rigid == 1, 0, np.where(some, 1, 2))
    lo, hi = -12, 24
    x = np.arange(lo, hi + 1)
    m = t.maxwell_periodic.clip(lo, hi)
    n = np.array([[((m == v) & (kind == k)).sum() for v in x] for k in range(3)])
    share = n / np.maximum(n.sum(0), 1)
    bottom = np.zeros(len(x))
    for k, (c, lab) in enumerate([("#0072B2", "rigid under every strain"), ("#9BC9E8", "not rigid, n = 1 along some axis"),
                                  ("#E3E6EA", "not rigid, n = 2 along all axes")]):
        ax.bar(x, 100 * share[k], 1.0, bottom=100 * bottom, color=c, edgecolor="white", linewidth=0.4, label=lab)
        bottom += share[k]
    ax.axvline(-0.5, color=INK, lw=1, ls=(0, (4, 2)))
    ax.set(xlim=(lo - 0.5, hi + 0.5), ylim=(0, 100), xlabel="count for the periodic lattice, b \u2212 3j + 3",
           ylabel="share of lattices (%)")
    ax.set_xticks([-12, -6, 0, 6, 12, 18, 24], ["\u2264 \u221212", "\u22126", "0", "6", "12", "18", "\u2265 24"])
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=1, handlelength=1.1, labelspacing=0.25, borderaxespad=0.2)
    letter(ax, "a", pad=(-20, 26))

    # b  mechanisms predicted by the shortfall against the true number
    ax = fig.add_subplot(gs[0, 1])
    want, have = np.maximum(0, -t.maxwell_periodic).clip(upper=8), t.mechanisms.clip(upper=8)
    H = np.array([[((want == u) & (have == v)).sum() for u in range(9)] for v in range(9)], float)
    P = np.where(H.sum(0) > 0, 100 * H / np.maximum(H.sum(0), 1), np.nan)
    cmap = LinearSegmentedColormap.from_list("b", ["#FFFFFF", "#BBD9EE", "#4A9BD0", "#0B4F7D"])
    im = ax.imshow(np.where(H > 0, P, np.nan), origin="lower", cmap=cmap, vmin=0, vmax=100, aspect="auto")
    for u in range(9):
        for v in range(9):
            if H[v, u]:
                s = f"{P[v, u]:.0f}" if P[v, u] >= 0.5 else "<1"
                ax.text(u, v, s, ha="center", va="center", fontsize=7, color="white" if P[v, u] > 55 else INK)
    ax.set_xticks(range(9), [str(k) for k in range(8)] + ["\u2265 8"])
    ax.set_yticks(range(9), [str(k) for k in range(8)] + ["\u2265 8"])
    ax.set(xlabel="mechanisms expected from the count", ylabel="true number of mechanisms")
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("share of each column (%)", fontsize=8, color=GREY, pad=4)
    letter(ax, "b", pad=(-16, 3))

    # c  how good five rules are at finding the rigid lattices
    ax = fig.add_subplot(gs[1, 0])
    q = r[r.target == "rigid under every strain"].reset_index(drop=True)
    names = ["drawn cell, b \u2212 3j + 6 \u2265 0", "periodic, b \u2212 3j + 3 \u2265 0", "periodic, b \u2212 3j + 3 \u2265 6",
             "\u2265 6 struts per node (mean)", "\u2265 12 struts per node (mean)"]
    y = np.arange(len(q))[::-1]
    for dy, col, c, mk, lab in ((0.14, "precision", "#0072B2", "o", "lattices called rigid that are rigid"),
                                (-0.14, "recall", "#D55E00", "D", "rigid lattices that are found")):
        ax.hlines(y + dy, 100 * q[col + "_lo"], 100 * q[col + "_hi"], color=c, lw=1.4)
        ax.plot(100 * q[col], y + dy, mk, color=c, ms=5, label=lab)
    ax.axvline(100 * (t.rigid == 1).mean(), color=GREY, lw=0.8, ls=(0, (3, 2)))
    ax.set_yticks(y, names)
    ax.set(xlim=(-2, 102), ylim=(-0.6, len(q) - 0.4), xlabel="share (%)")
    ax.legend(loc="lower center", bbox_to_anchor=(0.32, 1.0), ncol=1, handlelength=1, labelspacing=0.25, borderaxespad=0.2)
    ax.grid(axis="x", color=PALE, lw=0.5)
    ax.set_axisbelow(True)
    box = ax.get_position()
    ax.set_position([0.245, box.y0, box.x1 - 0.245, box.height])
    letter(ax, "c", dx=0, pad=(-108, 24))

    # d  states of self-stress
    ax = fig.add_subplot(gs[1, 1])
    s = t.selfstress.clip(upper=24)
    v = np.arange(0, 25)
    a = np.array([((s == k) & (t.rigid == 1)).sum() for k in v])
    b = np.array([((s == k) & (t.rigid == 0)).sum() for k in v])
    ax.bar(v, b, 0.9, color="#E3E6EA", label="not rigid")
    ax.bar(v, a, 0.9, bottom=b, color="#0072B2", label="rigid")
    ax.axvline(5.5, color=INK, lw=1, ls=(0, (4, 2)))
    ax.set(xlabel="states of self-stress per cell", ylabel="number of lattices", xlim=(-0.7, 24.7))
    ax.set_xticks([0, 6, 12, 18, 24], ["0", "6", "12", "18", "\u2265 24"])
    ax.set_yticks([0, 500, 1000, 1500], ["0", "500", "1,000", "1,500"])
    ax.legend(loc="upper right", handlelength=1.1, labelspacing=0.25)
    letter(ax, "d", pad=(-26, 3))
    return save(fig, "fig3_rules")


# ------------------------------------------------------------------ Figure 4: accuracy

def fig4():
    a = pd.read_csv(RES / "accuracy_by_question.csv")
    a = a[a.condition == "closed"]
    S = style(set(a.model))
    base = json.loads((RES / "baselines_summary.json").read_text())
    cols = list(S) + ["trained model", "textbook rules", "literal reader", "best constant"]
    label = [S[m][0].replace(" ", "\n") for m in S] + ["trained\nmodel", "textbook\nreader", "literal\nreader", "best\nconstant"]
    M = np.full((len(QUESTIONS), len(cols)), np.nan)
    for j, m in enumerate(cols):
        for i, q in enumerate(QUESTIONS):
            if m in S:
                h = a[(a.model == m) & (a.question == q)]
                M[i, j] = 100 * h.accuracy.iloc[0] if len(h) else np.nan
            else:
                M[i, j] = 100 * base[m]["by_question"][q]
    fig = plt.figure(figsize=(7.2, 4.5))
    ax = fig.add_axes([0.125, 0.045, 0.505, 0.845])
    cmap = LinearSegmentedColormap.from_list("a", ["#FBE9DC", "#F4F5F7", "#BBD9EE", "#4A9BD0", "#0B4F7D"])
    gap = 0.35                                                     # space between levels and between groups of columns
    ys = [i + gap * (LEVEL[q] - 1) for i, q in enumerate(QUESTIONS)]
    xs = [j + (0.35 if j >= len(S) else 0) for j in range(len(cols))]
    for i, y in enumerate(ys):
        for j, x in enumerate(xs):
            v = M[i, j]
            ax.add_patch(plt.Rectangle((x - 0.48, y - 0.46), 0.96, 0.92, color=cmap(v / 100) if v == v else "#FFFFFF", lw=0))
            if v == v:
                ax.text(x, y, f"{v:.0f}", ha="center", va="center", fontsize=8, color="white" if v > 72 else INK)
    for lev in LEVEL_NAME:
        y = [v for v, q in zip(ys, QUESTIONS) if LEVEL[q] == lev]
        ax.add_patch(plt.Rectangle((-0.72, y[0] - 0.46), 0.1, y[-1] - y[0] + 0.92, color=LEVEL_COLOUR[lev], lw=0, clip_on=False))
    ax.set(xlim=(-0.8, xs[-1] + 0.55), ylim=(ys[-1] + 0.55, -0.55))
    ax.set_yticks(ys, QUESTIONS)
    ax.set_xticks(xs, label)
    ax.xaxis.tick_top()
    ax.tick_params(length=0, pad=3)
    for s in ax.spines.values():
        s.set_visible(False)
    letter(ax, "a", dx=0, pad=(-52, 22))

    # b  size of the lattice
    z = pd.read_csv(RES / "size_effect.csv")
    ax = fig.add_axes([0.73, 0.555, 0.255, 0.335])
    for m, (name, c, mk) in S.items():
        f = z[(z.model == m) & z.fitted.notna()]
        p = z[(z.model == m) & z.observed.notna()]
        ax.plot(f.struts, 100 * f.fitted, color=c, lw=1.6)
        ax.plot(p.struts, 100 * p.observed, mk, color=c, ms=3.4, alpha=0.75, mew=0, label=name)
    ax.set_xscale("log", base=2)
    ax.set_xticks([4, 8, 16, 32, 64], ["4", "8", "16", "32", "64"])
    ax.minorticks_off()
    ax.set(ylim=(0, 104), xlabel="struts per cell", ylabel="right answers (%)")
    if len(S) > 3:                                              # with more models the legend moves above the panel
        ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, handletextpad=0.1, columnspacing=0.8,
                  labelspacing=0.2, borderaxespad=0.2, fontsize=7)
    else:
        ax.legend(loc="lower left", handletextpad=0.1, labelspacing=0.2, borderaxespad=0, fontsize=7.5)
    letter(ax, "b", pad=(-24, 4))

    # c  groups of lattices
    g = pd.read_csv(RES / "accuracy_by_group.csv")
    g = g[g.condition == "closed"]
    order = ["textbook", "impostor", "random 16", "random 32", "random 64"]
    ax = fig.add_axes([0.73, 0.115, 0.255, 0.30])
    off = np.linspace(-0.22, 0.22, len(S)) if len(S) > 1 else [0]
    for d, (m, (name, c, mk)) in zip(off, S.items()):
        h = g[g.model == m].set_index("group").reindex(order)
        x = np.arange(len(order)) + d
        ax.vlines(x, 100 * h.lo, 100 * h.hi, color=c, lw=1.3)
        ax.plot(x, 100 * h.accuracy, mk, color=c, ms=4.4)
    ax.set_xticks(range(5), ["named", "altered", "random\n16", "random\n32", "random\n64"], fontsize=7)
    ax.set(ylim=(0, 104), ylabel="right answers (%)")
    ax.tick_params(axis="x", length=0)
    letter(ax, "c", pad=(-24, 4))
    return save(fig, "fig4_accuracy")


# ------------------------------------------------------------------ Figure 5: numbers

def fig5():
    d = pd.read_csv(RES / "numbers.csv")
    S = style(set(d.model))
    acc = pd.read_csv(RES / "accuracy_numbers.csv")
    closed = [m for m in S if ((d.model == m) & (d.condition == "closed")).any()]
    coded = [m for m in S if ((d.model == m) & (d.condition == "code")).any()]
    more = max(0, len(closed) - 2)                                 # every model after the second needs one more line in the legend of b
    fig = plt.figure(figsize=(7.2, 3.3 + 0.13 * more))
    ax = fig.add_axes([0.08, 0.145, 0.42, 0.78])
    lim = (0.4, 6000)
    ax.axvspan(20, 45, color="#F4F5F7", lw=0, zorder=0)
    ax.fill_between(lim, [0.9 * v for v in lim], [1.1 * v for v in lim], color="#CFDCE6", lw=0, zorder=1)
    M = d[(d.question == "MODULUS") & (d.value > 0)]
    for m in closed:
        name, c, mk = S[m]
        h = M[(M.model == m) & (M.condition == "closed")]
        sure = h.confidence >= 0.5
        ax.scatter(h.exact[~sure], h.value[~sure], marker=mk, s=21, facecolor="white", edgecolor=c, linewidth=1.1, zorder=3)
        ax.scatter(h.exact[sure], h.value[sure], marker=mk, s=24, facecolor=c, edgecolor=c, linewidth=1.1, zorder=4)
        ax.scatter([], [], marker=mk, s=24, facecolor=c, edgecolor=c, linewidth=1.1, label=name)
    ax.scatter([], [], marker="o", s=21, facecolor="white", edgecolor=GREY, linewidth=1.1, label="confidence below 50 %")
    if coded:
        h = M[M.condition == "code"]
        ax.scatter(h.exact, h.value, marker="+", s=40, color=INK, linewidth=0.8, zorder=5, label="with own program")
    ax.set(xscale="log", yscale="log", xlim=lim, ylim=lim, xlabel="correct modulus (millionths of the solid modulus)", ylabel="answer")
    ticks = [1, 10, 100, 1000]
    ax.set_xticks(ticks, ["1", "10", "100", "1,000"])
    ax.set_yticks(ticks, ["1", "10", "100", "1,000"])
    ax.minorticks_off()
    ax.text(3.2, 3300, "bending, n = 2", ha="center", fontsize=7.5, color=GREY)
    ax.text(330, 3300, "stretching, n = 1", ha="center", fontsize=7.5, color=GREY)
    ax.legend(loc="lower right", handletextpad=0.1, labelspacing=0.25, borderaxespad=0.1, fontsize=7.5)
    letter(ax, "a", pad=(-22, 3))

    ax = fig.add_axes([0.59, 0.145, 0.395, 0.62 - 0.018 * more])
    who = [(m, "closed") for m in closed] + [("TRUSS", "shortcut")]
    q3 = ["MODULUS", "POISSON", "SHARE"]
    w = 0.78 / len(who)
    for k, (m, cond) in enumerate(who):
        h = acc[(acc.model == m) & (acc.condition == cond)].set_index("question").reindex(q3)
        x = np.arange(3) - 0.39 + w * (k + 0.5)
        c = "#B4BBC4" if cond == "shortcut" else S[m][1]
        ax.bar(x, 100 * h.accuracy, 0.88 * w, color=c, label="exact analysis with ball joints" if cond == "shortcut" else S[m][0])
        for u, v in zip(x, h.accuracy):
            if v == 0:
                ax.text(u, 9.5, "0", ha="center", va="bottom", fontsize=7.5, color=INK)
        if cond != "shortcut" and h.confidence.notna().any():
            ax.hlines(100 * h.confidence, x - 0.44 * w, x + 0.44 * w, color=INK, lw=1.8, zorder=4)
    han, lab = ax.get_legend_handles_labels()
    han.append(Line2D([], [], color=INK, lw=1.8))
    lab.append("confidence stated by the model")
    if coded:
        h = acc[acc.condition == "code"].groupby("question").accuracy.min().reindex(q3)
        for u, v in zip(range(3), h):
            ax.hlines(100 * v, u - 0.42, u + 0.42, color=GREEN, lw=1.6, ls=(0, (4, 1.5)), zorder=5)
        han.append(Line2D([], [], color=GREEN, lw=1.6, ls=(0, (4, 1.5))))
        lab.append("with own program (" + ", ".join(S[m][0] for m in coded) + ")")
    ax.set_xticks(range(3), q3)
    ax.tick_params(axis="x", length=0)
    ax.set(ylim=(0, 104), ylabel="right answers (%)")
    ax.legend(han, lab, loc="lower left", bbox_to_anchor=(-0.02, 1.02), labelspacing=0.22, handlelength=1.5, borderaxespad=0.1, fontsize=7.5)
    letter(ax, "b", pad=(-22, 3 + (0.16 + 0.018 * more) * fig.get_figheight() * 72))
    return save(fig, "fig5_numbers")


# ------------------------------------------------------------------ Figure 6: which procedure explains the answers

def fig6():
    p = pd.read_csv(RES / "procedures.csv")
    S = style(set(p.model))
    groups = [("correct procedure", "#0072B2", ("correct procedure",)),
              ("literal reading", "#D55E00", ("LIT",)),
              ("counting rule", "#E69F00", ("RULE", "RULE-M", "RULE-Z", "CLASS")),
              ("default value", "#CC79A7", ("DEF",)),
              ("affine estimate", "#009E73", ("AFF",)),
              ("none of these", "#E3E6EA", ("unexplained",))]
    n = len(S)
    fig, axes = plt.subplots(1, n, figsize=(7.2, 3.5), sharey=True, squeeze=False)
    fig.subplots_adjust(left=0.125, right=0.985, top=0.80, bottom=0.115, wspace=0.10)
    ys = np.array([i + 0.35 * (LEVEL[q] - 1) for i, q in enumerate(QUESTIONS)])
    for k, (ax, (m, (name, c, mk))) in enumerate(zip(axes[0], S.items())):
        left = np.zeros(len(QUESTIONS))
        for lab, col, codes in groups:
            w = np.array([p[(p.model == m) & (p.question == q) & p.procedure.isin(codes)].weight.sum() for q in QUESTIONS])
            ax.barh(ys, 100 * w, 0.86, left=100 * left, color=col, edgecolor="white", linewidth=0.5, label=lab)
            left += w
        ax.set(xlim=(0, 100), ylim=(ys[-1] + 0.6, -0.6))
        ax.set_title(name, fontsize=9, pad=4)
        ax.set_yticks(ys, QUESTIONS)
        ax.tick_params(axis="y", length=0)
        ax.set_xticks([0, 50, 100] if n > 3 else [0, 25, 50, 75, 100])
        ends = ax.get_xticklabels()
        ends[0].set_ha("left")
        ends[-1].set_ha("right")
        ax.spines["left"].set_visible(False)
        letter(ax, "abcdefgh"[k], pad=(-4 if k else -52, 3))
    fig.supxlabel("share of answers explained by each procedure (%)", fontsize=8, x=0.555, y=0.01)
    h, l = axes[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", bbox_to_anchor=(0.555, 1.0), ncol=6, handlelength=1, columnspacing=1.1, handletextpad=0.4)
    return save(fig, "fig6_procedures")


# ------------------------------------------------------------------ Figure 7: the same lattice in other words

def fig7():
    t = pd.read_csv(RES / "invariance.csv")
    nm = pd.read_csv(RES / "naming.csv")
    S = style(set(t.model))
    what = [("same text again", "same text\nagain"), ("offset list instead of drawing", "offset\nlist"),
            ("scrambling the drawing", "scrambled\ndrawing"), ("misleading name", "wrong\nname")]
    what = [w for w in what if (t.change == w[0]).any()]
    fig = plt.figure(figsize=(7.2, 3.1))
    off = np.linspace(-0.2, 0.2, len(S)) if len(S) > 1 else [0]
    for pos, col, lo, hi, lab, ylim, let in (
            ([0.075, 0.155, 0.245, 0.75], "same_answer", "same_lo", "same_hi", "identical answers (%)", (0, 104), "a"),
            ([0.42, 0.155, 0.245, 0.75], "difference", "lo", "hi", "change in right answers\n(percentage points)", None, "b")):
        ax = fig.add_axes(pos)
        for d, (m, (name, c, mk)) in zip(off, S.items()):
            h = t[t.model == m].set_index("change").reindex([w[0] for w in what])
            x = np.arange(len(what)) + d
            ax.vlines(x, 100 * h[lo], 100 * h[hi], color=c, lw=1.4)
            ax.plot(x, 100 * h[col], mk, color=c, ms=5, label=name)
        ax.set_xticks(range(len(what)), [w[1] for w in what])
        ax.tick_params(axis="x", length=0)
        ax.set(ylabel=lab, xlim=(-0.5, len(what) - 0.5))
        if ylim:
            ax.set_ylim(*ylim)
            ax.legend(loc="lower left", handletextpad=0.1, labelspacing=0.25, borderaxespad=0.2)
        else:
            ax.axhline(0, color=GREY, lw=0.8)
        letter(ax, let, pad=(-24, 3))
    ax = fig.add_axes([0.775, 0.155, 0.21, 0.75])
    w = 0.36
    for k, (m, (name, c, mk)) in enumerate(S.items()):
        for q, kind in enumerate(("restated", "named")):
            h = nm[(nm.model == m) & (nm.kind == kind)]
            if not len(h):
                continue
            v = 100 * h.followed_name.iloc[0] / h.name_would_be_wrong.iloc[0]
            ax.bar(k + (q - 0.5) * w, v, w * 0.92, facecolor=c if q else "white", edgecolor=c, linewidth=1.1)
            ax.text(k + (q - 0.5) * w, v + 0.15, f"{h.followed_name.iloc[0]}", ha="center", va="bottom", fontsize=7.5)
    ax.set_xticks(range(len(S)), [v[0].replace(" ", "\n") for v in S.values()], fontsize=7)
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel("answers equal to those of\nthe wrongly named lattice (%)")
    top = max(12, ax.get_ylim()[1] * 1.25)
    ax.set_ylim(0, top)
    ax.legend([Patch(facecolor="white", edgecolor=GREY), Patch(facecolor=GREY, edgecolor=GREY)], ["without name", "with name"],
              loc="upper right", handlelength=1, labelspacing=0.25, borderaxespad=0.1)
    letter(ax, "c", pad=(-26, 3))
    return save(fig, "fig7_restating")


# ------------------------------------------------------------------ Figure 8: confidence and coherence

def fig8():
    k = pd.read_csv(RES / "coherence.csv")
    g = pd.read_csv(RES / "graded.csv", keep_default_na=False)
    g["confidence"] = pd.to_numeric(g.confidence, errors="coerce")
    g = g[(g.module != "solids") & (g.condition == "closed") & g.confidence.notna()]
    S = style(set(g.model))
    fig = plt.figure(figsize=(7.2, 2.9))

    ax = fig.add_axes([0.075, 0.155, 0.255, 0.75])
    ax.plot([0, 100], [0, 100], color=GREY, lw=0.8, ls=(0, (3, 2)))
    for m, (name, col, mk) in S.items():
        h = g[g.model == m]
        bins = np.minimum((h.confidence * 10).astype(int), 9)
        t = pd.DataFrame(dict(c=h.confidence, y=h.correct, b=bins)).groupby("b").agg(c=("c", "mean"), y=("y", "mean"), n=("y", "size"))
        t = t[t.n >= 5]
        ax.plot(100 * t.c, 100 * t.y, color=col, lw=1.2)
        ax.scatter(100 * t.c, 100 * t.y, s=10 + 0.15 * t.n, marker=mk, color=col, zorder=3, linewidth=0)
    ax.set(xlim=(0, 103), ylim=(-2, 104), xlabel="stated confidence (%)", ylabel="right answers (%)")
    letter(ax, "a", pad=(-24, 3))

    ax = fig.add_axes([0.425, 0.155, 0.235, 0.75])
    for m, (name, col, mk) in S.items():
        h = g[g.model == m].sort_values("confidence", ascending=False)
        t = h.groupby("confidence", sort=False).correct.agg(["sum", "size"]).cumsum()
        cover, wrong = 100 * t["size"] / len(h), 100 * (1 - t["sum"] / t["size"])
        ax.plot(cover, wrong, color=col, lw=1.4)
        at = np.searchsorted(-t.index.values, -0.9, side="right") - 1        # last value with confidence >= 90 %
        if at >= 0:
            ax.plot(cover.iloc[at], wrong.iloc[at], mk, color=col, ms=6, mec="white", mew=0.6)
    ax.set(xlim=(0, 102), ylim=(-1.5, None), xlabel="answers kept, surest first (%)", ylabel="wrong among those kept (%)")
    ax.legend([Line2D([], [], color=v[1], marker=v[2], ms=5, lw=1.2) for v in S.values()], [v[0] for v in S.values()],
              loc="upper left", handlelength=1.6, labelspacing=0.25, borderaxespad=0.1)
    letter(ax, "b", pad=(-24, 3))

    ax = fig.add_axes([0.765, 0.155, 0.22, 0.60])
    w = 0.42
    k = k[k.condition == "closed"]
    for i, (m, (name, col, mk)) in enumerate(S.items()):
        for q, h in enumerate((k[(k.model == m) & (k.broken == 0)], k[(k.model == m) & (k.broken > 0)])):
            if not len(h):
                continue
            x = i + (q - 0.5) * w
            v = 100 * h.accuracy.round(4)
            for value, n in v.value_counts().items():                          # equal values side by side
                off = (np.arange(n) - (n - 1) / 2) * min(0.05, 0.36 / max(n, 1))
                ax.scatter(x + off, np.full(n, value), s=9, marker=mk, facecolor=col if q == 0 else "white", edgecolor=col,
                           linewidth=0.7, zorder=3)
            ax.hlines(v.mean(), x - 0.19, x + 0.19, color=INK, lw=1.8, zorder=4)
            ax.text(x, 2, str(len(h)), ha="center", fontsize=7, color=GREY)
    ax.set_xticks(range(len(S)), [v[0].replace(" ", "\n") for v in S.values()], fontsize=7)
    ax.tick_params(axis="x", length=0)
    ax.set(ylim=(0, 104), xlim=(-0.5, len(S) - 0.5), ylabel="right answers per\ndescription (%)")
    ax.legend([Line2D([], [], color=GREY, marker="o", ls="", ms=4), Line2D([], [], color=GREY, marker="o", ls="", ms=4, mfc="white"),
               Line2D([], [], color=INK, lw=1.8)], ["passes all six checks", "breaks at least one", "mean"], loc="lower left",
              bbox_to_anchor=(-0.02, 1.0), handlelength=1.1, labelspacing=0.2, borderaxespad=0.1, fontsize=7.5)
    letter(ax, "c", pad=(-26, 34))
    return save(fig, "fig8_confidence")


ALL = dict(fig3=fig3, fig4=fig4, fig5=fig5, fig6=fig6, fig7=fig7, fig8=fig8)

if __name__ == "__main__":
    for name in sys.argv[1:] or ALL:
        plt.close(ALL[name]())
        print("drawn:", name)
