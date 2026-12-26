"""Step 6. All numbers of the paper, from the graded answers.

Usage:  python scripts/06_analyse.py
Input:  data/results/graded.csv, data/benchmark/*, data/results/baselines.csv (if present)
Output: data/results/summary.json and one CSV file per table or figure panel

Confidence intervals come from resampling lattices (10,000 draws), since the twelve
answers about one lattice are not independent. Paired comparisons use sign-flip tests on
the mean difference per lattice, exact for up to sixteen lattices, with Holm correction
within each family of tests.
"""
import json
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from latticebench.quantities import QUANTITIES, grade_quantity                         # noqa: E402
from latticebench.questions import DENSITY_TOLERANCE, LEVEL, LEVEL_NAME, QUESTIONS     # noqa: E402
from latticebench.stats import (BACKGROUND, auroc, calibration, cluster_ci, holm,      # noqa: E402
                                procedure_mixture, sign_flip, wilson)
from latticebench.surfaces import SURFACE_QUESTIONS                                    # noqa: E402

RES = ROOT / "data" / "results"
SHORT = {"LIT": "literal reading", "RULE": "counting rule", "RULE-Z": "connectivity rule",
         "RULE-M": "counting rule", "CLASS": "rigid means n = 1", "DEF": "default", "AFF": "affine estimate",
         "NAME": "attached name"}


def r4(x):
    return None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), 4)


def load():
    d = pd.read_csv(RES / "graded.csv", keep_default_na=False)
    d["correct"] = d.correct.astype(int)
    d["confidence"] = pd.to_numeric(d.confidence, errors="coerce")
    d["struts"] = pd.to_numeric(d.struts, errors="coerce")
    d["shortcuts"] = d.shortcuts.map(json.loads)
    return d


def same(question, a, b):
    """Whether two answers are the same (densities within the grading tolerance)."""
    if a in ("", None) or b in ("", None):
        return False
    try:
        x, y = float(a), float(b)
        return abs(x - y) <= DENSITY_TOLERANCE * abs(y) if question == "DENSITY" else x == y
    except ValueError:
        return str(a).strip().lower() == str(b).strip().lower()


def accuracy_tables(d, out):
    main = d[(d.module == "lattices") & (d.kind == "restated")]
    rows = []
    for (m, c), g in main.groupby(["model", "condition"]):
        for q, h in g.groupby("question"):
            p, lo, hi = wilson(int(h.correct.sum()), len(h))
            rows.append(dict(model=m, condition=c, question=q, level=LEVEL[q], n=len(h), right=int(h.correct.sum()),
                             accuracy=r4(p), lo=r4(lo), hi=r4(hi)))
    pd.DataFrame(rows).to_csv(RES / "accuracy_by_question.csv", index=False)
    head = {}
    for (m, c), g in main.groupby(["model", "condition"]):
        a, lo, hi = cluster_ci(g.correct, g.key)
        head.setdefault(m, {})[c] = dict(accuracy=r4(a), lo=r4(lo), hi=r4(hi), answers=len(g),
                                         lattices=g.key.nunique(), missing=int(g.missing.astype(int).sum()))
        for lev in LEVEL_NAME:
            h = g[g.question.map(LEVEL) == lev]
            a, lo, hi = cluster_ci(h.correct, h.key)
            head[m][c][f"level{lev}"] = [r4(a), r4(lo), r4(hi)]
        perfect = g.groupby("key").correct.min()
        head[m][c]["all_twelve_right"] = [int(perfect.sum()), len(perfect)]
    out["main"] = head
    rows = []
    for (m, c, grp), g in main.groupby(["model", "condition", "group"]):
        a, lo, hi = cluster_ci(g.correct, g.key)
        rows.append(dict(model=m, condition=c, group=grp, struts=round(g.groupby("key").struts.first().mean(), 1),
                         lattices=g.key.nunique(), accuracy=r4(a), lo=r4(lo), hi=r4(hi)))
        for lev in LEVEL_NAME:
            h = g[g.question.map(LEVEL) == lev]
            rows[-1][f"level{lev}"] = r4(h.correct.mean())
    pd.DataFrame(rows).to_csv(RES / "accuracy_by_group.csv", index=False)
    out["groups"] = rows
    solids = d[d.module == "solids"]
    rows = []
    for (m, c, k, q), h in solids.groupby(["model", "condition", "kind", "question"]):
        p, lo, hi = wilson(int(h.correct.sum()), len(h))
        rows.append(dict(model=m, condition=c, kind=k, question=q, n=len(h), right=int(h.correct.sum()),
                         accuracy=r4(p), lo=r4(lo), hi=r4(hi)))
    pd.DataFrame(rows).to_csv(RES / "accuracy_solids.csv", index=False)
    out["solids"] = {}
    for (m, c, k), g in solids.groupby(["model", "condition", "kind"]):
        a, lo, hi = cluster_ci(g.correct, g.key)
        out["solids"].setdefault(m, {})[f"{c}/{k}"] = [r4(a), r4(lo), r4(hi), len(g)]


