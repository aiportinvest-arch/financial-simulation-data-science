# Chapter 15 Trap 3: Costs, Turnover, Regimes — code 10
import json

def load_regimes(path):
    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    print("Regimes decided on:", doc["decided_on"], "basis:", doc["basis"])
    return {k: tuple(pd.Timestamp(d) for d in v)
            for k, v in doc["regimes"].items()}
