# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 1
import numpy as np

rng = np.random.default_rng(11)
N, h = 2520, 21
r = rng.normal(0, 0.01, N + h)
R = np.array([r[t+1:t+1+h].sum() for t in range(N)])

x = R - R.mean()
def acf(k):
    return (x[k:] * x[:-k]).sum() / (x * x).sum()

naive = R.std(ddof=1) / np.sqrt(N)
thin = R[::h].std(ddof=1) / np.sqrt(len(R[::h]))
