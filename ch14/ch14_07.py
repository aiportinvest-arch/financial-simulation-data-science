# 14장 함정 2 생존자·선행 편향 — 코드 7
import numpy as np
import pandas as pd

def test_leak_alarm(ret, seed=0):
    rng = np.random.default_rng(seed)
    noise = pd.Series(rng.normal(0, ret.std(), len(ret)), ret.index)
    assert leak_check(ret + noise, ret) > 0.3   # 오염: 울려야 함
    assert abs(leak_check(noise, ret)) < 0.1    # 무관: 조용해야 함

def survivor_report(prices: pd.DataFrame):
    """날짜 x 종목 가격표의 퇴출 비율과 마지막 수익률 상태."""
    last = prices.apply(lambda s: s.last_valid_index())
    gone = last[last < prices.index[-1]]
    final = pd.Series({c: prices[c].dropna().pct_change().iloc[-1]
                       for c in gone.index}, dtype=float)
    return {"gone_share": len(gone) / prices.shape[1],
            "gone_zero_last": int((final == 0).sum()),
            "gone_missing_last": int(final.isna().sum())}
