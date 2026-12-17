# 6장 수집 성공과 자료 최신은 다르다 — 코드 10
from datetime import date

REGISTRY = [  # (이름, 종류, 기준일, 수집 성공)
    ("국내 ETF",   "kr_daily",   date(2026, 12, 11), True),
    ("미국 지수",  "us_daily",   date(2026, 12, 11), True),
    ("가상자산",   "crypto",     date(2026, 12, 13), True),
    ("미국 금리",  "rates",      date(2026, 12, 10), True),
    ("주간 지표",  "weekly",     date(2026, 12, 4),  True),
    ("월간 지표",  "monthly",    date(2026, 10, 31), True),
    ("주택지수",   "quarterly",  date(2026, 9, 30),  True),
    ("지역 통계",  "yearly",     date(2024, 12, 31), True),
    ("EIA 시간 수요", "eia_hourly", date(2026, 12, 3), True),
]
ALLOW["rates"] = ("bd", 5)

def report(registry, today):
    rows = []
    for name, kind, asof, ok in registry:
        r = judge(kind, asof, today, ok)
        rows.append((r.state != "stale", name, asof, r))
    rows.sort(key=lambda x: x[0])      # 이상이 맨 위
    for _, name, asof, r in rows:
        print(f"{r.state:6} {name} {asof} {r.lag}/{r.limit}")

report(REGISTRY, date(2026, 12, 14))
