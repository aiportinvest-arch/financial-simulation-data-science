# Chapter 14 Trap 2: Survivorship and Look-Ahead Bias — code 4
def expanding_z(x, min_obs=252):
    """Standardize using only the mean and standard deviation up to that day."""
    m = x.expanding(min_obs).mean()
    s = x.expanding(min_obs).std()
    return (x - m) / s
