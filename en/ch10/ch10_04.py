# Chapter 10 How Do We Define a Crash? — code 4
SPEC = {                        # save this before seeing any results
    "horizon": 21,
    "drop": [-0.05, -0.07, -0.10],
    "basis": "lowest close over t+1..t+h versus close_t",
    "price": "split- and dividend-adjusted close",
    "episode_gap": 21,
    "null": ["shift(min=63, n=500)", "ar1(n=1000)"],
    "report": "put all three thresholds in the table",
    "pass": "all three thresholds above the AR 97.5% quantile",
}
