# Capítulo 1 Una vuelta por un sistema unipersonal — code 1
import datetime as dt
from zoneinfo import ZoneInfo

AZ = ZoneInfo("America/Phoenix")
daily = {}
for h in range(24):
    t = dt.datetime(2026, 12, 1, h, tzinfo=dt.timezone.utc)
    visits = 10 if h < 7 else 5
    local_day = t.astimezone(AZ).date()
    daily[local_day] = daily.get(local_day, 0) + visits
print(daily)  # 30 de noviembre: 70, 1 de diciembre: 85
