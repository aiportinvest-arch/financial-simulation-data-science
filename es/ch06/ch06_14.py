# Capítulo 6 Que la recolección funcione no significa datos frescos — code 14
import pandas as pd

def asof_went_back(history: pd.DataFrame) -> pd.DataFrame:
    """Filas en que, por elemento, la fecha de referencia quedó más atrás que en la verificación anterior."""
    h = history.sort_values(["name", "checked_on"]).copy()
    h["prev"] = h.groupby("name")["asof"].shift()
    return h[h["asof"] < h["prev"]]
