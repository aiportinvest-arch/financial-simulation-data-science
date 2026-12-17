# Capítulo 11 Etiquetas superpuestas y validación hacia adelante — code 7
def thinned_auc2(score, label, step, auc_fn):
    s, y = np.asarray(score), np.asarray(label, float)
    vals, skipped = [], 0
    for start in range(step):
        ss, yy = s[start::step], y[start::step]
        ok = ~np.isnan(yy)
        if len(np.unique(yy[ok])) < 2:
            skipped += 1
            continue
        vals.append(auc_fn(yy[ok], ss[ok]))
    if not vals:
        return {"n": 0, "skipped": skipped}
    return {"n": len(vals), "skipped": skipped,
            "min": min(vals), "median": float(np.median(vals)),
            "max": max(vals)}
