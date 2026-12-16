# 6장 수집 성공과 자료 최신은 다르다 — 코드 5
def combine(inputs):
    """inputs: {이름: (DataFrame, 기준일)}.
    결과와 함께 가장 늙은 기준일, 그 입력의 이름을 돌려준다."""
    oldest = min(inputs, key=lambda k: inputs[k][1])
    frames = [df for df, _ in inputs.values()]
    out = pd.concat(frames, axis=1)
    out.attrs["asof"] = inputs[oldest][1].isoformat()
    out.attrs["asof_from"] = oldest
    return out
