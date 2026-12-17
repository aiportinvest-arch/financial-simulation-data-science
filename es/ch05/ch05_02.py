# Capítulo 5 Alinear el tiempo — code 2
from datetime import datetime, timezone, timedelta

LOCAL = timezone(timedelta(hours=-7))   # Arizona, sin horario de verano

def to_local_days(rows):
    """rows: [{"t": "2026-09-30T03:00:00Z",
               "requests": 12, "pageviews": 5}, ...]
    Vuelve a sumar por fecha local solo las solicitudes y las páginas vistas.
    Los visitantes únicos no se suman."""
    days = {}
    for r in rows:
        iso = r["t"].replace("Z", "+00:00")
        t = datetime.fromisoformat(iso).astimezone(LOCAL)
        d = days.setdefault(t.date().isoformat(),
                            {"requests": 0, "pageviews": 0})
        d["requests"] += r["requests"]
        d["pageviews"] += r["pageviews"]
    return days
