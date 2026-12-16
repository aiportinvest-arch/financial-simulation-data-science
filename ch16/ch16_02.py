# 16장 입증 못 함을 결론으로 쓰기 — 코드 2
def interval_verdict(low, high, delta):
    """차이(후보 - 현행)의 구간 [low, high]와 무시 폭 delta."""
    if low > delta:
        return "채택 검토"
    if high < 0 and low < -delta:
        return "더 나쁨"
    if -delta < low and high < delta:
        return "효과 없음"
    return "입증 못 함"
