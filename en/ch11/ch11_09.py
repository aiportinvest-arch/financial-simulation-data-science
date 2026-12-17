# Chapter 11 Overlapping Labels and Walk-Forward Validation — code 9
import numpy as np
import pandas as pd

idx = pd.bdate_range("2030-01-01", periods=600)   # hypothetical
h = 21
for train, test in purged_splits(idx, 6, h):
    assert train.max() + h < test.min()   # the label window does not reach
    assert len(np.intersect1d(train, test)) == 0
    print(f"train end {train.max()}, test start {test.min()}, "
          f"dropped rows {test.min() - train.max() - 1}")
