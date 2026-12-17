# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 4
import hashlib, json

def seal(ledger, record):
    prev = ledger[-1]["hash"] if ledger else "0" * 64
    body = json.dumps(record, sort_keys=True, ensure_ascii=False)
    h = hashlib.sha256((prev + body).encode()).hexdigest()
    ledger.append({"record": record, "prev": prev, "hash": h})
    return h

def verify(ledger):
    prev = "0" * 64
    for e in ledger:
        body = json.dumps(e["record"], sort_keys=True,
                          ensure_ascii=False)
        h = hashlib.sha256((prev + body).encode()).hexdigest()
        if e["prev"] != prev or e["hash"] != h:
            return False
        prev = e["hash"]
    return True
