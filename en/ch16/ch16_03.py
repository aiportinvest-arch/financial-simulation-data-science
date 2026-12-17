# Chapter 16 Writing "Not Shown" as a Conclusion — code 3
def years_needed(d, s, z_alpha=1.645, z_beta=0.84):
    """Years needed to detect an annual difference d inside tracking error s."""
    return ((z_alpha + z_beta) * s / d) ** 2
