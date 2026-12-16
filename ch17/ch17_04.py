# 17장 지표의 이름이 결과를 바꾼다 — 코드 4
def require_ages(alive, ages):
    missing = [int(a) for a in ages if int(a) not in alive]
    if missing:
        raise ValueError(f"생존표에 없는 나이: {missing[:5]}")
