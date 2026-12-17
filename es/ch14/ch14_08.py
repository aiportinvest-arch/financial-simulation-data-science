# Capítulo 14 Trampa 2: sesgo de supervivencia y de anticipación — code 8
def test_truncation(make_signal, data, days):
    full = make_signal(data)
    for d in days:
        part = make_signal(data.loc[:d])
        assert np.isclose(part.loc[d], full.loc[d], equal_nan=True), d
