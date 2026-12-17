# Chapter 11 Overlapping Labels and Walk-Forward Validation — code 5
import hashlib, json

CONFIG = {
    "label": {"horizon": 21, "drop": -0.07, "basis": "min_close"},
    "split": {"type": "forward", "folds": 6, "purge": 21},
    "train_cutoff": "2030-01-31",
    "retrain": "yearly",
    "features": ["ret_63", "vol_21"],
    "metrics": ["auc", "auc_thinned", "shift_null"],
    "drop_rule": "drop if below the baseline 95% after 3 years out of sample",
}

def config_id(cfg):
    s = json.dumps(cfg, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(s.encode()).hexdigest()[:12]
