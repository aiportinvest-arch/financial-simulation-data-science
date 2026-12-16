# 9장 자동 점검 리포트 — 코드 2
from datetime import datetime, timedelta, timezone

def routine_status(last_run, period_h, now, slack=1.5,
                   result_rows=None):
    """판정과 함께 관측값을 돌려준다. 시각은 모두 UTC."""
    if last_run is None:
        return ("이상", "실행 기록 없음")
    age = (now - last_run) / timedelta(hours=1)
    if age < 0:
        return ("이상", f"마지막 실행이 미래({age:.1f}h)")
    if age > slack * period_h:
        return ("이상", f"경과 {age:.1f}h > {slack * period_h:.1f}h")
    if result_rows == 0:
        return ("주의", f"경과 {age:.1f}h, 결과 0행")
    return ("정상", f"경과 {age:.1f}h / 주기 {period_h}h")

now = datetime(2030, 1, 2, 12, tzinfo=timezone.utc)   # 가상 시각
print(routine_status(now - timedelta(hours=20), 13, now))
# ('이상', '경과 20.0h > 19.5h')
