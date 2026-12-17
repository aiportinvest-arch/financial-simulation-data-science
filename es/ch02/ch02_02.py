# Capítulo 2 Un mapa de los datos públicos — code 2
import pandas as pd

obs = pd.DataFrame({
    "ref": pd.to_datetime(
        ["2026-01-31", "2026-02-28", "2026-03-31"]),
    "pub": pd.to_datetime(
        ["2026-02-05", "2026-03-05", "2026-04-05"]),
    "x": [4.0, 4.2, 4.1],
})
if obs["pub"].isna().any():
    raise ValueError("hay filas sin fecha de publicación")

days = pd.DataFrame(
    {"date": pd.date_range("2026-02-01", "2026-04-10")})
out = pd.merge_asof(
    days, obs.sort_values("pub"),
    left_on="date", right_on="pub",
    direction="backward")
assert (out["pub"].dropna() <= out.loc[
    out["pub"].notna(), "date"]).all()
