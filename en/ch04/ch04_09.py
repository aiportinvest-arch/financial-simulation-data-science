# Chapter 4 Gaps in Korean Market Data — code 9
import pandas as pd

def zero_sum_check(flows, tol=0.001):
    """flows: net buying by date x investor group. Days whose sum is not 0."""
    gross = flows.abs().sum(axis=1) / 2           # rough trading size
    ratio = flows.sum(axis=1).abs() / gross.where(gross > 0)
    return ratio[ratio > tol]

def members_on(snap, day):
    """The latest holdings snapshot received on or before day."""
    seen = snap[snap["got"] <= pd.Timestamp(day)]
    if seen.empty:
        raise LookupError(f"No holdings snapshot on or before {day}")
    return seen[seen["got"] == seen["got"].max()]
