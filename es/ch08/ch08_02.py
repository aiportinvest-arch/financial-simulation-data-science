# Capítulo 8 Coherencia entre despliegue y respaldo — code 2
SKIP_DIRS = {".git", "__pycache__", "logs"}

def skipped(rel: str) -> bool:
    *dirs, name = rel.split("/")
    if name == ".env" or name.startswith(".env."):
        return True
    return any(d in SKIP_DIRS for d in dirs)
