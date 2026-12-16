# 15장 함정 3 비용·회전·국면 — 코드 9
def sign_count(tab_a, tab_b, col="전략 손실"):
    """국면별 차이(a - b)와 a가 나았던 국면 수.
    손실은 음수이므로 값이 클수록 덜 잃은 것이다."""
    d = tab_a[col] - tab_b[col]
    return d.round(1), int((d > 0).sum()), len(d)
