# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 6
import numpy as np
import pandas as pd

def purged_splits(index: pd.DatetimeIndex, n_folds: int,
                  horizon: int):
    """Divide los pliegues en orden temporal y quita del
    entrenamiento los horizon días previos al inicio de la validación."""
    pos = np.arange(len(index))
    folds = np.array_split(pos, n_folds)
    for k in range(1, n_folds):        # el primer pliegue solo entrena
        test = folds[k]
        lo = test[0]
        train = pos[pos < lo - horizon]  # solo el pasado, con purga al final
        yield train, test

def thinned_auc(score, label, step: int, auc_fn):
    """Calcula, para cada día de inicio, el AUC de la muestra tomada cada step días."""
    s, y = np.asarray(score), np.asarray(label)
    out = []
    for start in range(step):
        ss, yy = s[start::step], y[start::step]
        ok = ~np.isnan(yy)
        if yy[ok].min() != yy[ok].max():   # deben estar las dos clases
            out.append(auc_fn(yy[ok], ss[ok]))
    return min(out), max(out)
