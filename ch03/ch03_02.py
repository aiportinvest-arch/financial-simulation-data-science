# 3장 수집기는 실패한다 — 코드 2
b = Breaker(); calls = 0
for run in range(6):              # 1시간 간격, 원천은 계속 실패
    for spec in range(10):
        t = run * 3600 + spec
        if b.allow(t):
            calls += 4            # 첫 요청 + 재시도 3번
            b.record(False, t)
print(calls)
