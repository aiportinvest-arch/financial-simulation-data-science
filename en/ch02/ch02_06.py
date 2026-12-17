# Chapter 2 A Map of Public Data — code 6
LIMIT = 60_000_000

def read_checked(resp):
    blob = resp.read(LIMIT + 1)
    if len(blob) > LIMIT:
        raise ValueError("over the cap: truncated files are not saved")
    return blob

def last_date_csv(blob, col=0):
    lines = blob.decode("utf-8-sig").strip().splitlines()
    if len(lines) < 2:
        raise ValueError("CSV with no rows")
    return max(x.split(",")[col] for x in lines[1:] if x)
