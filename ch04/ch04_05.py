# 4장 한국 시장 데이터의 빈틈 — 코드 5
import itertools

def assign(name, rules):
    for sector, kws in rules:
        if any(k in name for k in kws):
            return sector
    return "기타"

def order_sensitive(names, rules):
    """순서에 따라 업종이 바뀌는 세부 업종을 찾는다."""
    seen = {n: set() for n in names}
    for order in itertools.permutations(rules):
        for n in names:
            seen[n].add(assign(n, order))
    return {n: s for n, s in seen.items() if len(s) > 1}
