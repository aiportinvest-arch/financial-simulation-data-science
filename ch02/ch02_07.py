# 2장 공개 데이터 지도 — 코드 7
import datetime as dt

LIMITS = {"기관 일별": 4, "연구자 일별": 10, "연구자 월간": 60,
          "비공식 가격": 3, "시간별 전력": 7}
LEDGER = {"기관 일별": "2026-12-12", "연구자 일별": "2026-11-30",
          "연구자 월간": "2026-10-31", "비공식 가격": "2026-12-13",
          "시간별 전력": "2026-12-01"}

def freshness(today):
    rows = []
    for name, limit in LIMITS.items():
        last = LEDGER.get(name)
        if last is None:
            rows.append((name, None, "기록 없음"))
            continue
        lag = (today - dt.date.fromisoformat(last)).days
        state = "낡음" if lag > limit else "최신"
        if lag < 0:
            state = "미래 날짜"
        rows.append((name, lag, state))
    return sorted(rows, key=lambda r: r[2] == "최신")

for row in freshness(dt.date(2026, 12, 14)):
    print(row)
