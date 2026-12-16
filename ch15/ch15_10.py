# 15장 함정 3 비용·회전·국면 — 코드 10
import json

def load_regimes(path):
    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    print("국면 정의일:", doc["decided_on"], "기준:", doc["basis"])
    return {k: tuple(pd.Timestamp(d) for d in v)
            for k, v in doc["regimes"].items()}
