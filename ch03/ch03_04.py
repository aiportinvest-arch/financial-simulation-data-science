# 3장 수집기는 실패한다 — 코드 4
import json
from collections import Counter

def summarize(path):
    count, bad = Counter(), 0
    with open(path, encoding="utf8") as fh:
        for line in fh:
            try:
                x = json.loads(line)
                count[(x["key"], x["err"])] += 1
            except (ValueError, KeyError):
                bad += 1        # 반쪽 줄은 세고 넘어간다
    return count, bad
