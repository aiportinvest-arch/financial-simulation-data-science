# 15장 함정 3 비용·회전·국면 — 코드 7
def tranche_weights(signal, base, low, n=4, period=21):
    """자금을 n몫으로 나눠 period를 고르게 나눈 날에 판단한다."""
    target = np.where(np.asarray(signal) == 1, low, base)
    books = np.full(n, base, dtype=float)
    out = np.empty(len(target))
    offs = [round(i * period / n) for i in range(n)]
    for t in range(len(target)):
        for i, off in enumerate(offs):
            if t % period == off:
                books[i] = target[t]
        out[t] = books.mean()
    return out
