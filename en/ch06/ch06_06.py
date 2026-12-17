# Chapter 6 A Successful Run Is Not Fresh Data — code 6
from datetime import date, timedelta

ALLOW = {  # data kind -> (unit, allowed lag)
    "kr_daily": ("bd", 2), "us_daily": ("bd", 1),
    "crypto": ("d", 1), "eia_hourly": ("d", 10),
    "weekly": ("d", 14), "monthly": ("d", 75),
    "quarterly": ("d", 180), "yearly": ("d", 800),
}

def weekdays_after(a: date, b: date) -> int:
    """Number of weekdays from the day after a through b."""
    n, d = 0, a + timedelta(days=1)
    while d <= b:
        n += d.weekday() < 5
        d += timedelta(days=1)
    return n

def freshness(kind: str, asof: date | None, today: date,
              ran_ok: bool) -> str:
    """asof: the last date inside the data
    (period end for monthly, quarterly, and annual data)."""
    if not ran_ok:
        return "collection failed"
    if asof is None:
        return "reference date not provided"
    unit, limit = ALLOW[kind]
    if unit == "bd":
        lag = weekdays_after(asof, today)
    else:
        lag = (today - asof).days
    if lag <= limit:
        return "normal"
    return f"stale: lag {lag} (limit {limit})"

# freshness("eia_hourly", date(2026, 12, 3),
#           date(2026, 12, 14), True)
# -> 'stale: lag 11 (limit 10)'
