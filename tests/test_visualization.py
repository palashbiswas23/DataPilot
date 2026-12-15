import pandas as pd
import plotly.graph_objects as go

from modules.visualization import (
    create_numeric_histogram,
    create_categorical_bar_chart,
    create_correlation_heatmap,
    create_outlier_box_plot
)


def test_numeric_histogram():
    df = pd.DataFrame({
        "price": [100, 200, 300, 400, 500]
    })

    fig = create_numeric_histogram(df, "price")

    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 1


def test_categorical_bar_chart():
    df = pd.DataFrame({
        "category": ["A", "B", "A", "C", "B", "A"]
    })

    fig = create_categorical_bar_chart(df, "category")

    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 1


def test_correlation_heatmap():
    df = pd.DataFrame({
        "price": [100, 200, 300, 400],
        "quantity": [1, 2, 3, 4]
    })

    fig = create_correlation_heatmap(df)

    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 1


def test_outlier_box_plot():
    df = pd.DataFrame({
        "price": [100, 110, 120, 130, 1000]
    })

    fig = create_outlier_box_plot(df, "price")

    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 1