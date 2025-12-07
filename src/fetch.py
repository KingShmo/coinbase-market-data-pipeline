import requests
import pandas as pd
from datetime import datetime
from .config import BASE_URL, GRANULARITY, PRODUCTS, START, END

def _fetch_candles(product_id):
    url = f"{BASE_URL}/products/{product_id}/candles"
    params = {
        "start": START.isoformat(),
        "end": END.isoformat(),
        "granularity": GRANULARITY,
    }
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    raw = r.json() or []

    df = pd.DataFrame(
        raw,
        columns=["time", "low", "high", "open", "close", "volume"]
    )

    if df.empty:
        return df

    df["time"] = pd.to_datetime(df["time"], unit="s", utc=True)
    df["product_id"] = product_id
    df["avg_price"] = (df["open"] + df["high"] + df["low"] + df["close"]) / 4
    return df


def fetch_all():
    frames = []
    for product in PRODUCTS:
        f = _fetch_candles(product)
        frames.append(f)
    return pd.concat(frames, ignore_index=True)
