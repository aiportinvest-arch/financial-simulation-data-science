# Capítulo 15 Trampa 3: costos, rotación y regímenes — code 10
import json

def load_regimes(path):
    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    print("Fecha de definición de los regímenes:", doc["decided_on"], "Base:", doc["basis"])
    return {k: tuple(pd.Timestamp(d) for d in v)
            for k, v in doc["regimes"].items()}
