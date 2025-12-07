from pathlib import Path

from .fetch import fetch_all
from .db import init_schema, load, read
from .analyze import (
    add_returns,
    summary,
    quality_checks,
    hourly_volume_pattern,
    rolling_corr,
)
from .visualize import plot_volume, plot_price


OUTPUT_DIR = Path("outputs")


def run():
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("Fetching candles...")
    df = fetch_all()

    print("Setting up DB...")
    init_schema()
    load(df)

    print("Reading from DB...")
    df2 = read()

    print("Adding returns...")
    df3 = add_returns(df2)

    # ---------- DATA QUALITY ----------
    print("\nData quality checks:")
    issues = quality_checks(df3)
    if not issues:
        print("  ✅ No obvious issues found.")
    else:
        for k, v in issues.items():
            print(f"  ⚠ {k}: {v}")

    # ---------- SUMMARY STATS ----------
    print("\nSummary stats:")
    stats = summary(df3)
    print(stats)

    stats.to_csv(OUTPUT_DIR / "summary_stats.csv")

    # ---------- HOURLY VOLUME PATTERN ----------
    hv = hourly_volume_pattern(df3)
    hv.to_csv(OUTPUT_DIR / "hourly_volume_pattern.csv", index=False)

    # ---------- ROLLING CORRELATION ----------
    corr = rolling_corr(df3)
    corr.to_csv(OUTPUT_DIR / "rolling_corr.csv")

    # ---------- PLOTS (optionally show, always save) ----------
    print("\nSaving plots to outputs/ ...")
    plot_volume(df3, OUTPUT_DIR / "volume.png")
    plot_price(df3, OUTPUT_DIR / "price.png")

    print("\nDone.")


if __name__ == "__main__":
    run()
