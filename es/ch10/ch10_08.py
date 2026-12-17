# Capítulo 10 ¿Cómo definir una caída brusca? — code 8
import hashlib

def label_report(lab, gap):
    v = lab.dropna()
    return {
        "first": str(v.index[0]),
        "last": str(v.index[-1]),
        "days": int(len(v)),
        "ones": int(v.sum()),
        "ratio": round(float(v.mean()), 4),
        "episodes": count_episodes(v, gap),
        "hash": hashlib.sha256(
            v.to_numpy(dtype="int8").tobytes()).hexdigest()[:12],
    }
