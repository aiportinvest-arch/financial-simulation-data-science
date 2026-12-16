# 10장 급락을 어떻게 정의할까 — 코드 2
def lag1_corr(s):
    s = np.asarray(s, float)
    return np.corrcoef(s[1:], s[:-1])[0, 1]
