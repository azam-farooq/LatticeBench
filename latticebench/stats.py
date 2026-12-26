"""Statistics used in the paper. All resampling is done over lattices, never over questions."""
from __future__ import annotations

import itertools
import math

import numpy as np


def cluster_ci(values, clusters, draws=10_000, seed=1):
    """Mean with a 95 % percentile interval from resampling whole clusters."""
    values = np.asarray(values, float)
    names, idx = np.unique(np.asarray(clusters), return_inverse=True)
    total, count = np.bincount(idx, values), np.bincount(idx)
    rng = np.random.default_rng(seed)
    w = rng.multinomial(len(names), np.full(len(names), 1 / len(names)), size=draws)
    est = (w @ total) / (w @ count)
    lo, hi = np.percentile(est, [2.5, 97.5])
    return float(values.mean()), float(lo), float(hi)


def wilson(k, n, z=1.959964):
    if n == 0:
        return float("nan"), float("nan"), float("nan")
    p, d = k / n, 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - h, c + h


def sign_flip(differences, draws=200_000, seed=1):
    """Two-sided sign-flip test of a zero mean; exact for up to 16 lattices."""
    d = np.asarray(differences, float)
    obs = abs(d.mean())
    k = len(d)
    if k <= 16:
        signs = np.array(list(itertools.product((1, -1), repeat=k)))
        null = np.abs((signs * d).mean(1))
        return float((null >= obs - 1e-12).mean())
    rng = np.random.default_rng(seed)
    signs = rng.choice((1, -1), size=(draws, k))
    null = np.abs((signs * d).mean(1))
    return float(((null >= obs - 1e-12).sum() + 1) / (draws + 1))


def holm(p):
    """Holm-adjusted p-values."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    out, running = np.empty(len(p)), 0.0
    for rank, k in enumerate(order):
        running = max(running, (len(p) - rank) * p[k])
        out[k] = min(1.0, running)
    return out


def calibration(conf, correct, bins=10):
    """Brier score, expected calibration error and the points of a reliability curve."""
    c, y = np.asarray(conf, float), np.asarray(correct, float)
    k = np.minimum((c * bins).astype(int), bins - 1)
    pts = [(float(c[k == b].mean()), float(y[k == b].mean()), int((k == b).sum()))
           for b in range(bins) if (k == b).any()]
    ece = sum(n * abs(a - b) for a, b, n in pts) / len(c)
    return float(((c - y) ** 2).mean()), float(ece), pts


def auroc(score, positive):
    """Chance that a right answer has a higher confidence than a wrong one."""
    s, y = np.asarray(score, float), np.asarray(positive, bool)
    if y.all() or (~y).all():
        return float("nan")
    from scipy.stats import rankdata
    r = rankdata(s)
    n1, n0 = y.sum(), (~y).sum()
    return float((r[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


# Chance that an answer given without any procedure takes one particular value.
BACKGROUND = dict(NODES=1 / 30, STRUTS=1 / 60, COORD=1 / 15, DENSITY=1 / 50, NETWORKS=1 / 6,
                  SYMMETRY=1 / 10, MAXWELL=1 / 40, MECHANISMS=1 / 20, RIGID=1 / 2, EXPONENT=1 / 2,
                  STIFFEST=1 / 5, REMOVAL=1 / 4)


def procedure_mixture(match, background, steps=2000):
    """Weights of the procedures that explain a set of answers best (maximum likelihood).

    match       answers x procedures, 1 where the procedure gives the observed answer
    background  probability of an answer under "none of these procedures"
    Returns one weight per procedure and, last, the weight of the background."""
    M = np.column_stack([np.asarray(match, float), np.full(len(match), background)])
    w = np.full(M.shape[1], 1 / M.shape[1])
    for _ in range(steps):
        post = M * w
        s = post.sum(1, keepdims=True)
        new = (post / s).mean(0)
        if np.abs(new - w).max() < 1e-9:
            break
        w = new
    return w
