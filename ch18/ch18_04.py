# 18장 화면과 리포트로 전하기 — 코드 4
import re

RULES = [
    (r"PSI.*불합격(?! 판정이 아님)", "PSI 에 합격·불합격을 썼음"),
    (r"효과 없(음|다)", "'입증 못 함'을 바꿔 쓴 것인지 확인"),
    (r"적중(률)? ?\d+%", "적중은 'n번 중 k번'으로"),
    (r"위험 신호", "무엇의 경보이고 단계가 무엇인지 적기"),
]

def lint(text):
    out = []
    for no, line in enumerate(text.splitlines(), 1):
        for pattern, why in RULES:
            if re.search(pattern, line):
                out.append((no, why))
    return out

before = """KOSPI 모형 상태: PSI 4.76 (불합격). 수익률 −27.1%.
90% 범위 적중 67%. 위험 신호 발생."""
after = """PSI 4.76. 큼(기준 0.25). 합격·불합격 판정이 아님.
12개월 90% 범위 적중: 12번 중 8번."""
print(lint(before))
print(lint(after))
