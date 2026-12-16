# 6장 수집 성공과 자료 최신은 다르다 — 코드 2
from datetime import datetime
from zoneinfo import ZoneInfo

CHECK_TZ = ZoneInfo("America/Phoenix")   # 판정 기준 시간대

def today_for_check():
    return datetime.now(CHECK_TZ).date()
