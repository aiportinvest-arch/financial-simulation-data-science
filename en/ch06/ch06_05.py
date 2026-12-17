# Chapter 6 A Successful Run Is Not Fresh Data — code 5
def combine(inputs):
    """inputs: {name: (DataFrame, reference date)}.
    Returns the result together with the oldest reference date and that input's name."""
    oldest = min(inputs, key=lambda k: inputs[k][1])
    frames = [df for df, _ in inputs.values()]
    out = pd.concat(frames, axis=1)
    out.attrs["asof"] = inputs[oldest][1].isoformat()
    out.attrs["asof_from"] = oldest
    return out
