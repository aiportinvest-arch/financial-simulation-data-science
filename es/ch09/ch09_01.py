# Capítulo 9 El informe de verificación automática — code 1
def subject(date, issues, warns, parts):
    """parts: con la forma [("Pantallas", 44, 44), ("Lotes", 3, 3)]."""
    head = f"[{issues} anomalías]" if issues else "[Normal]"
    tail = " · ".join(f"{n} {ok}/{total}" for n, ok, total in parts)
    return f"{head} [Verificación diaria] {date} · {warns} avisos de atención · {tail}"
