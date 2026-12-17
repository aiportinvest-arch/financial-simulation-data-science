# Capítulo 16 Escribir «no demostrado» como conclusión — code 4
def ce_gap(mu_list, sigma=0.16, gamma=3.0, w_a=1.0, w_b=0.5):
    """Calcula EC(a) - EC(b) variando el supuesto de exceso de rendimiento esperado."""
    out = {}
    for mu in mu_list:
        ce = [w * mu - gamma / 2 * (w * sigma) ** 2
              for w in (w_a, w_b)]
        out[mu] = ce[0] - ce[1]
    return out

# ce_gap([0.06, 0.05, 0.04]) -> aprox. +0.0012, -0.0038, -0.0088
