# Chapter 5 Getting the Timing Right — code 2
from datetime import datetime, timezone, timedelta

LOCAL = timezone(timedelta(hours=-7))   # Arizona, no daylight saving

def to_local_days(rows):
    """rows: [{"t": "2026-09-30T03:00:00Z",
               "requests": 12, "pageviews": 5}, ...]
    Re-sum only requests and page views by local date.
    Unique visitors are not summed."""
    days = {}
    for r in rows:
        iso = r["t"].replace("Z", "+00:00")
        t = datetime.fromisoformat(iso).astimezone(LOCAL)
        d = days.setdefault(t.date().isoformat(),
                            {"requests": 0, "pageviews": 0})
        d["requests"] += r["requests"]
        d["pageviews"] += r["pageviews"]
    return days
