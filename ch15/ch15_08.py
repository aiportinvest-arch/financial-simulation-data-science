# 15장 함정 3 비용·회전·국면 — 코드 8
import pandas as pd

def cost_sweep(target, ret, run, summary,
               costs_bp=(0, 5, 10, 20, 30)):
    """비용을 바꿔 가며 같은 전략을 돌린다.
    순위가 비용 몇 bp에서 뒤집히는지 본다."""
    rows = []
    for c in costs_bp:
        net, turnover = run(target, ret, cost=c / 10_000)
        s = summary(net)
        rows.append({"cost_bp": c, **s, "turnover": turnover})
    return pd.DataFrame(rows).set_index("cost_bp")

def regime_table(net: pd.Series, bh: pd.Series,
                 regimes: dict) -> pd.DataFrame:
    """regimes: {'2008': (고점일, 저점일, 회복 끝일), ...}
    날짜는 매수 보유 기준으로 미리 정해 두고,
    결과를 본 뒤 옮기지 않는다."""
    def path(r, a, b):
        part = r[(r.index > a) & (r.index <= b)]
        return float((1 + part).prod() - 1) * 100

    out = {}
    for name, (peak, trough, end) in regimes.items():
        out[name] = {
            "전략 손실": path(net, peak, trough),
            "전략 회복": path(net, trough, end),
            "보유 손실": path(bh, peak, trough),
            "보유 회복": path(bh, trough, end),
        }
    return pd.DataFrame(out).T.round(1)
