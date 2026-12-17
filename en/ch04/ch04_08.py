# Chapter 4 Gaps in Korean Market Data — code 8
import pandas as pd

def flow_score(net, turnover, window=250):
    """Standardize the net-buying ratio against the previous window days."""
    ratio = net / turnover.where(turnover > 0)
    past = ratio.shift(1)                 # leave today out of the baseline
    mean = past.rolling(window).mean()
    std = past.rolling(window).std()
    return (ratio - mean) / std.where(std > 0)
