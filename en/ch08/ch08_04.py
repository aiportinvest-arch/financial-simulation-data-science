# Chapter 8 Deployment and Backup Consistency — code 4
def stalled(remaining, k=3):
    """remaining: remaining counts in date order. True if it failed to fall k times in a row at the end."""
    if len(remaining) <= k or remaining[-1] == 0:
        return False
    tail = remaining[-(k + 1):]
    return all(b >= a for a, b in zip(tail, tail[1:]))
