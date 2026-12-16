# 12장 백테스트 엔진 직접 짜기 — 코드 6
def gross_return(w, ret_risk, ret_safe):
    held = w.shift(1).fillna(0)        # 두 항 모두 어제 비중
    return held * ret_risk + (1 - held) * ret_safe
