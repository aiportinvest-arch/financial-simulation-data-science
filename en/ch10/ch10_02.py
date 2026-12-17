# Chapter 10 How Do We Define a Crash? — code 2
def lag1_corr(s):
    s = np.asarray(s, float)
    return np.corrcoef(s[1:], s[:-1])[0, 1]
