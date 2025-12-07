from datetime import datetime, timezone

PRODUCTS = ["BTC-USD", "ETH-USD"]

START = datetime(2025, 11, 17, tzinfo=timezone.utc)
END   = datetime(2025, 11, 24, tzinfo=timezone.utc)

BASE_URL = "https://api.exchange.coinbase.com"
GRANULARITY = 3600  # 1 hour candles
#decided to us DuckDB (never used before)
DB_PATH = "coinbase.duckdb"
