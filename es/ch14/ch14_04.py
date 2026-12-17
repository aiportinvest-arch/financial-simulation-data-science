# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 4
def expanding_z(x, min_obs=252):
    """Estandariza usando solo la media y la desviación estándar hasta ese día."""
    m = x.expanding(min_obs).mean()
    s = x.expanding(min_obs).std()
    return (x - m) / s
