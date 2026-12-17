# Chapter 12 Writing Your Own Backtest Engine — code 2
def breakeven_cost(net_fn, base_ce, costs=range(0, 101, 5)):
    """net_fn(c) is the daily net return at cost c. Units are bp."""
    for bp in costs:
        if ce_annual(net_fn(bp / 10000)) <= base_ce:
            return bp
    return None          # the edge survives within the tested range
