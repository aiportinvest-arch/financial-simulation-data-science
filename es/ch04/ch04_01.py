# Capítulo 4 Vacíos en los datos del mercado coreano — code 1
def require(df, name, min_rows, cols, last_at_least=None):
    """Comprueba que la tabla recibida tenga una forma utilizable."""
    if df is None or len(df) < min_rows:
        n = 0 if df is None else len(df)
        raise ValueError(f"{name}: filas {n} < {min_rows}")
    missing = [c for c in cols if c not in df.columns]
    if missing:
        raise ValueError(f"{name}: faltan columnas {missing}")
    if last_at_least is not None and df.index.max() < last_at_least:
        raise ValueError(f"{name}: última fecha {df.index.max()}")
    return df
