# Capítulo 6 Que la recolección funcione no significa datos frescos — code 16
import pandas as pd

def repeated_tail(s: pd.Series) -> int:
    """Cuántas veces seguidas, desde el final, se repite el último valor."""
    v = s.dropna()
    if v.empty:
        return 0
    same = v.eq(v.iloc[-1])[::-1]
    return int(same.cumprod().sum())
