# 12장 백테스트 엔진 직접 짜기 — 코드 5
import numpy as np
import pandas as pd

COST = 0.0010   # 회전 1단위당 10bp
BAND = 0.10     # 목표와 현재 차이가 이 안이면 거래하지 않는다

def run(target: pd.Series, ret: pd.Series,
        start: float = 0.0) -> pd.DataFrame:
    """target: 그날 끝에 정한 위험자산 목표 비중(0~1),
    ret: 위험자산 일 수익률, start: 첫날 전의 비중.
    안전자산 수익은 0으로 둔 단순판."""
    target, ret = target.align(ret, join="inner")   # 정렬
    w = np.zeros(len(target))
    prev = start
    for t in range(len(target)):                     # 띠
        gap = target.iloc[t] - prev
        w[t] = target.iloc[t] if abs(gap) > BAND else prev
        prev = w[t]
    w = pd.Series(w, index=target.index)
    held = w.shift(1).fillna(start)                  # 어제 비중
    turn = (w - held).abs()                          # 회전
    gross = held * ret            # 어제 비중이 오늘 수익을 번다
    net = gross - COST * turn                        # 비용
    return pd.DataFrame({"w": w, "turn": turn, "net": net})

def summary(net: pd.Series, gamma: float = 3.0) -> dict:
    eq = (1 + net).cumprod()
    years = len(net) / 252
    cagr = eq.iloc[-1] ** (1 / years) - 1
    mdd = (eq / eq.cummax() - 1).min()
    # 확실성 등가: 거듭제곱 효용 기준, 연율화
    ce = (np.mean((1 + net) ** (1 - gamma))) ** (1 / (1 - gamma)) - 1
    return {"cagr": cagr, "mdd": mdd, "ce": (1 + ce) ** 252 - 1}
