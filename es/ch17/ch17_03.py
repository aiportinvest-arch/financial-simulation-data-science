# Capítulo 17 El nombre de una métrica cambia el resultado — code 3
import numpy as np
import pandas as pd

try:
    depletion_metrics
except NameError:            # al ejecutar solo este archivo
    from ch17_02 import depletion_metrics, shortfall_rate, verdict_counts

# Las cinco trayectorias de la sección 3 (hipotéticas)
ages = np.arange(65, 111)
bal = np.ones((5, ages.size))
for i, d in enumerate([83, 88, 93, 99]):
    bal[i, ages >= d] = 0.0
alive = {83: 0.6, 88: 0.4, 93: 0.2, 99: 0.05}
for name, v in depletion_metrics(bal, 65, alive).items():
    print(f"{name}: {v:.0%}")

# Retiro fijo nominal, inflación del 3% anual (supuesto ilustrativo)
w = 1 / 1.03 ** np.arange(31)
print(shortfall_rate(np.tile(w[:9 + 1], (1, 1))),   # años 0 a 9
      shortfall_rate(np.tile(w[:10 + 1], (1, 1))))  # años 0 a 10

# Diez casillas hipotéticas
v = pd.Series(["aprueba"] * 3 + ["indistinguible"] * 5 + ["peor"] * 2)
p = pd.DataFrame({"dev": [0.3] * 10, "all": [0.3] * 10})
p.loc[[3, 4, 5, 6], "dev"] = 0.02
for k, s in verdict_counts(v, p).items():
    print(k, s.round(2).to_dict())
