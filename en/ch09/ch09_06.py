# Chapter 9 The Automated Check Report — code 6
def on_events(raws, step, Alarm):
    a, count = Alarm(), 0
    for raw in raws:
        before = RANK[a.shown]
        a = step(a, raw)
        count += RANK[a.shown] > before
    return count

months = len(raws) / 21          # treat 21 business days as one month
print(on_events(raws, step, Alarm) / months)
