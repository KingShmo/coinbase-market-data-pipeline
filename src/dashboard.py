import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
import os

# --- PATH FIX ---
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# --- IMPORTS ---
from src.db import read
from src.analyze import add_returns, summary, quality_checks, rolling_corr
from src.main import run as run_pipeline

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Intern Assessment",
    page_icon="🟦",
    layout="wide"
)

# --- HEADER ---
st.title("🟦 Coinbase Analytics Engineering Intern Assessment")
st.markdown("""
**Candidate:** Anish Ketha | **Status:** 🟢 Live | **Source:** Coinbase Exchange API
""")
st.divider()

# --- LOAD DATA ---
@st.cache_data
def load_data():
    """Fetches data from DuckDB and adds return metrics."""
    df = read()
    if not df.empty:
        df = add_returns(df)
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Could not connect to database. Did you run `python -m src.main` first? Error: {e}")
    st.stop()

if df.empty:
    st.warning("Database is empty. Please run the ingestion pipeline first using the sidebar button.")
else:
    # --- METRICS ROW (KPIs) ---
    stats = summary(df)
    col1, col2, col3, col4 = st.columns(4)

    # Helper to display metrics nicely
    def display_metric(col, label, value, prefix="", suffix=""):
        col.metric(label=label, value=f"{prefix}{value:,.2f}{suffix}")

    # Get latest prices for display
    latest = df.sort_values("ts").groupby("product_id").last()

    with col1:
        st.subheader("BTC-USD")
        if "BTC-USD" in latest.index:
            display_metric(st, "Price", latest.loc["BTC-USD", "avg_price"], "$")
            display_metric(st, "24h Volatility", stats.loc["BTC-USD", "return_vol"] * 100, suffix="%")

    with col2:
        st.subheader("ETH-USD")
        if "ETH-USD" in latest.index:
            display_metric(st, "Price", latest.loc["ETH-USD", "avg_price"], "$")
            display_metric(st, "24h Volatility", stats.loc["ETH-USD", "return_vol"] * 100, suffix="%")

    with col3:
        st.subheader("Total Volume")
        if "BTC-USD" in stats.index:
            display_metric(st, "BTC Volume", stats.loc["BTC-USD", "volume_sum"], suffix=" BTC")
        if "ETH-USD" in stats.index:
            display_metric(st, "ETH Volume", stats.loc["ETH-USD", "volume_sum"], suffix=" ETH")
        
    with col4:
        st.subheader("Data Health")
        issues = quality_checks(df)
        if not issues:
            st.success("✅ System Healthy")
        else:
            st.error(f"⚠ {len(issues)} Issue(s) Detected")

    # --- NEW: DETAILED STATS TABLE (Matches Terminal Output) ---
    with st.expander("📊 View Detailed Summary Statistics (Min/Max/Mean)"):
        st.markdown("This table matches the raw terminal output from `src.main`.")
        # Format numbers nicely with commas
        st.dataframe(stats.style.format("{:,.2f}"), use_container_width=True)

    st.divider()

    # --- INTERACTIVE CHARTS ---
    st.subheader("📈 Market Analysis")

    tab1, tab2, tab3 = st.tabs(["Price & Volume", "Correlation", "Data Quality Report"])

    with tab1:
        product_select = st.selectbox("Select Asset", df["product_id"].unique())
        subset = df[df["product_id"] == product_select]

        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Bar(x=subset['ts'], y=subset['volume'], name="Volume", marker_color='#E0E6ED', opacity=0.5), secondary_y=False)
        fig.add_trace(go.Scatter(x=subset['ts'], y=subset['avg_price'], name="Price (USD)", line=dict(color='#0052FF', width=2)), secondary_y=True)

        fig.update_layout(
            title=f"{product_select} Hourly Price vs Volume",
            template="plotly_white",
            height=500,
            hovermode="x unified",
            legend=dict(orientation="h", y=1.02, yanchor="bottom", x=0, xanchor="left")
        )
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.markdown("### Rolling 24H Correlation (BTC vs ETH)")
        corr_df = rolling_corr(df)
        fig_corr = go.Figure()
        fig_corr.add_trace(go.Scatter(x=corr_df.index, y=corr_df["rolling_corr"], mode='lines', name='Correlation', line=dict(color='#0052FF')))
        fig_corr.update_layout(template="plotly_white", height=400, yaxis_title="Correlation Coefficient", xaxis_title="Time")
        st.plotly_chart(fig_corr, use_container_width=True)

    with tab3:
        st.markdown("### 🔍 Data Quality Audit")
        issues = quality_checks(df)
        if issues:
            st.error("The following data quality anomalies were detected:")
            for k, v in issues.items():
                st.markdown(f"* **{k}:** {v}")
        else:
            st.success("No duplicates, price gaps, or missing hours detected in the current window.")
        st.markdown("#### Raw Data Preview")
        st.dataframe(df.tail(10))

# --- SIDEBAR INFO ---
with st.sidebar:
    st.markdown("## 👨‍💻 Intern Assessment")
    st.markdown("Built by **Anish Ketha**")
    
    st.markdown("---")
    st.write("### 🔄 Pipeline Control")
    if st.button("Fetch New Data", type="primary"):
        with st.spinner("Fetching latest data from Coinbase..."):
            try:
                run_pipeline()
                st.cache_data.clear()
                st.success("Pipeline finished! Reloading...")
                st.rerun()
            except Exception as e:
                st.error(f"Pipeline failed: {e}")

    st.markdown("---")
    st.markdown("**Tools Used:**")
    st.code("Python\nDuckDB\nStreamlit\nPlotly", language="text")
    st.markdown("---")
    st.info("Part 2: Data Quality Analysis is available in `PART2.md`")