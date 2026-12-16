# 11장 겹치는 라벨과 전진 검증 — 코드 5
import hashlib, json

CONFIG = {
    "label": {"horizon": 21, "drop": -0.07, "basis": "min_close"},
    "split": {"type": "forward", "folds": 6, "purge": 21},
    "train_cutoff": "2030-01-31",
    "retrain": "yearly",
    "features": ["ret_63", "vol_21"],
    "metrics": ["auc", "auc_thinned", "shift_null"],
    "drop_rule": "바깥 표본 3년 뒤 기준선 95% 미만이면 폐기",
}

def config_id(cfg):
    s = json.dumps(cfg, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(s.encode()).hexdigest()[:12]