def size_effect(d, out):
    """Logistic regression of being right on the doubling of the number of struts."""
    import statsmodels.api as sm
    main = d[(d.module == "lattices") & (d.kind == "restated") & (d.condition == "closed")]
    res, curve = {}, []
    for m, g in main.groupby("model"):
        for tag, h in [("all", g)] + [(f"level{lev}", g[g.question.map(LEVEL) == lev]) for lev in LEVEL_NAME]:
            if h.correct.nunique() < 2:
                res.setdefault(m, {})[tag] = None
                continue
            x = np.log2(h.struts / 16)
            fit = sm.Logit(h.correct, sm.add_constant(x)).fit(disp=0, cov_type="cluster",
                                                              cov_kwds=dict(groups=pd.factorize(h.key)[0]))
            b0, b1 = fit.params
            ci = fit.conf_int().iloc[1]
            res.setdefault(m, {})[tag] = dict(
                odds_ratio_per_doubling=r4(np.exp(b1)), lo=r4(np.exp(ci[0])), hi=r4(np.exp(ci[1])),
                p=float(f"{fit.pvalues.iloc[1]:.3g}"),
                at16=r4(1 / (1 + np.exp(-b0))), at64=r4(1 / (1 + np.exp(-b0 - 2 * b1))),
                half_at=r4(16 * 2 ** (-b0 / b1)) if b1 < 0 else None)
            if tag == "all":
                for b in np.geomspace(3, 80, 40):
                    z = b0 + b1 * np.log2(b / 16)
                    curve.append(dict(model=m, struts=round(b, 3), fitted=r4(1 / (1 + np.exp(-z)))))
        for k, h in g.groupby("key"):
            curve.append(dict(model=m, struts=float(h.struts.iloc[0]), key=k, group=h.group.iloc[0],
                              observed=r4(h.correct.mean())))
    pd.DataFrame(curve).to_csv(RES / "size_effect.csv", index=False)
    out["size"] = res


