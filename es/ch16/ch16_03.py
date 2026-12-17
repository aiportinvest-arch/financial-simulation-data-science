# Capítulo 16 Escribir «no demostrado» como conclusión — code 3
def years_needed(d, s, z_alpha=1.645, z_beta=0.84):
    """Años necesarios para detectar una diferencia anual d dentro de un error de seguimiento s."""
    return ((z_alpha + z_beta) * s / d) ** 2
