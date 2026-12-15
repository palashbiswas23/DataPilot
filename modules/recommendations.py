import pandas as pd


def generate_recommendations(df):

    recommendations = []

    # Check missing values
    for column in df.columns:

        missing_count = int(df[column].isnull().sum())

        if missing_count > 0:

            # Numeric columns
            if pd.api.types.is_numeric_dtype(df[column]):

                recommendations.append({
                    "column": column,
                    "issue": "Missing values",
                    "action": "median_imputation",
                    "reason": "Median imputation is suitable for numeric data."
                })

            # Categorical columns
            else:

                recommendations.append({
                    "column": column,
                    "issue": "Missing values",
                    "action": "mode_imputation",
                    "reason": "Mode imputation is suitable for categorical data."
                })

    # Check duplicate rows
    duplicate_count = int(df.duplicated().sum())

    if duplicate_count > 0:

        recommendations.append({
            "column": "All Columns",
            "issue": "Duplicate rows",
            "action": "remove_duplicates",
            "reason": "Removing duplicate records can improve data quality."
        })

    return recommendations