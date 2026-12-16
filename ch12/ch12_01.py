# 12장 백테스트 엔진 직접 짜기 — 코드 1
def drifted(w_prev, ret_risk, ret_safe=0.0):
    """어제 정한 비중이 오늘 가격 변화 뒤에 된 값."""
    risk = w_prev * (1 + ret_risk)
    safe = (1 - w_prev) * (1 + ret_safe)
    return risk / (risk + safe)
