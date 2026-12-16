# 15장 함정 3 비용·회전·국면 — 코드 5
def exposure_split(w, ret, stats):
    """전략과, 평균 비중이 같은 상수 전략을 나란히 잰다."""
    held = np.r_[w[0], w[:-1]]
    strat = held * ret
    const = np.full(len(ret), held.mean()) * ret
    return {"평균 비중": held.mean(),
            "전략": stats(strat), "상수": stats(const)}
