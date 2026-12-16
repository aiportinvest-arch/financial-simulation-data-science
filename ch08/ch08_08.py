# 8장 배포·백업 정합성 — 코드 8
from collections import Counter

def by_folder(paths):
    return Counter(p.rsplit("/", 1)[0] if "/" in p else "."
                   for p in paths).most_common()
