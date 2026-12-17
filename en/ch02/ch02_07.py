# Chapter 2 A Map of Public Data — code 7
import datetime as dt

LIMITS = {"agency daily": 4, "researcher daily": 10, "researcher monthly": 60,
          "unofficial prices": 3, "hourly power": 7}
LEDGER = {"agency daily": "2026-12-12", "researcher daily": "2026-11-30",
          "researcher monthly": "2026-10-31", "unofficial prices": "2026-12-13",
          "hourly power": "2026-12-01"}

def freshness(today):
    rows = []
    for name, limit in LIMITS.items():
        last = LEDGER.get(name)
        if last is None:
            rows.append((name, None, "no record"))
            continue
        lag = (today - dt.date.fromisoformat(last)).days
        state = "stale" if lag > limit else "fresh"
        if lag < 0:
            state = "future date"
        rows.append((name, lag, state))
    return sorted(rows, key=lambda r: r[2] == "fresh")

for row in freshness(dt.date(2026, 12, 14)):
    print(row)
