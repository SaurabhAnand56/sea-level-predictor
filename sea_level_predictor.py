import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot(csv_path=None):
    """Read sea level data from CSV and draw regression predictions."""
    if csv_path is None:
        csv_path = os.path.join(os.path.dirname(__file__), "dataset", "epa-sea-level.csv")

    df = pd.read_csv(csv_path)

    x = df["Year"]
    y = df["CSIRO Adjusted Sea Level"]

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(x, y, color="blue", s=20, label="Actual data")

    # First line of best fit: all data up to 2050
    slope1, intercept1, r_value1, p_value1, std_err1 = linregress(x, y)
    x_pred_all = np.arange(x.min(), 2051)
    y_pred_all = intercept1 + slope1 * x_pred_all
    ax.plot(x_pred_all, y_pred_all, "r", label="Best fit (all years)")

    # Second line of best fit: data from year 2000 to 2050
    recent = df[df["Year"] >= 2000]
    slope2, intercept2, r_value2, p_value2, std_err2 = linregress(recent["Year"], recent["CSIRO Adjusted Sea Level"])
    x_pred_recent = np.arange(2000, 2051)
    y_pred_recent = intercept2 + slope2 * x_pred_recent
    ax.plot(x_pred_recent, y_pred_recent, "green", label="Best fit (2000 onwards)")

    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")
    ax.legend()
    ax.grid(True, alpha=0.3)

    fig.tight_layout()

    # Save default figure for human inspection
    fig_path = os.path.join(os.path.dirname(__file__), "sea_level_plot.png")
    fig.savefig(fig_path)

    return fig
