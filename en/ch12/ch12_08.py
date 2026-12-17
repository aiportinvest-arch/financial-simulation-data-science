# Chapter 12 Writing Your Own Backtest Engine — code 8
import numpy as np
import pandas as pd

idx = pd.bdate_range("2030-01-01", periods=500)      # hypothetical
ret = pd.Series(np.random.default_rng(0).normal(0, .01, 500), idx)

one = run(pd.Series(1.0, idx), ret)
assert np.allclose(one["net"].iloc[1:], ret.iloc[1:])
assert one["turn"].sum() == 1.0

zero = run(pd.Series(0.0, idx), ret)
assert (zero["net"] == 0).all()

# Example A's five days
dA = pd.bdate_range("2030-01-01", periods=5)
A = run(pd.Series([1, 1, .4, .45, 1.], dA),
        pd.Series([.01, -.03, .02, -.01, .02], dA))
print(A.round(4))
print(f"Example A cumulative {(1 + A['net']).prod() - 1:.3%}")   # -0.884%
print("Tests passed: always 100%, always 0%")
