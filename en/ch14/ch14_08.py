# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 8
def test_truncation(make_signal, data, days):
    full = make_signal(data)
    for d in days:
        part = make_signal(data.loc[:d])
        assert np.isclose(part.loc[d], full.loc[d], equal_nan=True), d
