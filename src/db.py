import duckdb
import pandas as pd
from .config import DB_PATH

def get_conn():
    return duckdb.connect(DB_PATH)

def init_schema():
    conn = get_conn()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS candles (
            product_id TEXT,
            ts TIMESTAMP,
            open DOUBLE,
            high DOUBLE,
            low DOUBLE,
            close DOUBLE,
            volume DOUBLE,
            avg_price DOUBLE
        );
    """)
    conn.close()

def load(df):
    if df.empty:
        return

    conn = get_conn()
    conn.execute("TRUNCATE TABLE candles;")
    conn.register("df", df)
    conn.execute("""
        INSERT INTO candles
        SELECT product_id, time, open, high, low, close, volume, avg_price
        FROM df
    """)
    conn.close()

def read():
    conn = get_conn()
    df = conn.execute("SELECT * FROM candles ORDER BY product_id, ts").fetchdf()
    conn.close()
    return df
