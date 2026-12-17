# Capítulo 10 ¿Cómo definir una caída brusca? — code 7
import numpy as np

def auc_se(A, n1, n0):
    q1 = A / (2 - A)
    q2 = 2 * A * A / (1 + A)
    v = (A * (1 - A) + (n1 - 1) * (q1 - A * A)
         + (n0 - 1) * (q2 - A * A))
    return np.sqrt(v / (n1 * n0))
