# Capítulo 6 Que la recolección funcione no significa datos frescos — code 8
import pandas as pd

def asof_of(df: pd.DataFrame, value_col: str):
    valid = df[value_col].dropna()
    return None if valid.empty else valid.index.max().date()
