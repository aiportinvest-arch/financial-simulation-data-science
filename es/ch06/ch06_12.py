# Capítulo 6 Que la recolección funcione no significa datos frescos — code 12
def missing_series(df, key, expected):
    return sorted(set(expected) - set(df[key].unique()))
