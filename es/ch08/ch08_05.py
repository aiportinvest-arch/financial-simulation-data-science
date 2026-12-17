# Capítulo 8 Coherencia entre despliegue y respaldo — code 5
from pathlib import Path

def record_deploy(log_path: Path, m: dict, when: str):
    line = f"{when}\t{fingerprint(m)}\t{len(m)}\n"
    with log_path.open("a", encoding="utf-8") as f:
        f.write(line)
