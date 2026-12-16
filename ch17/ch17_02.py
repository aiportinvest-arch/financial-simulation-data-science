# 17장 지표의 이름이 결과를 바꾼다 — 코드 2
import numpy as np
import pandas as pd

def depletion_metrics(balance, start_age, alive):
    """balance: (경로, 연차) 실질 잔고.
    alive: 나이 -> 그 나이까지 살아 있을 확률."""
    ages = start_age + np.arange(balance.shape[1])
    hit = (balance <= 0)
    dep_age = np.where(hit.any(1), ages[hit.argmax(1)], np.inf)  # D_i
    out = {f"{a}세까지 고갈": (dep_age <= a).mean()
           for a in (85, 90, 95)}                               # P_a
    out["생존가중 고갈"] = np.mean(
        [alive.get(a, 0.0) if np.isfinite(a) else 0.0           # S(D_i)
         for a in dep_age])
    return out

def shortfall_rate(withdrawal, floor=0.75):
    """한 해라도 실질 인출액이 첫해의 floor 배 아래인 경로 비율."""
    return (withdrawal < floor * withdrawal[:, [0]]).any(1).mean()

def verdict_counts(verdicts, base_prob, lo=0.05, hi=0.95):
    """verdicts: 칸별 판정. base_prob: 칸 x 표본의 기준 실패 확률."""
    ok = base_prob.apply(lambda r: r.between(lo, hi).all(), axis=1)
    return {"전체 칸": verdicts.value_counts(normalize=True),
            "구분 가능한 칸": verdicts[ok].value_counts(normalize=True)}
