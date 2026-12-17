# Capítulo 6 Que la recolección funcione no significa datos frescos — code 3
def outage_report(lag, outages, H):
    """lag: arreglo de retrasos por fecha. outages: [(inicio, duración), ...].
    (días de falsa alarma, interrupciones detectadas, promedio de días hasta la detección)"""
    bad = set()
    for s, n in outages:
        bad.update(range(s, s + n + 1))    # se excluye hasta el día de la recuperación
    false = sum(1 for t, v in enumerate(lag) if v > H and t not in bad)
    waits = []
    for s, n in outages:
        hit = next((t for t in range(s, s + n) if lag[t] > H), None)
        if hit is not None:
            waits.append(hit - s + 1)
    mean = sum(waits) / len(waits) if waits else None
    return false, len(waits), mean
