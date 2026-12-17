# Chapter 6 A Successful Run Is Not Fresh Data — code 9
def looks_truncated(rows, limit):
    """If the row count equals the cap, the tail may have been cut off."""
    return len(rows) >= limit
