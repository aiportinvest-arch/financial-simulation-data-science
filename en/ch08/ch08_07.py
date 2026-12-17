# Chapter 8 Deployment and Backup Consistency — code 7
def sane(expected: dict, last_count: int) -> bool:
    return bool(expected) and len(expected) >= last_count * 0.5
