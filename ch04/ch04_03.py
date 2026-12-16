# 4장 한국 시장 데이터의 빈틈 — 코드 3
import numpy as np

def tracking(proxy_ret, index_ret, window=60):
    """일별 차이, 누적 차이, 최근 window 일의 연 환산 추적오차."""
    p, i = np.asarray(proxy_ret), np.asarray(index_ret)
    d = p - i
    cum = np.prod(1 + p) - np.prod(1 + i)
    te = d[-window:].std(ddof=1) * np.sqrt(252)
    return d, cum, te
