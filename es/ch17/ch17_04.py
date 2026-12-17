# Capítulo 17 El nombre de una métrica cambia el resultado — code 4
def require_ages(alive, ages):
    missing = [int(a) for a in ages if int(a) not in alive]
    if missing:
        raise ValueError(f"edades que faltan en la tabla de supervivencia: {missing[:5]}")
