# Chapter 11 Overlapping Labels and Walk-Forward Validation — code 12
import pandas as pd

def split_by_known_date(df, test_start):
    """df['known']: the date on which that row's label was settled."""
    train = df[df["known"] < test_start]
    test = df[df.index >= test_start]
    return train, test
