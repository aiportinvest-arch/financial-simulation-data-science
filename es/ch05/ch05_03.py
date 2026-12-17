# Capítulo 5 Alinear el tiempo — code 3
def unique_by_local_day(hourly):
    """hourly: [(utc_iso, {id, ...}), ...] -> {fecha local: número de únicos}"""
    seen = {}
    for iso, ids in hourly:
        t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        day = t.astimezone(LOCAL).date().isoformat()
        seen.setdefault(day, set()).update(ids)   # unión
    return {day: len(s) for day, s in seen.items()}