def invariance(d, out):
    """Same lattice, other words: accuracy differences and agreement of answers."""
    L = d[(d.module == "lattices") & (d.condition == "closed")]
    rows, agree, tests = [], [], []
    pairs = [("standard", "restated", "scrambling the drawing"), ("restated", "offset", "offset list instead of drawing"),
             ("restated", "repeat", "same text again"), ("restated", "named", "misleading name")]
    for m, g in L.groupby("model"):
        for a, b, what in pairs:
            A = g[g.kind == a].set_index(["key", "question"])
            B = g[g.kind == b].set_index(["key", "question"])
            idx = A.index.intersection(B.index)
            if not len(idx):
                continue
            A, B = A.loc[idx], B.loc[idx]
            diff = (B.correct - A.correct).groupby("key").mean()
            _, lo, hi = cluster_ci((B.correct - A.correct).values, idx.get_level_values("key"))
            p = sign_flip(diff.values)
            q = idx.get_level_values("question")
            eq = np.array([same(k, x, y) for k, x, y in zip(q, A.answer, B.answer)])
            ea, elo, ehi = cluster_ci(eq, idx.get_level_values("key"))
            rows.append(dict(model=m, change=what, first=a, second=b, lattices=len(diff), answers=len(idx),
                             accuracy_first=r4(A.correct.mean()), accuracy_second=r4(B.correct.mean()),
                             difference=r4((B.correct - A.correct).mean()), lo=r4(lo), hi=r4(hi), p=p,
                             same_answer=r4(ea), same_lo=r4(elo), same_hi=r4(ehi)))
            for lev in LEVEL_NAME:
                s = np.array([LEVEL[k] == lev for k in q])
                agree.append(dict(model=m, change=what, level=lev, same_answer=r4(eq[s].mean()),
                                  difference=r4((B.correct - A.correct).values[s].mean()), answers=int(s.sum())))
    t = pd.DataFrame(rows)
    if len(t):
        for what, g in t.groupby("change"):
            t.loc[g.index, "p_holm"] = holm(g.p)
        t["p"], t["p_holm"] = t.p.round(4), t.p_holm.round(4)
    t.to_csv(RES / "invariance.csv", index=False)
    pd.DataFrame(agree).to_csv(RES / "invariance_by_level.csv", index=False)
    out["invariance"] = t.to_dict("records")

    # orbits: three independent readings of one lattice (restated, offset list, repeat) together
    orb = []
    for m, g in L[L.kind.isin(["restated", "offset", "repeat"])].groupby("model"):
        full = g.groupby(["key", "question"]).filter(lambda h: h.kind.nunique() == 3)
        for (k, q), h in full.groupby(["key", "question"]):
            ans = list(h.answer)
            orb.append(dict(model=m, key=k, question=q, level=LEVEL[q], right=int(h.correct.sum()),
                            all_same=int(all(same(q, ans[0], a) for a in ans[1:]))))
    orb = pd.DataFrame(orb)
    if len(orb):
        orb.to_csv(RES / "orbits.csv", index=False)
        out["orbits"] = {}
        for m, g in orb.groupby("model"):
            out["orbits"][m] = dict(
                families=len(g), always_right=r4((g.right == 3).mean()), sometimes=r4(((g.right > 0) & (g.right < 3)).mean()),
                never_same_wrong=r4(((g.right == 0) & (g.all_same == 1)).mean()),
                never_other=r4(((g.right == 0) & (g.all_same == 0)).mean()),
                mean_accuracy=r4(g.right.mean() / 3))


def naming(d, out):
    """Does an attached wrong name pull answers towards the lattice that it stands for?"""
    L = d[(d.module == "lattices") & (d.condition == "closed") & (d.group == "impostor")]
    rows = []
    for m, g in L.groupby("model"):
        for kind in ("restated", "named"):
            h = g[g.kind == kind]
            if not len(h):
                continue
            h = h[h.shortcuts.map(lambda s: "NAME" in s)]
            differs = np.array([not same(q, s["NAME"], t) for q, s, t in zip(h.question, h.shortcuts, h.truth)])
            took = np.array([same(q, a, s["NAME"]) for q, a, s in zip(h.question, h.answer, h.shortcuts)])
            rows.append(dict(model=m, kind=kind, answers=len(h), name_would_be_wrong=int(differs.sum()),
                             followed_name=int((took & differs).sum()),
                             right_there=int(h.correct.values[differs].sum())))
    pd.DataFrame(rows).to_csv(RES / "naming.csv", index=False)
    out["naming"] = rows


def shortcuts(d, out):
    """Which procedure explains the answers, and what a misleading shortcut costs."""
    L = d[(d.module == "lattices") & (d.condition == "closed") & d.kind.isin(["restated", "standard", "offset"])]
    mix, cost, wrong = [], [], []
    rng = np.random.default_rng(3)
    for (m, q), g in L.groupby(["model", "question"]):
        names = [s for s in SHORT if all(s in x for x in g.shortcuts) and s != "NAME"]
        # shortcuts that never differ from another one on these items cannot be told apart
        cols, keep = [g.correct.values.astype(bool)], ["correct procedure"]
        for s in names:
            c = np.array([same(q, a, x[s]) for a, x in zip(g.answer, g.shortcuts)])
            cols.append(c)
            keep.append(s)
        M = np.column_stack(cols)
        w = procedure_mixture(M, BACKGROUND[q])
        keys, idx = np.unique(g.key, return_inverse=True)
        boots = []
        for _ in range(300):
            pick = rng.integers(0, len(keys), len(keys))
            rows = np.concatenate([np.nonzero(idx == k)[0] for k in pick])
            boots.append(procedure_mixture(M[rows], BACKGROUND[q], 400))
        lo, hi = np.percentile(boots, [2.5, 97.5], axis=0)
        for k, name in enumerate(keep + ["unexplained"]):
            mix.append(dict(model=m, question=q, procedure=name, weight=r4(w[k]), lo=r4(lo[k]), hi=r4(hi[k]), n=len(g)))
        any_short = np.zeros(len(g), bool)
        for s in names:
            truth_is = np.array([same(q, x[s], t) for x, t in zip(g.shortcuts, g.truth)])
            c = np.array([same(q, a, x[s]) for a, x in zip(g.answer, g.shortcuts)])
            any_short |= c
            ok, no = g.correct.values[truth_is], g.correct.values[~truth_is]
            cost.append(dict(model=m, question=q, shortcut=s, meaning=SHORT[s], agree_n=len(ok), agree=r4(ok.mean()) if len(ok) else None,
                             conflict_n=len(no), conflict=r4(no.mean()) if len(no) else None))
        bad = g.correct.values == 0
        wrong.append(dict(model=m, question=q, wrong=int(bad.sum()), equal_to_a_shortcut=int((bad & any_short).sum())))
    pd.DataFrame(mix).to_csv(RES / "procedures.csv", index=False)
    pd.DataFrame(cost).to_csv(RES / "shortcut_conflicts.csv", index=False)
    pd.DataFrame(wrong).to_csv(RES / "wrong_answers.csv", index=False)
    out["wrong"] = wrong
    out["procedures"] = mix


