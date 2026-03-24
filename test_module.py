import os
import matplotlib
from sea_level_predictor import draw_plot


def test_draw_plot_returns_figure():
    fig = draw_plot()
    assert isinstance(fig, matplotlib.figure.Figure)


def test_plot_contains_two_regression_lines():
    fig = draw_plot()
    ax = fig.get_axes()[0]
    # Expected: two regression lines should exist (not counting scatter points)
    lines = ax.get_lines()
    assert len(lines) == 2

    x_data = lines[0].get_xdata()
    assert x_data[0] <= 1880
    assert x_data[-1] == 2050


def test_plot_labels():
    fig = draw_plot()
    ax = fig.get_axes()[0]
    assert ax.get_xlabel() == "Year"
    assert ax.get_ylabel() == "Sea Level (inches)"
    assert "Rise in Sea Level" in ax.get_title()
