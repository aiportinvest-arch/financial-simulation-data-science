# Chapter 12 Writing Your Own Backtest Engine — code 6
def gross_return(w, ret_risk, ret_safe):
    held = w.shift(1).fillna(0)        # yesterday's weight for both terms
    return held * ret_risk + (1 - held) * ret_safe
