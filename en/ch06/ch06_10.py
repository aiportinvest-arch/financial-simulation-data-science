# Chapter 6 A Successful Run Is Not Fresh Data — code 10
from datetime import date

REGISTRY = [  # (name, kind, reference date, collection succeeded)
    ("Korean ETF",   "kr_daily",   date(2026, 12, 11), True),
    ("U.S. index",  "us_daily",   date(2026, 12, 11), True),
    ("Crypto",   "crypto",     date(2026, 12, 13), True),
    ("U.S. rates",  "rates",      date(2026, 12, 10), True),
    ("Weekly indicator",  "weekly",     date(2026, 12, 4),  True),
    ("Monthly indicator",  "monthly",    date(2026, 10, 31), True),
    ("House price index",   "quarterly",  date(2026, 9, 30),  True),
    ("Regional statistics",  "yearly",     date(2024, 12, 31), True),
    ("EIA hourly demand", "eia_hourly", date(2026, 12, 3), True),
]
ALLOW["rates"] = ("bd", 5)

def report(registry, today):
    rows = []
    for name, kind, asof, ok in registry:
        r = judge(kind, asof, today, ok)
        rows.append((r.state != "stale", name, asof, r))
    rows.sort(key=lambda x: x[0])      # problems on top
    for _, name, asof, r in rows:
        print(f"{r.state:6} {name} {asof} {r.lag}/{r.limit}")

report(REGISTRY, date(2026, 12, 14))
