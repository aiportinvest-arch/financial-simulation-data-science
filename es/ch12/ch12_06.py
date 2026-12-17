# Capítulo 12 Escribir tu propio motor de backtesting — code 6
def gross_return(w, ret_risk, ret_safe):
    held = w.shift(1).fillna(0)        # la ponderación de ayer en ambos términos
    return held * ret_risk + (1 - held) * ret_safe
