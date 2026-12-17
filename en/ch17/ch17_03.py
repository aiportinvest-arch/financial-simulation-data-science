# Chapter 17 The Name of a Metric Changes the Result — code 3
import numpy as np
import pandas as pd

try:
    depletion_metrics
except NameError:            # when running this file on its own
    from ch17_02 import depletion_metrics, shortfall_rate, verdict_counts

# The five paths from Section 3 (hypothetical)
ages = np.arange(65, 111)
bal = np.ones((5, ages.size))
for i, d in enumerate([83, 88, 93, 99]):
    bal[i, ages >= d] = 0.0
alive = {83: 0.6, 88: 0.4, 93: 0.2, 99: 0.05}
for name, v in depletion_metrics(bal, 65, alive).items():
    print(f"{name}: {v:.0%}")

# Nominal fixed withdrawal, 3% annual inflation (illustrative assumption)
w = 1 / 1.03 ** np.arange(31)
print(shortfall_rate(np.tile(w[:9 + 1], (1, 1))),   # years 0-9
      shortfall_rate(np.tile(w[:10 + 1], (1, 1))))  # years 0-10

# Ten hypothetical cells
v = pd.Series(["pass"] * 3 + ["indistinguishable"] * 5 + ["bad"] * 2)
p = pd.DataFrame({"dev": [0.3] * 10, "all": [0.3] * 10})
p.loc[[3, 4, 5, 6], "dev"] = 0.02
for k, s in verdict_counts(v, p).items():
    print(k, s.round(2).to_dict())
