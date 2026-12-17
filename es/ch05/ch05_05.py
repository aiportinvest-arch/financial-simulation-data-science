# Capítulo 5 Alinear el tiempo — code 5
import hashlib

def frozen_hash(df, last_day):
    part = df.loc[:last_day].round(6)
    text = part.to_csv(lineterminator="\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
