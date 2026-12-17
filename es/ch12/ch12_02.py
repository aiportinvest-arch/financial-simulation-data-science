# Capítulo 12 Escribir tu propio motor de backtesting — code 2
def breakeven_cost(net_fn, base_ce, costs=range(0, 101, 5)):
    """net_fn(c) es el rendimiento neto diario con costo c. La unidad es pb."""
    for bp in costs:
        if ce_annual(net_fn(bp / 10000)) <= base_ce:
            return bp
    return None          # dentro del rango probado, la ventaja se mantiene
