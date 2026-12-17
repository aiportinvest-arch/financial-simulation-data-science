# Capítulo 2 Un mapa de los datos públicos — code 8
import pandas as pd

rows = pd.DataFrame(
    [("M", "2026-02", 4.2, "2026-03-05"),
     ("M", "2026-02", 4.0, "2026-04-05"),
     ("M", "2026-03", 4.1, "2026-04-05")],
    columns=["series", "ref", "value", "got"])
rows["got"] = pd.to_datetime(rows["got"])

def as_of(rows, t):
    seen = rows[rows["got"] <= pd.Timestamp(t)]
    seen = seen.sort_values("got")
    return seen.groupby(["series", "ref"]).tail(1)

print(as_of(rows, "2026-03-31")[["ref", "value"]].to_string(index=False))
print(as_of(rows, "2026-04-30")[["ref", "value"]].to_string(index=False))
