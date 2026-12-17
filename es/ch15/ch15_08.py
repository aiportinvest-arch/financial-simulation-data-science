# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 8
import pandas as pd

def cost_sweep(target, ret, run, summary,
               costs_bp=(0, 5, 10, 20, 30)):
    """Corre la misma estrategia cambiando el costo.
    Muestra con cuántos pb de costo se invierte el orden."""
    rows = []
    for c in costs_bp:
        net, turnover = run(target, ret, cost=c / 10_000)
        s = summary(net)
        rows.append({"cost_bp": c, **s, "turnover": turnover})
    return pd.DataFrame(rows).set_index("cost_bp")

def regime_table(net: pd.Series, bh: pd.Series,
                 regimes: dict) -> pd.DataFrame:
    """regimes: {'2008': (fecha del máximo, fecha del mínimo, fin de la recuperación), ...}
    Las fechas se fijan de antemano con base en comprar y mantener
    y no se mueven después de ver los resultados."""
    def path(r, a, b):
        part = r[(r.index > a) & (r.index <= b)]
        return float((1 + part).prod() - 1) * 100

    out = {}
    for name, (peak, trough, end) in regimes.items():
        out[name] = {
            "pérdida estrategia": path(net, peak, trough),
            "recuperación estrategia": path(net, trough, end),
            "pérdida tenencia": path(bh, peak, trough),
            "recuperación tenencia": path(bh, trough, end),
        }
    return pd.DataFrame(out).T.round(1)
