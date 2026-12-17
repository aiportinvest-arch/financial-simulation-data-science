# Capítulo 8 Coherencia entre despliegue y respaldo — code 11
import unicodedata

def norm_path(rel: str) -> str:
    return unicodedata.normalize("NFC", rel)
