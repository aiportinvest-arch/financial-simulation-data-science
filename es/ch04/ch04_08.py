# Capítulo 4 Vacíos en los datos del mercado coreano — code 8
import pandas as pd

def flow_score(net, turnover, window=250):
    """Estandariza la proporción de compras netas con referencia a los window días previos."""
    ratio = net / turnover.where(turnover > 0)
    past = ratio.shift(1)                 # hoy queda fuera de la referencia
    mean = past.rolling(window).mean()
    std = past.rolling(window).std()
    return (ratio - mean) / std.where(std > 0)
