# Chapter 8 Deployment and Backup Consistency — code 11
import unicodedata

def norm_path(rel: str) -> str:
    return unicodedata.normalize("NFC", rel)
