import pandas as pd


def analyze_numeric_columns(df):

    results = {}

    # Identify numerical columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        results[column] = {

            "mean": float(df[column].mean()),

            "median": float(df[column].median()),

            "minimum": float(df[column].min()),

            "maximum": float(df[column].max()),

            "standard_deviation": float(df[column].std())

        }

    return results

def analyze_categorical_columns(df):

    results = {}

    # Identify categorical columns
    categorical_columns = df.select_dtypes(
        include=["object", "str", "category", "bool"]
    ).columns

    for column in categorical_columns:

        value_counts = df[column].value_counts()

        if value_counts.empty:
            continue

        results[column] = {

            "unique_count": int(df[column].nunique()),

            "most_frequent": value_counts.index[0],

            "most_frequent_count": int(value_counts.iloc[0]),

            "frequency_distribution": value_counts.to_dict()

        }

    return results

def analyze_correlations(df):

    # Identify numerical columns
    numeric_columns = df.select_dtypes(
        include="number"
    )

    # Return correlation matrix
    if numeric_columns.empty or numeric_columns.shape[1] == 0:
        return pd.DataFrame()

    return numeric_columns.corr()

def analyze_outliers(df):

    results = {}

    # Identify numerical columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        # Calculate quartiles
        q1 = df[column].quantile(0.25)
        q3 = df[column].quantile(0.75)

        # Calculate interquartile range
        iqr = q3 - q1

        # Calculate acceptable boundaries
        lower_limit = q1 - (1.5 * iqr)
        upper_limit = q3 + (1.5 * iqr)

        # Identify outliers
        outliers = df[column][
            (df[column] < lower_limit) |
            (df[column] > upper_limit)
        ]

        results[column] = {

            "outlier_count": int(len(outliers)),

            "outlier_values": outliers.tolist(),

            "lower_limit": float(lower_limit),

            "upper_limit": float(upper_limit)

        }

    return results


def generate_insights(df):

    insights = []

    # Handle empty datasets
    if df.empty:
        return insights

    # Generate numerical insights
    numeric_results = analyze_numeric_columns(df)

    for column, statistics in numeric_results.items():

        mean_value = round(statistics["mean"], 2)

        insights.append(
            f"Average {column} is {mean_value}."
        )

    # Generate categorical insights
    categorical_results = analyze_categorical_columns(df)

    for column, statistics in categorical_results.items():

        most_frequent = statistics["most_frequent"]

        insights.append(
            f"The most frequent value in {column} is {most_frequent}."
        )

    return insights