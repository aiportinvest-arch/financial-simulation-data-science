# 5장 시간을 맞추는 일 — 코드 3
def unique_by_local_day(hourly):
    """hourly: [(utc_iso, {id, ...}), ...] -> {지역 날짜: 고유 수}"""
    seen = {}
    for iso, ids in hourly:
        t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        day = t.astimezone(LOCAL).date().isoformat()
        seen.setdefault(day, set()).update(ids)   # 합집합
    return {day: len(s) for day, s in seen.items()}
