# 1장 1인 운영 시스템 한 바퀴 — 코드 1
import datetime as dt
from zoneinfo import ZoneInfo

AZ = ZoneInfo("America/Phoenix")
daily = {}
for h in range(24):
    t = dt.datetime(2026, 12, 1, h, tzinfo=dt.timezone.utc)
    visits = 10 if h < 7 else 5
    local_day = t.astimezone(AZ).date()
    daily[local_day] = daily.get(local_day, 0) + visits
print(daily)  # 11월 30일 70, 12월 1일 85
