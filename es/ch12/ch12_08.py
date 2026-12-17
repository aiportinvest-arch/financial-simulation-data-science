# Capítulo 12 Escribir tu propio motor de backtesting — code 8
import numpy as np
import pandas as pd

idx = pd.bdate_range("2030-01-01", periods=500)      # hipotético
ret = pd.Series(np.random.default_rng(0).normal(0, .01, 500), idx)

one = run(pd.Series(1.0, idx), ret)
assert np.allclose(one["net"].iloc[1:], ret.iloc[1:])
assert one["turn"].sum() == 1.0

zero = run(pd.Series(0.0, idx), ret)
assert (zero["net"] == 0).all()

# los cinco días del ejemplo A
dA = pd.bdate_range("2030-01-01", periods=5)
A = run(pd.Series([1, 1, .4, .45, 1.], dA),
        pd.Series([.01, -.03, .02, -.01, .02], dA))
print(A.round(4))
print(f"Ejemplo A, acumulado {(1 + A['net']).prod() - 1:.3%}")   # -0.884%
print("Pruebas aprobadas: siempre 100%, siempre 0%")