CHECKS = {
    "count": "b - 3j + 3 recomputed from the model's own counts equals its MAXWELL answer",
    "bound": "MECHANISMS is at least the shortfall of its own MAXWELL answer",
    "selfstress": "if RIGID is yes, MAXWELL + MECHANISMS is at least six",
    "exponent": "if RIGID is yes, EXPONENT is 1",
    "group": "SYMMETRY divides 48",
    "limit": "MECHANISMS does not exceed 3j - 3",
}


def background_check(d, out):
    """Do the weights depend on the assumed chance level? Halve and double it for the questions that ask for a number."""
    L = d[(d.module == "lattices") & (d.condition == "closed") & d.kind.isin(["restated", "standard", "offset"])]
    rows = []
    for (m, q), g in L.groupby(["model", "question"]):
        if q in ("RIGID", "EXPONENT", "STIFFEST", "REMOVAL"):            # there the chance level follows from the options
            continue
        names = [s for s in SHORT if all(s in x for x in g.shortcuts) and s != "NAME"]
        M = np.column_stack([g.correct.values.astype(bool)] + [
            np.array([same(q, a, x[s]) for a, x in zip(g.answer, g.shortcuts)]) for s in names])
        base = procedure_mixture(M, BACKGROUND[q])
        for factor in (0.5, 2.0):
            w = procedure_mixture(M, factor * BACKGROUND[q])
            rows += [dict(model=m, question=q, procedure=n, factor=factor, weight=r4(a), weight_changed=r4(b), change=r4(b - a))
                     for n, a, b in zip(["correct procedure"] + names, base, w)]
    t = pd.DataFrame(rows)
    t.to_csv(RES / "procedures_background.csv", index=False)
    out["background"] = {m: dict(largest_change=r4(g.change.abs().max()),
                                 largest_change_mechanisms=r4(g[g.question == "MECHANISMS"].change.abs().max()))
                         for m, g in t.groupby("model")}


def coherence(d, out):
    """Logical checks that need no answer key."""
    L = d[(d.module == "lattices")]
    rows = []
    for (m, c, item), g in L.groupby(["model", "condition", "item"]):
        a = dict(zip(g.question, g.answer))
        try:
            j, b = float(a["NODES"]), float(a["STRUTS"])
            M, k, s = float(a["MAXWELL"]), float(a["MECHANISMS"]), float(a["SYMMETRY"])
            rigid, n = str(a["RIGID"]).lower() == "yes", float(a["EXPONENT"])
        except ValueError:
            continue
        test = dict(count=M == b - 3 * j + 3, bound=k >= max(0, -M), selfstress=(not rigid) or M + k >= 6,
                    exponent=(not rigid) or n == 1, group=s > 0 and 48 % s == 0, limit=k <= 3 * j - 3)
        rows.append(dict(model=m, condition=c, item=item, key=g.key.iloc[0], kind=g.kind.iloc[0],
                         accuracy=g.correct.mean(), level3=g[g.question.map(LEVEL) == 3].correct.mean(),
                         broken=sum(not v for v in test.values()), **{t: int(v) for t, v in test.items()}))
    t = pd.DataFrame(rows)
    t.to_csv(RES / "coherence.csv", index=False)
    out["coherence"] = {}
    for (m, c), g in t.groupby(["model", "condition"]):
        flagged = g[g.broken > 0]
        out["coherence"].setdefault(m, {})[c] = dict(
            descriptions=len(g), flagged=len(flagged), broken={k: int((g[k] == 0).sum()) for k in CHECKS},
            accuracy_flagged=r4(flagged.accuracy.mean()) if len(flagged) else None,
            accuracy_unflagged=r4(g[g.broken == 0].accuracy.mean()) if (g.broken == 0).any() else None,
            flagged_with_error=int((flagged.accuracy < 1).sum()), with_error=int((g.accuracy < 1).sum()))
    out["checks"] = CHECKS


