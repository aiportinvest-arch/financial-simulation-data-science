# Chapter 8 Deployment and Backup Consistency — code 13
def prunable(releases, current: str, keep: int = 3):
    """From a list of date-named versions, the ones safe to delete."""
    old = sorted(releases)[:-keep] if len(releases) > keep else []
    return [r for r in old if r != current]
