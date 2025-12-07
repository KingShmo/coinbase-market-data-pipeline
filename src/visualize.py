import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd


def plot_volume(df: pd.DataFrame, output_path: str | Path | None = None):
    fig, ax = plt.subplots()

    for product, g in df.groupby("product_id"):
        ax.plot(g["ts"], g["volume"], label=product)

    ax.set_title("Hourly Trading Volume")
    ax.set_xlabel("Time")
    ax.set_ylabel("Volume")
    ax.legend()
    fig.autofmt_xdate()

    if output_path is not None:
        fig.savefig(output_path, bbox_inches="tight")
        plt.close(fig)
    else:
        plt.show()


def plot_price(df: pd.DataFrame, output_path: str | Path | None = None):
    fig, ax = plt.subplots()

    for product, g in df.groupby("product_id"):
        ax.plot(g["ts"], g["avg_price"], label=product)

    ax.set_title("Hourly Average Price")
    ax.set_xlabel("Time")
    ax.set_ylabel("USD")
    ax.legend()
    fig.autofmt_xdate()

    if output_path is not None:
        fig.savefig(output_path, bbox_inches="tight")
        plt.close(fig)
    else:
        plt.show()
