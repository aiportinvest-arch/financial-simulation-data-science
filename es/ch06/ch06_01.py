# Capítulo 6 Que la recolección funcione no significa datos frescos — code 1
import pandas as pd

def period_end(label: str) -> pd.Timestamp:
    """Convierte '2026-10', '2026Q3' o '2024' al último día del periodo."""
    if "Q" in label:
        return pd.Period(label, freq="Q").end_time.normalize()
    freq = "M" if "-" in label else "Y"
    return pd.Period(label, freq=freq).end_time.normalize()
