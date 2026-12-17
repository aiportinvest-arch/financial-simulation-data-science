# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 6
import pandas as pd

def as_known(values: pd.DataFrame,
             trade_days: pd.DatetimeIndex) -> pd.Series:
    """values: columnas 'period' (fecha de referencia), 'released' (fecha de publicación), 'value'.
    Para cada día hábil devuelve solo el valor más reciente de la última fecha de referencia publicada hasta ese día."""
    v = values.sort_values(["released", "period"])
    v = v[v["period"] == v["period"].cummax()]   # excluye correcciones tardías de periodos antiguos
    days = pd.DataFrame({"day": trade_days})
    out = pd.merge_asof(days, v, left_on="day", right_on="released",
                        direction="backward")
    return out.set_index("day")["value"]

def members_on(day, membership: pd.DataFrame) -> list:
    """membership: columnas 'code', 'start', 'end' (si end está vacío, sigue incluida).
    Devuelve solo las acciones que realmente estaban en el índice ese día."""
    m = membership
    alive = (m["start"] <= day) & (m["end"].isna() | (m["end"] > day))
    return m.loc[alive, "code"].tolist()

def leak_check(signal: pd.Series, future_ret: pd.Series) -> float:
    """Resta a la correlación de la señal con el rendimiento del 'mismo día' la correlación con el del día siguiente."""
    same = signal.corr(future_ret)
    nxt = signal.corr(future_ret.shift(-1))
    return same - nxt