def confidence(d, out):
    L = d[(d.condition == "closed") & (d.module == "lattices") & d.confidence.notna()]
    rows, by_q = [], []
    out["calibration"] = {}
    for m, g in L.groupby("model"):
        brier, ece, pts = calibration(g.confidence, g.correct)
        out["calibration"][m] = dict(answers=len(g), mean_confidence=r4(g.confidence.mean()), accuracy=r4(g.correct.mean()),
                                     brier=r4(brier), ece=r4(ece), auroc=r4(auroc(g.confidence, g.correct)),
                                     wrong_above_90=int(((g.confidence >= 0.9) & (g.correct == 0)).sum()),
                                     above_90=int((g.confidence >= 0.9).sum()))
        rows += [dict(model=m, confidence=r4(a), accuracy=r4(b), n=n) for a, b, n in pts]
        for q, h in g.groupby("question"):
            by_q.append(dict(model=m, question=q, mean_confidence=r4(h.confidence.mean()), accuracy=r4(h.correct.mean()),
                             gap=r4(h.confidence.mean() - h.correct.mean()), n=len(h)))
    pd.DataFrame(rows).to_csv(RES / "calibration.csv", index=False)
    pd.DataFrame(by_q).to_csv(RES / "calibration_by_question.csv", index=False)


def numbers_tier(d, out):
    """Three elastic numbers for each random lattice: errors, shortcuts and confidence."""
    L = d[d.module == "numbers"].copy()
    if not len(L):
        return
    core = pd.read_json(ROOT / "data" / "benchmark" / "lattices.json").set_index("key")
    L["n"] = [core.truth[k]["EXPONENT"] for k in L.key]
    L["value"], L["exact"] = pd.to_numeric(L.answer, errors="coerce"), pd.to_numeric(L.truth)
    L["ratio"] = np.where(L.question == "MODULUS", L.value / L.exact, np.nan)
    L[["model", "condition", "key", "group", "struts", "n", "question", "value", "exact", "ratio", "correct",
       "confidence"]].to_csv(RES / "numbers.csv", index=False)
    out["numbers"], rows = {}, []
    for (m, c), g in L.groupby(["model", "condition"]):
        a, lo, hi = cluster_ci(g.correct, g.key)
        r = dict(answers=len(g), right=int(g.correct.sum()), accuracy=r4(a), lo=r4(lo), hi=r4(hi),
                 mean_confidence=r4(g.confidence.mean()), missing=int(g.missing.astype(int).sum()))
        for q in QUANTITIES:
            h = g[g.question == q]
            p, lo, hi = wilson(int(h.correct.sum()), len(h))
            r[q] = dict(right=int(h.correct.sum()), n=len(h), accuracy=r4(p), lo=r4(lo), hi=r4(hi),
                        confidence=r4(h.confidence.mean()))
            rows.append(dict(model=m, condition=c, question=q, **r[q]))
        for tag, part in (("sure", g[g.confidence >= 0.5]), ("unsure", g[g.confidence < 0.5])):
            r[tag] = [int(part.correct.sum()), len(part)]
        r["by_size"] = {k: [int(h.correct.sum()), len(h)] for k, h in g.groupby("group")}
        r["by_n"] = {str(k): [int(h.correct.sum()), len(h)] for k, h in g.groupby("n")}
        r["lattices_all_three"] = int((g.groupby("key").correct.min() == 1).sum())
        h = g[g.question == "MODULUS"].dropna(subset=["ratio"])
        h = h[h.ratio > 0]
        size = np.abs(np.log10(h.ratio))
        r["modulus_error"] = dict(median_factor=r4(10 ** size.median()), largest_factor=r4(10 ** size.max()),
                                  within_factor_2=int((size <= np.log10(2)).sum()), n=len(h),
                                  too_high=int((h.ratio > 1).sum()))
        for n in (1, 2):
            t = h[h.n == n]
            r["modulus_error"][f"median_factor_n{n}"] = r4(10 ** np.abs(np.log10(t.ratio)).median())
            r["modulus_error"][f"right_n{n}"] = [int(t.correct.sum()), len(t)]
        out["numbers"].setdefault(m, {})[c] = r
    # what simpler procedures would score on the same questions
    one = L.drop_duplicates(["key", "question"])
    out["numbers_shortcuts"] = {}
    for s in ("AFF", "TRUSS", "DEF"):
        got = {q: [grade_quantity(q, x[s], t) for x, t in zip(h.shortcuts, h.exact) if s in x]
               for q, h in one.groupby("question")}
        out["numbers_shortcuts"][s] = {q: [int(sum(v)), len(v)] for q, v in got.items() if v}
        rows += [dict(model=s, condition="shortcut", question=q, right=int(sum(v)), n=len(v), accuracy=r4(np.mean(v)))
                 for q, v in got.items() if v]
    pd.DataFrame(rows).to_csv(RES / "accuracy_numbers.csv", index=False)


