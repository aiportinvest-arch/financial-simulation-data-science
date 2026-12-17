# Chapter 6 A Successful Run Is Not Fresh Data — code 12
def missing_series(df, key, expected):
    return sorted(set(expected) - set(df[key].unique()))
