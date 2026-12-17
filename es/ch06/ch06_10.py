# Capítulo 6 Que la recolección funcione no significa datos frescos — code 10
from datetime import date

REGISTRY = [  # (nombre, tipo, fecha de referencia, recolección exitosa)
    ("ETF coreano",   "kr_daily",   date(2026, 12, 11), True),
    ("Índice EE. UU.",  "us_daily",   date(2026, 12, 11), True),
    ("Criptoactivos",   "crypto",     date(2026, 12, 13), True),
    ("Tasas EE. UU.",  "rates",      date(2026, 12, 10), True),
    ("Indicador semanal",  "weekly",     date(2026, 12, 4),  True),
    ("Indicador mensual",  "monthly",    date(2026, 10, 31), True),
    ("Índice de vivienda",   "quarterly",  date(2026, 9, 30),  True),
    ("Estadística regional",  "yearly",     date(2024, 12, 31), True),
    ("EIA demanda horaria", "eia_hourly", date(2026, 12, 3), True),
]
ALLOW["rates"] = ("bd", 5)

def report(registry, today):
    rows = []
    for name, kind, asof, ok in registry:
        r = judge(kind, asof, today, ok)
        rows.append((r.state != "stale", name, asof, r))
    rows.sort(key=lambda x: x[0])      # las anomalías van arriba
    for _, name, asof, r in rows:
        print(f"{r.state:6} {name} {asof} {r.lag}/{r.limit}")

report(REGISTRY, date(2026, 12, 14))
