# 6장 수집 성공과 자료 최신은 다르다 — 코드 15
def runway_days(dates, today):
    """예정 목록이 앞으로 며칠을 덮는지. 비었으면 0."""
    ahead = [(d - today).days for d in dates if d >= today]
    return max(ahead, default=0)
