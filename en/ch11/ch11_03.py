# Chapter 11 Overlapping Labels and Walk-Forward Validation — code 3
import numpy as np

def forward_folds(n, n_folds=6, gap=21):
    """Training ends gap days before validation starts."""
    folds = np.array_split(np.arange(n), n_folds)
    for test in folds[1:]:
        train = np.arange(0, test[0] - gap)
        yield train, test
