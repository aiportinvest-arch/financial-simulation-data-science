# Chapter 2 A Map of Public Data — code 4
log = [("A", "12-10", "12-09"), ("A", "12-11", "12-10"),
       ("B", "12-10", "11-30"), ("B", "12-11", "11-30"),
       ("B", "12-14", "11-30")]        # (source, downloaded on, last)

def stuck(log):
    seen = {}
    for src, got, last in log:
        prev_last, n = seen.get(src, (None, 0))
        seen[src] = (last, n + 1 if last == prev_last else 1)
    return {s: n for s, (_, n) in seen.items() if n >= 3}

print(stuck(log))   # {'B': 3}
