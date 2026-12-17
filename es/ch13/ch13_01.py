# Capítulo 13 Trampa 1: sobreajuste — code 1
import json, time

def log_trial(path, inputs, definition, rule, score, kept):
    row = dict(at=time.strftime("%Y-%m-%d %H:%M:%S"),
               inputs=inputs, definition=definition,
               rule=rule, score=score, kept=kept)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

def count_trials(path):
    with open(path, encoding="utf-8") as f:
        rows = [json.loads(x) for x in f]
    keys = {(r["inputs"], r["definition"], r["rule"]) for r in rows}
    return len(rows), len(keys)
