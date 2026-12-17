# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 3
import numpy as np

def forward_folds(n, n_folds=6, gap=21):
    """El entrenamiento termina gap días antes del inicio de la validación."""
    folds = np.array_split(np.arange(n), n_folds)
    for test in folds[1:]:
        train = np.arange(0, test[0] - gap)
        yield train, test
