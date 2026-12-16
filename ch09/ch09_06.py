# 9장 자동 점검 리포트 — 코드 6
def on_events(raws, step, Alarm):
    a, count = Alarm(), 0
    for raw in raws:
        before = RANK[a.shown]
        a = step(a, raw)
        count += RANK[a.shown] > before
    return count

months = len(raws) / 21          # 영업일 21일을 한 달로 본다
print(on_events(raws, step, Alarm) / months)
