# Chapter 16 Writing "Not Shown" as a Conclusion — code 5
from dataclasses import dataclass

@dataclass
class Result:
    cagr: float
    mdd: float   # negative, e.g. -30.1
    ce: float

def compare(current: dict, candidate: dict,
            tol_ce=0.2, tol_mdd=1.0) -> dict:
    """current, candidate: {test site name: Result}.
    tol_*: differences smaller than this count as 'same' (example values)."""
    wins, losses, ties = [], [], []
    for name, cur in current.items():
        new = candidate[name]
        d_ce = new.ce - cur.ce
        d_mdd = new.mdd - cur.mdd      # positive means a shallower drawdown
        if d_ce > tol_ce and d_mdd > -tol_mdd:
            wins.append(name)
        elif d_ce < -tol_ce or d_mdd < -tol_mdd:
            losses.append(name)
        else:
            ties.append(name)
    if wins and not losses:
        verdict = "consider adopting"
    elif losses:
        verdict = "keep (improvement not shown)"
    else:
        verdict = "keep (no difference, more testing needed)"
    return {"verdict": verdict, "wins": wins,
            "losses": losses, "ties": ties}
