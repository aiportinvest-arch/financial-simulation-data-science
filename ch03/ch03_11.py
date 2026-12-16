# 3장 수집기는 실패한다 — 코드 11
import datetime as dt
from email.utils import parsedate_to_datetime

def retry_after_seconds(value, now=None, cap=60):
    """기다릴 초. 읽을 수 없으면 None, cap보다 길면 -1."""
    if not value:
        return None
    now = now or dt.datetime.now(dt.timezone.utc)
    try:
        sec = float(value)
    except ValueError:
        try:
            sec = (parsedate_to_datetime(value) - now).total_seconds()
        except (TypeError, ValueError):
            return None
    sec = max(sec, 0.0)
    return -1 if sec > cap else sec
