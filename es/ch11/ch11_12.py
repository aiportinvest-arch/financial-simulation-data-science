# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 12
import pandas as pd

def split_by_known_date(df, test_start):
    """df['known']: fecha en que se confirmó la etiqueta de esa fila."""
    train = df[df["known"] < test_start]
    test = df[df.index >= test_start]
    return train, test
