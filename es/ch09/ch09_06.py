# Capítulo 9 El informe de verificación automática — code 6
def on_events(raws, step, Alarm):
    a, count = Alarm(), 0
    for raw in raws:
        before = RANK[a.shown]
        a = step(a, raw)
        count += RANK[a.shown] > before
    return count

months = len(raws) / 21          # se toman 21 días hábiles como un mes
print(on_events(raws, step, Alarm) / months)
