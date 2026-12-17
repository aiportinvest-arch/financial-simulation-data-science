# Chapter 9 The Automated Check Report — code 2
from datetime import datetime, timedelta, timezone

def routine_status(last_run, period_h, now, slack=1.5,
                   result_rows=None):
    """Return the verdict along with the observed value. All times are UTC."""
    if last_run is None:
        return ("issue", "no run record")
    age = (now - last_run) / timedelta(hours=1)
    if age < 0:
        return ("issue", f"last run in the future ({age:.1f}h)")
    if age > slack * period_h:
        return ("issue", f"elapsed {age:.1f}h > {slack * period_h:.1f}h")
    if result_rows == 0:
        return ("caution", f"elapsed {age:.1f}h, 0 result rows")
    return ("normal", f"elapsed {age:.1f}h / period {period_h}h")

now = datetime(2030, 1, 2, 12, tzinfo=timezone.utc)   # hypothetical time
print(routine_status(now - timedelta(hours=20), 13, now))
# ('issue', 'elapsed 20.0h > 19.5h')
