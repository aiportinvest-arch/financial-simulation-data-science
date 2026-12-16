# 16장 입증 못 함을 결론으로 쓰기 — 코드 5
from dataclasses import dataclass

@dataclass
class Result:
    cagr: float
    mdd: float   # 음수, 예: -30.1
    ce: float

def compare(current: dict, candidate: dict,
            tol_ce=0.2, tol_mdd=1.0) -> dict:
    """current, candidate: {시험장 이름: Result}.
    tol_*: 이보다 작은 차이는 '같음'으로 본다(예시 값)."""
    wins, losses, ties = [], [], []
    for name, cur in current.items():
        new = candidate[name]
        d_ce = new.ce - cur.ce
        d_mdd = new.mdd - cur.mdd      # 양수면 낙폭이 얕아짐
        if d_ce > tol_ce and d_mdd > -tol_mdd:
            wins.append(name)
        elif d_ce < -tol_ce or d_mdd < -tol_mdd:
            losses.append(name)
        else:
            ties.append(name)
    if wins and not losses:
        verdict = "채택 검토"
    elif losses:
        verdict = "유지(개선 입증 못 함)"
    else:
        verdict = "유지(차이 없음, 추가 시험 필요)"
    return {"verdict": verdict, "wins": wins,
            "losses": losses, "ties": ties}
