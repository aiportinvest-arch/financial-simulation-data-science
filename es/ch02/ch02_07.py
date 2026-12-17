# Capítulo 2 Un mapa de los datos públicos — code 7
import datetime as dt

LIMITS = {"institucional diaria": 4, "investigador diaria": 10, "investigador mensual": 60,
          "precio no oficial": 3, "electricidad horaria": 7}
LEDGER = {"institucional diaria": "2026-12-12", "investigador diaria": "2026-11-30",
          "investigador mensual": "2026-10-31", "precio no oficial": "2026-12-13",
          "electricidad horaria": "2026-12-01"}

def freshness(today):
    rows = []
    for name, limit in LIMITS.items():
        last = LEDGER.get(name)
        if last is None:
            rows.append((name, None, "sin registro"))
            continue
        lag = (today - dt.date.fromisoformat(last)).days
        state = "obsoleta" if lag > limit else "al día"
        if lag < 0:
            state = "fecha futura"
        rows.append((name, lag, state))
    return sorted(rows, key=lambda r: r[2] == "al día")

for row in freshness(dt.date(2026, 12, 14)):
    print(row)
