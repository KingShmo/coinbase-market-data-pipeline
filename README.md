
# 🟦 Coinbase Market Data Pipeline

A lightweight analytics pipeline that fetches hourly BTC and ETH market data from the Coinbase Exchange API, loads it into a DuckDB warehouse, performs data-quality validation, computes analytics, and generates reproducible outputs including CSVs and visualizations.

This project demonstrates strong engineering fundamentals across ingestion, validation, transformation, and analysis.  
Part 2 includes a written investigation of a volume discrepancy scenario and outlines a structured data‑quality strategy based on real ETL and reconciliation experience.

---

## 🗂️ Table of Contents
- [Overview](#overview)
- [Project Features](#project-features)
- [Project Structure](#project-structure)
- [How to Run](#how-to-run)
- [Data‑Quality Checks](#data-quality-checks)
- [Part 2 Analysis](#part-2-data-quality-analysis)
- [Skills Demonstrated](#skills-demonstrated)

---

## 📘 Overview
This pipeline performs the following:

- Ingests hourly OHLCV candles from the Coinbase Exchange API  
- Normalizes and stores data in DuckDB  
- Runs validation checks to surface data‑quality issues  
- Computes analytics such as summary statistics, hourly patterns, and rolling correlations  
- Saves visual outputs to the `outputs/` directory  
- Documents the investigation and prevention strategy for a real‑world discrepancy scenario  

The structure emphasizes modularity, reproducibility, and clarity — similar to internal analytics workflows used in trading, risk, and financial engineering teams.

---

## ⚙️ Project Features

### 📥 Data Ingestion
- Fetches hourly BTC‑USD and ETH‑USD candles  
- Converts timestamps to UTC  
- Computes hourly average price  
- Modular API ingestion logic  

### 🏛️ Warehouse Layer
- Stores normalized data in DuckDB  
- Rebuilds analytical tables for consistent querying  

### 📊 Analysis
- Summary statistics per asset  
- Hourly volume behavior  
- Rolling correlation of hourly returns between BTC and ETH  
- Visualization of price and volume trends  

### 📁 Outputs
Generated in the `outputs/` folder:

- `summary_stats.csv`  
- `hourly_volume_pattern.csv`  
- `rolling_corr.csv`  
- `volume.png`  
- `price.png`  

---
## 📊 Interactive Dashboard 

Built a live dashboard using **Streamlit** and **Plotly**.
- **Live Pipeline Control:** Trigger a fresh data pull directly from the UI without running scripts manually.
- **Dual-Axis Charts:** Overlay Price vs. Volume to see market depth.
- **Drill-Downs:** Interactive tabs for Data Quality reports.
---
## 🧱 Project Structure
```
coinbase-market-data-pipeline/
│
├── src/
│   ├── config.py
│   ├── fetch.py
│   ├── db.py
│   ├── analyze.py
│   ├── visualize.py
│   └── main.py
    └── dashboard.py
│
├── outputs/
│   └── (generated analytics + plots)
│
├── requirements.txt
├── PART2.md
└── README.md
```

---

## 🚀 How to Run the Pipeline

### 1. Create a virtual environment
```
python -m venv .venv
```

### 2. Activate it (Windows)
```
.venv\Scripts\activate
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Run the pipeline
```
This launches the UI where you can trigger the pipeline and visualize data instantly
streamlit run src/dashboard.py
OR
python -m src.main (for termnal only)
```

All outputs will appear in:

```
outputs/
```

---

## 🔎 Data‑Quality Checks

The pipeline automatically validates the dataset and flags common issues:

- Duplicate `(product_id, timestamp)` rows  
- Non‑positive pricing  
- Missing hourly intervals per asset  

These checks mirror validation layers used by data engineering and finance analytics teams to detect ingestion drift early.

---

## 📝 Part 2: Data‑Quality Analysis

See `PART2.md` for:

- Analysis of discrepancies
- A structured investigation plan  
- A long‑term prevention and monitoring strategy  

This analysis draws on experience from ETL pipelines, financial reconciliations, and dashboarding work.

---

## 🧠 Skills Demonstrated
- Python data engineering  
- Data‑quality validation  
- Financial data analysis  
- Modular pipeline design  
- Clear documentation and reasoning  

This project reflects the engineering approach used in past work involving ETL pipelines, reconciliation tools, and financial reporting dashboards at JPMC and Coca-Cola.
