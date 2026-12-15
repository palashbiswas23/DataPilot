import pandas as pd


def validate_dataset(df):

    # Detect missing values in each column
    missing_values = {}

    for column in df.columns:

        missing_values[column] = int(
            df[column].isnull().sum()
        )

    # Detect duplicate rows
    duplicate_rows = int(df.duplicated().sum())

    # Final validation report
    result = {
        "missing_values": missing_values,
        "duplicate_rows": duplicate_rows
    }

    return result