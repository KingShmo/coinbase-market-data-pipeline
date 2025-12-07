🟦 Coinbase Market Data Pipeline

A lightweight analytics pipeline that fetches hourly BTC and ETH market data from the Coinbase Exchange API, loads it into a DuckDB warehouse, performs data-quality validation, computes analytics, and generates reproducible outputs including CSVs and visualizations.

This project demonstrates strong engineering fundamentals across ingestion, validation, transformation, and analysis.
Part 2 includes a written investigation of a volume discrepancy scenario and outlines a structured data-quality strategy based on real ETL and reconciliation experience.

🗂️ Table of Contents

Overview

Project Features

Project Structure

How to Run

Data-Quality Checks

Part 2: Data-Quality Analysis

Skills Demonstrated

📘 Overview

This pipeline performs the following:

Ingests hourly OHLCV candles from the Coinbase Exchange API

Normalizes and stores data in DuckDB

Runs a series of validation checks to surface data-quality issues

Computes analytics such as summary statistics, hourly patterns, and rolling correlations

Saves visual outputs to the outputs/ directory

Documents the investigation and prevention strategy for a real-world data discrepancy scenario

The structure emphasizes modularity, reproducibility, and clarity — similar to internal analytics workflows used in trading, risk, and financial engineering teams.

⚙️ Project Features
📥 Data Ingestion

Fetches hourly BTC-USD and ETH-USD candles

Converts timestamps to UTC

Computes hourly average price

Uses clean, modular API ingestion logic

🏛️ Warehouse Layer

Stores normalized data in a DuckDB database

Rebuilds analytical tables for consistent querying

📊 Analysis

Summary statistics per asset

Hourly volume behavior

Rolling correlation of hourly returns between BTC and ETH

Visualization of price and volume trends

📁 Outputs

Generated in the outputs/ folder:

summary_stats.csv
hourly_volume_pattern.csv
rolling_corr.csv
volume.png
price.png

🧱 Project Structure
coinbase-market-data-pipeline/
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

🚀 How to Run the Pipeline
1. Create a virtual environment
python -m venv .venv

2. Activate it (Windows)
.venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the pipeline
python -m src.main


All outputs will appear in:

outputs/

🔎 Data-Quality Checks

The pipeline automatically validates the dataset and flags common issues:

Duplicate (product_id, timestamp) rows

Non-positive pricing

Missing hourly intervals per asset

These checks mirror simple but effective validation layers used in data engineering and finance analytics pipelines to catch ingestion drift and schema inconsistencies early.

📝 Part 2: Data-Quality Analysis

See PART2.md for a detailed write-up that covers:

Root cause examination of a $3B vs. $2.8B volume discrepancy

A step-by-step investigation strategy

A prevention plan with validation layers and monitoring

The analysis draws on practical experience with ETL processes, financial reconciliations, and model validation workflows.

🧠 Skills Demonstrated

Python data engineering

API ingestion and normalization

DuckDB analytics modeling

Data-quality validation and reconciliation logic

Financial data analysis

Modular, maintainable pipeline design

Clear documentation and communication

This project reflects the same engineering mindset used in previous work involving ETL pipelines, reconciliation tools, and financial reporting dashboards at JPMorgan, Ascendion, and Coca Cola.