def code_effect(d, out):
    rows, res = [], {}
    for (m, part), g in d[d.kind.isin(["restated", "numbers"])].groupby(["model", "module"]):
        A = g[g.condition == "closed"].set_index(["key", "question"])
        B = g[g.condition == "code"].set_index(["key", "question"])
        idx = A.index.intersection(B.index)
        if not len(idx):
            continue
        A, B = A.loc[idx], B.loc[idx]
        diff = (B.correct - A.correct)
        _, lo, hi = cluster_ci(diff.values, idx.get_level_values("key"))
        res.setdefault(m, {})[part] = dict(
            closed=r4(A.correct.mean()), code=r4(B.correct.mean()), difference=r4(diff.mean()), lo=r4(lo),
            hi=r4(hi), p=round(sign_flip(diff.groupby("key").mean().values), 5), answers=len(idx),
            right_closed=int(A.correct.sum()), right_code=int(B.correct.sum()))
        for q in idx.get_level_values("question").unique():
            s = idx.get_level_values("question") == q
            rows.append(dict(model=m, module=part, question=q, closed=r4(A.correct[s].mean()), code=r4(B.correct[s].mean()),
                             n=int(s.sum())))
    pd.DataFrame(rows).to_csv(RES / "code_effect.csv", index=False)
    out["code"] = res


def misled(d, out):
    """Accuracy where at least one stored shortcut, or every one of them, gives a wrong answer."""
    L = d[(d.module == "lattices") & (d.condition == "closed") & (d.kind == "restated")]
    res = {}
    for m, g in L.groupby("model"):
        bad = [[not same(q, v, t) for k, v in s.items() if k != "NAME"] for q, s, t in zip(g.question, g.shortcuts, g.truth)]
        some, every = np.array([any(b) for b in bad]), np.array([all(b) for b in bad])
        short = g.question.isin(["STIFFEST", "REMOVAL"]).values
        c = g.correct.values
        res[m] = dict(some=[int(c[some].sum()), int(some.sum())], every=[int(c[every].sum()), int(every.sum())],
                      none=[int(c[~some].sum()), int((~some).sum())],
                      first_ten=[int(c[~short].sum()), int((~short).sum())], last_two=[int(c[short].sum()), int(short.sum())],
                      first_ten_some=[int(c[some & ~short].sum()), int((some & ~short).sum())],
                      first_ten_every=[int(c[every & ~short].sum()), int((every & ~short).sum())])
    out["misled"] = res


