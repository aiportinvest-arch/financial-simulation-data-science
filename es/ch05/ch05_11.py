# Capítulo 5 Alinear el tiempo — code 11
def known_at(vintage, when):
    """Columnas de vintage: ref, pub, value. Serie conocida en el momento when."""
    seen = vintage[vintage["pub"] <= when].sort_values(["ref", "pub"])
    return seen.groupby("ref")["value"].last()
