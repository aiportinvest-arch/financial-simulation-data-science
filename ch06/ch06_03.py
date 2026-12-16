# 6장 수집 성공과 자료 최신은 다르다 — 코드 3
def outage_report(lag, outages, H):
    """lag: 날짜별 지연 배열. outages: [(시작, 길이), ...].
    (가짜 경보 일수, 탐지 사건 수, 평균 탐지 일수)"""
    bad = set()
    for s, n in outages:
        bad.update(range(s, s + n + 1))    # 회복 당일까지 제외
    false = sum(1 for t, v in enumerate(lag) if v > H and t not in bad)
    waits = []
    for s, n in outages:
        hit = next((t for t in range(s, s + n) if lag[t] > H), None)
        if hit is not None:
            waits.append(hit - s + 1)
    mean = sum(waits) / len(waits) if waits else None
    return false, len(waits), mean
