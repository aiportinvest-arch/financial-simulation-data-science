# 4장 한국 시장 데이터의 빈틈 — 코드 9
import pandas as pd

def zero_sum_check(flows, tol=0.001):
    """flows: 날짜 x 투자자 구분의 순매수 금액. 합이 0이 아닌 날."""
    gross = flows.abs().sum(axis=1) / 2           # 대략의 거래 규모
    ratio = flows.sum(axis=1).abs() / gross.where(gross > 0)
    return ratio[ratio > tol]

def members_on(snap, day):
    """day 이전에 받은 구성 사진 가운데 가장 늦은 것."""
    seen = snap[snap["got"] <= pd.Timestamp(day)]
    if seen.empty:
        raise LookupError(f"{day} 이전의 구성 사진이 없음")
    return seen[seen["got"] == seen["got"].max()]
