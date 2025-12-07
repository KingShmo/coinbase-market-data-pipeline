Coinbase Analytics Take-Home

This project implements a small analytics pipeline that pulls hourly BTC and ETH candles from the Coinbase Exchange API, loads them into a DuckDB warehouse, runs data-quality checks, computes summary statistics, and produces visualizations and CSV reports.

The goal is to demonstrate clean engineering practices, reproducible analytics, and structured thinking across ingestion, validation, transformation, and analysis.

The repository also includes Part 2 in PART2.md, where I walk through the investigation of a volume discrepancy, outline systematic debugging steps, and propose preventive data-quality safeguards based on real experience building reconciliation and ETL workflows.

Project Features
Data Ingestion

Pulls hourly OHLCV candles for BTC-USD and ETH-USD

Converts timestamps to UTC

Computes an average price per hour

Warehouse Layer

Stores normalized candles in DuckDB

Recreates a simple analytical table for repeatable querying

Analysis

Summary statistics per asset

Hourly volume patterns

Rolling correlation between BTC and ETH hourly returns

Automated data-quality checks for duplicates, non-positive prices, and missing hours

Outputs

Saved in the outputs/ folder:

summary_stats.csv
hourly_volume_pattern.csv
rolling_corr.csv
volume.png
price.png

Project Structure
coinbase-analytics-takehome/
│
├── src/
│   ├── config.py
│   ├── fetch.py
│   ├── db.py
│   ├── analyze.py
│   ├── visualize.py
│   └── main.py
│
├── outputs/
│   └── (generated analytics + plots)
│
├── requirements.txt
├── PART2.md
└── README.md

How to Run the Pipeline
1. Create a virtual environment
python -m venv .venv

2. Activate it

Windows (cmd):

.venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the pipeline
python -m src.main


When it finishes, check the outputs/ directory for CSV summaries and PNG visualizations.

Data-Quality Checks Performed

The pipeline automatically checks for:

Duplicate (product_id, timestamp) rows

Non-positive prices

Missing hourly intervals per asset

These checks help detect ingestion gaps or transformation issues early, similar to the reconciliation and pipeline validation strategies used in real analytics systems.

Part 2: Data-Quality Analysis

See PART2.md for a full written response covering:

Root Cause Analysis

Systematic Investigation Plan

Prevention Strategy

The write-up ties back to practical experience building ETL flows, reconciliation tools, and financial dashboards.

Skills Demonstrated

Python data engineering

API ingestion and normalization

DuckDB analytical modeling

Data-quality validation

Financial data analysis

Pipeline structure and modularization

Clear communication through documentation

This project reflects the same engineering approach I used while building ETL workflows, reconciliation systems, and financial analytics dashboards at JPMorgan, Ascendion, and Coca Cola.