# Capítulo 6 Que la recolección funcione no significa datos frescos — code 5
def combine(inputs):
    """inputs: {nombre: (DataFrame, fecha de referencia)}.
    Devuelve el resultado junto con la fecha de referencia más vieja y el nombre de esa entrada."""
    oldest = min(inputs, key=lambda k: inputs[k][1])
    frames = [df for df, _ in inputs.values()]
    out = pd.concat(frames, axis=1)
    out.attrs["asof"] = inputs[oldest][1].isoformat()
    out.attrs["asof_from"] = oldest
    return out
