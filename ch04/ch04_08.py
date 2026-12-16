# 4장 한국 시장 데이터의 빈틈 — 코드 8
import pandas as pd

def flow_score(net, turnover, window=250):
    """순매수 비율을 직전 window일 기준으로 표준화한다."""
    ratio = net / turnover.where(turnover > 0)
    past = ratio.shift(1)                 # 오늘은 기준에서 뺀다
    mean = past.rolling(window).mean()
    std = past.rolling(window).std()
    return (ratio - mean) / std.where(std > 0)
