# Chapter 5 Getting the Timing Right — code 1
from datetime import datetime
from zoneinfo import ZoneInfo

def to_zone(iso_utc: str, zone: str) -> datetime:
    """Convert a UTC string like '2026-11-23T04:56:00Z' to local time."""
    u = datetime.fromisoformat(iso_utc.replace("Z", "+00:00"))
    if u.tzinfo is None:
        raise ValueError(f"time without a time zone: {iso_utc}")
    return u.astimezone(ZoneInfo(zone))

for z in ("America/Phoenix", "Asia/Seoul", "America/New_York"):
    print(z, to_zone("2026-11-23T04:56:00Z", z))
