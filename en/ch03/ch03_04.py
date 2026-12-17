# Chapter 3 Collectors Fail — code 4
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
                bad += 1        # count a half-written line and move on
    return count, bad
