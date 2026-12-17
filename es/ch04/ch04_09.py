# Capítulo 4 Vacíos en los datos del mercado coreano — code 9
import pandas as pd

def zero_sum_check(flows, tol=0.001):
    """flows: compras netas por fecha x tipo de inversionista. Devuelve los días en que la suma no es 0."""
    gross = flows.abs().sum(axis=1) / 2           # tamaño aproximado de la negociación
    ratio = flows.sum(axis=1).abs() / gross.where(gross > 0)
    return ratio[ratio > tol]

def members_on(snap, day):
    """La instantánea de composición más reciente entre las recibidas antes de day."""
    seen = snap[snap["got"] <= pd.Timestamp(day)]
    if seen.empty:
        raise LookupError(f"no hay instantánea de composición anterior a {day}")
    return seen[seen["got"] == seen["got"].max()]
