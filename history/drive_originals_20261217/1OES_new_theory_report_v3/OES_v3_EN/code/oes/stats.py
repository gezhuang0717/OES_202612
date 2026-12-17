"""
oes.stats -- statistics that respect the fact that neighbouring filter values share masses.

chain_bootstrap(values, groups, stat, n_boot, seed)
    Block bootstrap: resample whole chains (groups) with replacement.  Filter values
    on one isotopic/isotonic chain share masses and are correlated; resampling chains
    keeps those correlations inside each block, so the spread of `stat` is honest.
    Returns (estimate, lo68, hi68, lo95, hi95).

explained_variance(exp, model) = 1 - mean((exp-model)^2) / mean(exp^2)
    Share of the experimental filter variance (about zero) captured by the model.
"""
import numpy as np


def chain_bootstrap(values, groups, stat=np.mean, n_boot=4000, seed=12345):
    values = np.asarray(values, float)
    groups = np.asarray(groups)
    ug = np.unique(groups)
    idx = {g: np.where(groups == g)[0] for g in ug}
    rng = np.random.default_rng(seed)
    est = float(stat(values))
    boots = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.choice(ug, size=len(ug), replace=True)
        sel = np.concatenate([idx[g] for g in pick])
        boots[b] = stat(values[sel])
    lo68, hi68, lo95, hi95 = np.percentile(boots, [15.865, 84.135, 2.5, 97.5])
    return est, float(lo68), float(hi68), float(lo95), float(hi95)


def explained_variance(exp, model):
    exp = np.asarray(exp, float); model = np.asarray(model, float)
    return 1.0 - np.mean((exp - model) ** 2) / np.mean(exp ** 2)


def rms(x):
    x = np.asarray(x, float)
    return float(np.sqrt(np.mean(x ** 2)))
