# 12장 백테스트 엔진 직접 짜기 — 코드 2
def breakeven_cost(net_fn, base_ce, costs=range(0, 101, 5)):
    """net_fn(c)는 비용 c에서의 일 순수익. 단위는 bp."""
    for bp in costs:
        if ce_annual(net_fn(bp / 10000)) <= base_ce:
            return bp
    return None          # 시험한 범위 안에서는 우위가 남는다
