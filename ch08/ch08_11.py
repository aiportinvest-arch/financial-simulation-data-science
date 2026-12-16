# 8장 배포·백업 정합성 — 코드 11
import unicodedata

def norm_path(rel: str) -> str:
    return unicodedata.normalize("NFC", rel)
