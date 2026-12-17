# Chapter 5 Getting the Timing Right — code 3
def unique_by_local_day(hourly):
    """hourly: [(utc_iso, {id, ...}), ...] -> {local date: unique count}"""
    seen = {}
    for iso, ids in hourly:
        t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        day = t.astimezone(LOCAL).date().isoformat()
        seen.setdefault(day, set()).update(ids)   # union
    return {day: len(s) for day, s in seen.items()}
