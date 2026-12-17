# Chapter 11 Overlapping Labels and Walk-Forward Validation — code 6
import numpy as np
import pandas as pd

def purged_splits(index: pd.DatetimeIndex, n_folds: int,
                  horizon: int):
    """Split folds in time order and drop the
    horizon days before validation starts from training."""
    pos = np.arange(len(index))
    folds = np.array_split(pos, n_folds)
    for k in range(1, n_folds):        # first fold is training only
        test = folds[k]
        lo = test[0]
        train = pos[pos < lo - horizon]  # past only, purged at the end
        yield train, test

def thinned_auc(score, label, step: int, auc_fn):
    """Compute the AUC of samples spaced step days apart for each start day."""
    s, y = np.asarray(score), np.asarray(label)
    out = []
    for start in range(step):
        ss, yy = s[start::step], y[start::step]
        ok = ~np.isnan(yy)
        if yy[ok].min() != yy[ok].max():   # both classes must be present
            out.append(auc_fn(yy[ok], ss[ok]))
    return min(out), max(out)
