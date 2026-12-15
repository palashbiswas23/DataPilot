import pandas as pd


def profile_dataset(df):

    # Basic dataset information
    row_count = df.shape[0]
    column_count = df.shape[1]

    # Count duplicate rows
    duplicate_rows = int(df.duplicated().sum())

    # Store column-level information
    columns = {}

    for column in df.columns:

        missing_count = int(df[column].isnull().sum())

        missing_percentage = round(
            (missing_count / row_count) * 100, 2
        ) if row_count > 0 else 0.0

        unique_count = int(df[column].nunique())

        data_type = str(df[column].dtype)

        columns[column] = {
            "data_type": data_type,
            "missing_count": missing_count,
            "missing_percentage": missing_percentage,
            "unique_count": unique_count
        }

    # Final profiling report
    result = {
        "row_count": row_count,
        "column_count": column_count,
        "duplicate_rows": duplicate_rows,
        "columns": columns
    }

    return result