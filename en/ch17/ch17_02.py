# Chapter 17 The Name of a Metric Changes the Result — code 2
import numpy as np
import pandas as pd

def depletion_metrics(balance, start_age, alive):
    """balance: real balances, shape (paths, years).
    alive: age -> probability of being alive at that age."""
    ages = start_age + np.arange(balance.shape[1])
    hit = (balance <= 0)
    dep_age = np.where(hit.any(1), ages[hit.argmax(1)], np.inf)  # D_i
    out = {f"depleted by {a}": (dep_age <= a).mean()
           for a in (85, 90, 95)}                               # P_a
    out["survival-weighted depletion"] = np.mean(
        [alive.get(a, 0.0) if np.isfinite(a) else 0.0           # S(D_i)
         for a in dep_age])
    return out

def shortfall_rate(withdrawal, floor=0.75):
    """Share of paths where the real withdrawal falls below floor times the first year's in any single year."""
    return (withdrawal < floor * withdrawal[:, [0]]).any(1).mean()

def verdict_counts(verdicts, base_prob, lo=0.05, hi=0.95):
    """verdicts: verdict per cell. base_prob: benchmark failure probability, cells x samples."""
    ok = base_prob.apply(lambda r: r.between(lo, hi).all(), axis=1)
    return {"all cells": verdicts.value_counts(normalize=True),
            "distinguishable cells": verdicts[ok].value_counts(normalize=True)}
