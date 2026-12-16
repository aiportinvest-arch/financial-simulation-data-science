# 6장 수집 성공과 자료 최신은 다르다 — 코드 6
from datetime import date, timedelta

ALLOW = {  # 자료 종류 -> (단위, 허용 지연)
    "kr_daily": ("bd", 2), "us_daily": ("bd", 1),
    "crypto": ("d", 1), "eia_hourly": ("d", 10),
    "weekly": ("d", 14), "monthly": ("d", 75),
    "quarterly": ("d", 180), "yearly": ("d", 800),
}

def weekdays_after(a: date, b: date) -> int:
    """a 다음 날부터 b까지의 평일 수."""
    n, d = 0, a + timedelta(days=1)
    while d <= b:
        n += d.weekday() < 5
        d += timedelta(days=1)
    return n

def freshness(kind: str, asof: date | None, today: date,
              ran_ok: bool) -> str:
    """asof: 자료 안의 마지막 날짜
    (월·분기·연 자료는 기간 말일)."""
    if not ran_ok:
        return "수집 실패"
    if asof is None:
        return "기준일 미제공"
    unit, limit = ALLOW[kind]
    if unit == "bd":
        lag = weekdays_after(asof, today)
    else:
        lag = (today - asof).days
    if lag <= limit:
        return "정상"
    return f"이상: 지연 {lag} (허용 {limit})"

# freshness("eia_hourly", date(2026, 12, 3),
#           date(2026, 12, 14), True)
# -> '이상: 지연 11 (허용 10)'
