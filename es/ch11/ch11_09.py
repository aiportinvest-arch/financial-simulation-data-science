# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 9
import numpy as np
import pandas as pd

idx = pd.bdate_range("2030-01-01", periods=600)   # hipotético
h = 21
for train, test in purged_splits(idx, 6, h):
    assert train.max() + h < test.min()   # la ventana de la etiqueta no alcanza
    assert len(np.intersect1d(train, test)) == 0
    print(f"fin del entrenamiento {train.max()}, inicio de la validación {test.min()}, "
          f"filas descartadas {test.min() - train.max() - 1}")
