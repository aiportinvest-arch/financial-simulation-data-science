# Capítulo 18 Comunicar con pantallas e informes — code 1
def alarm(flags, on=3, off=5):
    """flags: 0/1 en orden de fecha (1 = supera el criterio). Devuelve: estado de la alerta por fecha."""
    state, up, down, out = 0, 0, 0, []
    for v in flags:
        up = up + 1 if v else 0
        down = 0 if v else down + 1
        if not state and up >= on:
            state = 1
        elif state and down >= off:
            state = 0
        out.append(state)
    return out
