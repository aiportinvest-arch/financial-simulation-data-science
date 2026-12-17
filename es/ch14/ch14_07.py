# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 7
import numpy as np
import pandas as pd

def test_leak_alarm(ret, seed=0):
    rng = np.random.default_rng(seed)
    noise = pd.Series(rng.normal(0, ret.std(), len(ret)), ret.index)
    assert leak_check(ret + noise, ret) > 0.3   # contaminada: debe sonar
    assert abs(leak_check(noise, ret)) < 0.1    # sin relación: debe quedar en silencio

def survivor_report(prices: pd.DataFrame):
    """Proporción de salidas y estado del último rendimiento en una tabla de precios fecha x acción."""
    last = prices.apply(lambda s: s.last_valid_index())
    gone = last[last < prices.index[-1]]
    final = pd.Series({c: prices[c].dropna().pct_change().iloc[-1]
                       for c in gone.index}, dtype=float)
    return {"gone_share": len(gone) / prices.shape[1],
            "gone_zero_last": int((final == 0).sum()),
            "gone_missing_last": int(final.isna().sum())}
