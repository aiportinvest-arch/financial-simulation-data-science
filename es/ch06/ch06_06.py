# Capítulo 6 Que la recolección funcione no significa datos frescos — code 6
from datetime import date, timedelta

ALLOW = {  # tipo de dato -> (unidad, retraso permitido)
    "kr_daily": ("bd", 2), "us_daily": ("bd", 1),
    "crypto": ("d", 1), "eia_hourly": ("d", 10),
    "weekly": ("d", 14), "monthly": ("d", 75),
    "quarterly": ("d", 180), "yearly": ("d", 800),
}

def weekdays_after(a: date, b: date) -> int:
    """Número de días entre semana desde el día siguiente a a hasta b."""
    n, d = 0, a + timedelta(days=1)
    while d <= b:
        n += d.weekday() < 5
        d += timedelta(days=1)
    return n

def freshness(kind: str, asof: date | None, today: date,
              ran_ok: bool) -> str:
    """asof: última fecha dentro de los datos
    (en datos mensuales, trimestrales y anuales, el último día del periodo)."""
    if not ran_ok:
        return "recolección fallida"
    if asof is None:
        return "sin fecha de referencia"
    unit, limit = ALLOW[kind]
    if unit == "bd":
        lag = weekdays_after(asof, today)
    else:
        lag = (today - asof).days
    if lag <= limit:
        return "normal"
    return f"anomalía: retraso {lag} (permitido {limit})"

# freshness("eia_hourly", date(2026, 12, 3),
#           date(2026, 12, 14), True)
# -> 'anomalía: retraso 11 (permitido 10)'
