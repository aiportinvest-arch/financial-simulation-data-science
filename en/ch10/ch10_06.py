# Chapter 10 How Do We Define a Crash? — code 6
import pandas as pd

c = pd.Series([100, 98, 95, 91, 93, 97, 99, 96, 94, 98.])
y = crash_label(c, 3, -0.05)
assert y.iloc[:7].tolist() == [1, 1, 0, 0, 0, 0, 1]
assert y.iloc[7:].isna().all()
assert count_episodes(y, gap=1) == 2
print("labels", y.tolist())
print("events (gap=1)", count_episodes(y, gap=1))
