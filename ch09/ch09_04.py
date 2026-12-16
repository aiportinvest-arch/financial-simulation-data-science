# 9장 자동 점검 리포트 — 코드 4
import numpy as np

def band(history, x, method="inverted_cdf"):
    q01, q05, q95, q99 = np.quantile(
        history, [0.01, 0.05, 0.95, 0.99], method=method)
    if x < q01 or x > q99:
        return "경고"
    if x < q05 or x > q95:
        return "주의"
    return "정상"

def jump(prices, window=63, limit=4.0):
    r = np.diff(np.log(prices))
    if len(r) < window + 1:
        return None                      # 확인 못 함
    sigma = r[-window-1:-1].std(ddof=1)  # 오늘 값 제외
    if sigma == 0:
        return None
    return abs(r[-1] / sigma) > limit
