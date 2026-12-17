# Capítulo 5 Alinear el tiempo — code 1
from datetime import datetime
from zoneinfo import ZoneInfo

def to_zone(iso_utc: str, zone: str) -> datetime:
    """Convierte una cadena UTC del tipo '2026-11-23T04:56:00Z' a hora local."""
    u = datetime.fromisoformat(iso_utc.replace("Z", "+00:00"))
    if u.tzinfo is None:
        raise ValueError(f"hora sin zona horaria: {iso_utc}")
    return u.astimezone(ZoneInfo(zone))

for z in ("America/Phoenix", "Asia/Seoul", "America/New_York"):
    print(z, to_zone("2026-11-23T04:56:00Z", z))
