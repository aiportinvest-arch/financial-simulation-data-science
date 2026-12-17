# Chapter 3 Collectors Fail — code 2
b = Breaker(); calls = 0
for run in range(6):              # 1-hour interval, source keeps failing
    for spec in range(10):
        t = run * 3600 + spec
        if b.allow(t):
            calls += 4            # first request + 3 retries
            b.record(False, t)
print(calls)