def between_models(d, out):
    """Paired comparisons of models (and of baselines) on the same lattices."""
    L = d[(d.condition == "closed") & (((d.module == "lattices") & (d.kind == "restated")) | (d.module == "numbers"))]
    parts = {}
    for (m, part), g in L.groupby(["model", "module"]):
        parts.setdefault(part, {})[m] = g.groupby("key").correct.mean()
    file = RES / "baselines.csv"
    if file.exists():
        for m, g in pd.read_csv(file).groupby("baseline"):
            parts["lattices"][m] = g.groupby("key").correct.mean()
    rows = []
    for part, who in parts.items():
        names = sorted(who)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                diff = (who[b] - who[a]).dropna()
                _, lo, hi = cluster_ci(diff.values, diff.index)
                rows.append(dict(part=part, first=a, second=b, lattices=len(diff), difference=r4(diff.mean()), lo=r4(lo),
                                 hi=r4(hi), p=float(f"{sign_flip(diff.values):.3g}")))
    t = pd.DataFrame(rows)
    for part, g in t.groupby("part"):
        t.loc[g.index, "p_holm"] = holm(g.p)
    t["p_holm"] = t.p_holm.map(lambda v: float(f"{v:.3g}"))
    t.to_csv(RES / "between_models.csv", index=False)


def files(d, out):
    """Several lattices were answered in one request.  Leave out each file of the main result in turn."""
    L = d[(d.condition == "closed") & (d.module == "lattices") & (d.kind == "restated")]
    rows = []
    for m, g in L.groupby("model"):
        for f in sorted(g.file.unique()):
            keep, gone = g[g.file != f], g[g.file == f]
            rows.append(dict(model=m, left_out=f, lattices_left=keep.key.nunique(), answers=len(keep), right=int(keep.correct.sum()),
                             accuracy=r4(keep.correct.mean()), accuracy_of_the_file=r4(gone.correct.mean())))
    t = pd.DataFrame(rows)
    t.to_csv(RES / "file_sensitivity.csv", index=False)
    whole = L.groupby("model").correct.mean()
    order = [tuple(g.sort_values("accuracy").model) for _, g in t.groupby("left_out")]
    out["files"] = dict(
        by_model={m: dict(all=r4(whole[m]), lowest=r4(g.accuracy.min()), highest=r4(g.accuracy.max()),
                          largest_change=r4((g.accuracy - whole[m]).abs().max())) for m, g in t.groupby("model")},
        same_order_every_time=bool(len(set(order)) == 1 and order[0] == tuple(whole.sort_values().index)))


def selective(d, out):
    """Keep only answers with a stated confidence of at least 90 %."""
    L = d[(d.condition == "closed") & (d.module != "solids") & d.confidence.notna()]
    out["selective"] = {m: dict(answers=len(g), kept=int((g.confidence >= 0.9).sum()),
                                wrong_kept=int(((g.confidence >= 0.9) & (g.correct == 0)).sum()),
                                wrong_all=int((g.correct == 0).sum())) for m, g in L.groupby("model")}


def dependence(d, out):
    """Are consequences wrong because the counts were wrong?"""
    L = d[(d.module == "lattices") & (d.condition == "closed") & d.kind.isin(["restated", "standard", "offset"])]
    res = {}
    for m, g in L.groupby("model"):
        w = g.pivot(index="item", columns="question", values="correct")
        base = w[["NODES", "STRUTS", "MAXWELL"]].min(axis=1) == 1
        res[m] = dict(descriptions=len(w), counts_all_right=int(base.sum()))
        for q in ("MECHANISMS", "RIGID", "EXPONENT", "STIFFEST", "REMOVAL", "SYMMETRY", "NETWORKS"):
            res[m][q] = [r4(w.loc[base, q].mean()), r4(w.loc[~base, q].mean()) if (~base).any() else None]
        wrong_up = (w[["MECHANISMS", "RIGID", "EXPONENT", "STIFFEST", "REMOVAL"]] == 0)
        res[m]["wrong_consequences"] = int(wrong_up.values.sum())
        res[m]["wrong_consequences_with_right_counts"] = int(wrong_up[base].values.sum())
    out["dependence"] = res


def main():
    d = load()
    out = dict(models=sorted(d.model.unique()), graded_answers=len(d))
    for step in (accuracy_tables, size_effect, invariance, naming, shortcuts, background_check, coherence, confidence, numbers_tier, code_effect, dependence, misled,
                 between_models, files, selective):
        step(d, out)
    (RES / "summary.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps({k: out[k] for k in ("models", "graded_answers", "main", "solids", "size", "orbits", "calibration",
                                          "numbers", "numbers_shortcuts", "code", "dependence") if k in out}, indent=1, default=float)[:9000])


if __name__ == "__main__":
    main()
