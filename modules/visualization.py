import pandas as pd
import plotly.graph_objects as go


def create_numeric_histogram(df, column):

    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError(f"Column '{column}' must be numeric.")

    fig = go.Figure(
        data=[
            go.Histogram(
                x=df[column].dropna(),
                name=column
            )
        ]
    )

    fig.update_layout(
        title=f"Distribution of {column}",
        xaxis_title=column,
        yaxis_title="Frequency"
    )

    return fig


def create_categorical_bar_chart(df, column):

    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found.")

    value_counts = df[column].dropna().value_counts()

    fig = go.Figure(
        data=[
            go.Bar(
                x=value_counts.index.astype(str),
                y=value_counts.values,
                name=column
            )
        ]
    )

    fig.update_layout(
        title=f"Distribution of {column}",
        xaxis_title=column,
        yaxis_title="Count"
    )

    return fig


def create_correlation_heatmap(df):

    numeric_df = df.select_dtypes(include="number")

    correlation_matrix = numeric_df.corr()

    fig = go.Figure(
        data=[
            go.Heatmap(
                z=correlation_matrix.values,
                x=correlation_matrix.columns,
                y=correlation_matrix.columns,
                colorscale="RdBu",
                zmin=-1,
                zmax=1
            )
        ]
    )

    fig.update_layout(
        title="Correlation Heatmap"
    )

    return fig


def create_outlier_box_plot(df, column):

    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found.")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError(f"Column '{column}' must be numeric.")

    fig = go.Figure(
        data=[
            go.Box(
                y=df[column].dropna(),
                name=column,
                boxpoints="outliers"
            )
        ]
    )

    fig.update_layout(
        title=f"Outlier Detection: {column}",
        yaxis_title=column
    )

    return fig