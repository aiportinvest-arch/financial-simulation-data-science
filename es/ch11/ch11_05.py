# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 5
import hashlib, json

CONFIG = {
    "label": {"horizon": 21, "drop": -0.07, "basis": "min_close"},
    "split": {"type": "forward", "folds": 6, "purge": 21},
    "train_cutoff": "2030-01-31",
    "retrain": "yearly",
    "features": ["ret_63", "vol_21"],
    "metrics": ["auc", "auc_thinned", "shift_null"],
    "drop_rule": "descartar si tras 3 años fuera de la muestra queda por debajo del 95% de la línea base",
}

def config_id(cfg):
    s = json.dumps(cfg, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(s.encode()).hexdigest()[:12]
