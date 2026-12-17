# Chapter 8 Deployment and Backup Consistency — code 9
def to_delete(names, keep=7):
    """Names that start with a date, like '2026-12-14.tar.gz'.
    Keep the newest keep entries and return the ones to delete."""
    return sorted(names)[:-keep] if len(names) > keep else []
