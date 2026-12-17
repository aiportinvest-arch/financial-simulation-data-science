# Capítulo 12 Escribir tu propio motor de backtesting — code 5
import numpy as np
import pandas as pd

COST = 0.0010   # 10 pb por unidad de rotación
BAND = 0.10     # si la diferencia entre objetivo y actual está dentro de esto, no se opera

def run(target: pd.Series, ret: pd.Series,
        start: float = 0.0) -> pd.DataFrame:
    """target: ponderación objetivo del activo de riesgo fijada al final del día (0 a 1),
    ret: rendimiento diario del activo de riesgo, start: ponderación antes del primer día.
    Versión simple con rendimiento del activo seguro igual a 0."""
    target, ret = target.align(ret, join="inner")   # alineación
    w = np.zeros(len(target))
    prev = start
    for t in range(len(target)):                     # banda
        gap = target.iloc[t] - prev
        w[t] = target.iloc[t] if abs(gap) > BAND else prev
        prev = w[t]
    w = pd.Series(w, index=target.index)
    held = w.shift(1).fillna(start)                  # ponderación de ayer
    turn = (w - held).abs()                          # rotación
    gross = held * ret            # la ponderación de ayer gana el rendimiento de hoy
    net = gross - COST * turn                        # costo
    return pd.DataFrame({"w": w, "turn": turn, "net": net})

def summary(net: pd.Series, gamma: float = 3.0) -> dict:
    eq = (1 + net).cumprod()
    years = len(net) / 252
    cagr = eq.iloc[-1] ** (1 / years) - 1
    mdd = (eq / eq.cummax() - 1).min()
    # equivalente de certeza: con utilidad de potencia, anualizado
    ce = (np.mean((1 + net) ** (1 - gamma))) ** (1 / (1 - gamma)) - 1
    return {"cagr": cagr, "mdd": mdd, "ce": (1 + ce) ** 252 - 1}
