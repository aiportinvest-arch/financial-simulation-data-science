# 5장 시간을 맞추는 일 — 코드 1
from datetime import datetime
from zoneinfo import ZoneInfo

def to_zone(iso_utc: str, zone: str) -> datetime:
    """'2026-11-23T04:56:00Z' 형태의 UTC 문자열을 지역 시각으로 바꾼다."""
    u = datetime.fromisoformat(iso_utc.replace("Z", "+00:00"))
    if u.tzinfo is None:
        raise ValueError(f"시간대 없는 시각: {iso_utc}")
    return u.astimezone(ZoneInfo(zone))

for z in ("America/Phoenix", "Asia/Seoul", "America/New_York"):
    print(z, to_zone("2026-11-23T04:56:00Z", z))
