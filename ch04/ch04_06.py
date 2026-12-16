# 4장 한국 시장 데이터의 빈틈 — 코드 6
EXACT = {"전자금융": "금융", "전기장비": "산업재"}
KEYWORDS = [("정보기술", ["반도체", "전자"]),
            ("산업재", ["전기", "조선"]),
            ("금융", ["은행", "금융"])]

def to_sector(name):
    if name in EXACT:
        return EXACT[name], "대응표"
    for sector, words in KEYWORDS:
        if any(w in name for w in words):
            return sector, "키워드"
    return "기타", "미매칭"
