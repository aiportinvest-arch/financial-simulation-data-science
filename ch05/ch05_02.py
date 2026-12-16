# 5장 시간을 맞추는 일 — 코드 2
from datetime import datetime, timezone, timedelta

LOCAL = timezone(timedelta(hours=-7))   # 서머타임 없는 애리조나

def to_local_days(rows):
    """rows: [{"t": "2026-09-30T03:00:00Z",
               "requests": 12, "pageviews": 5}, ...]
    요청·페이지뷰만 지역 날짜로 다시 더한다.
    고유 방문자는 더하지 않는다."""
    days = {}
    for r in rows:
        iso = r["t"].replace("Z", "+00:00")
        t = datetime.fromisoformat(iso).astimezone(LOCAL)
        d = days.setdefault(t.date().isoformat(),
                            {"requests": 0, "pageviews": 0})
        d["requests"] += r["requests"]
        d["pageviews"] += r["pageviews"]
    return days
