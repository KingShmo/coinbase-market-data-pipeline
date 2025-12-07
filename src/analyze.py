import pandas as pd

def add_returns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["return"] = df.groupby("product_id")["avg_price"].pct_change()
    return df

def summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("product_id").agg(
        avg_price_min=("avg_price", "min"),
        avg_price_max=("avg_price", "max"),
        avg_price_mean=("avg_price", "mean"),
        volume_sum=("volume", "sum"),
        volume_mean=("volume", "mean"),
        return_vol=("return", "std"),  # volatility proxy
    )


def quality_checks(df: pd.DataFrame) -> dict:
    """
    Simple data-quality checks:
    - duplicate rows
    - non-positive prices
    - missing hours in the time series
    """
    problems = {}

    # 1) duplicates
    dupes = df[df.duplicated(["product_id", "ts"], keep=False)]
    if not dupes.empty:
        problems["duplicates"] = len(dupes)

    # 2) bad prices
    bad_prices = df[df["avg_price"] <= 0]
    if not bad_prices.empty:
        problems["non_positive_prices"] = len(bad_prices)

    # 3) missing hours per product
    missing_hours = {}
    for product, g in df.groupby("product_id"):
        g = g.sort_values("ts")
        diffs = g["ts"].diff().dt.total_seconds().dropna()
        # expect exactly 3600 seconds
        gaps = (diffs != 3600).sum()
        if gaps > 0:
            missing_hours[product] = int(gaps)

    if missing_hours:
        problems["missing_hours"] = missing_hours

    return problems


def hourly_volume_pattern(df: pd.DataFrame) -> pd.DataFrame:
    """Average volume by hour-of-day (UTC) for each product."""
    tmp = df.copy()
    tmp["hour_utc"] = tmp["ts"].dt.hour
    return (
        tmp.groupby(["product_id", "hour_utc"])["volume"]
        .mean()
        .reset_index(name="avg_volume")
    )


def rolling_corr(df: pd.DataFrame, window: int = 24) -> pd.DataFrame:
    """Rolling correlation between BTC-USD and ETH-USD returns."""
    wide = df.pivot(index="ts", columns="product_id", values="return")
    corr = wide["BTC-USD"].rolling(window).corr(wide["ETH-USD"])
    return corr.to_frame(name="rolling_corr").dropna()
