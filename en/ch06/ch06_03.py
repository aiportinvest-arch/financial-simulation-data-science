# Chapter 6 A Successful Run Is Not Fresh Data — code 3
def outage_report(lag, outages, H):
    """lag: array of lag by date. outages: [(start, length), ...].
    (false-alarm days, outages detected, average days to detection)"""
    bad = set()
    for s, n in outages:
        bad.update(range(s, s + n + 1))    # exclude through the recovery day
    false = sum(1 for t, v in enumerate(lag) if v > H and t not in bad)
    waits = []
    for s, n in outages:
        hit = next((t for t in range(s, s + n) if lag[t] > H), None)
        if hit is not None:
            waits.append(hit - s + 1)
    mean = sum(waits) / len(waits) if waits else None
    return false, len(waits), mean
