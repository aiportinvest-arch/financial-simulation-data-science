# Chapter 17 The Name of a Metric Changes the Result — code 4
def require_ages(alive, ages):
    missing = [int(a) for a in ages if int(a) not in alive]
    if missing:
        raise ValueError(f"Ages missing from the life table: {missing[:5]}")
