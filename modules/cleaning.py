import pandas as pd


def apply_approved_cleaning(df, approved_recommendations):

    # Create a copy so the original dataset remains unchanged
    cleaned_df = df.copy(deep=True)

    for recommendation in approved_recommendations:

        column = recommendation["column"]
        action = recommendation["action"]

        # Median imputation for numeric columns
        if action == "median_imputation":

            if column not in cleaned_df.columns:
                raise ValueError(f"Column not found: {column}")

            if not pd.api.types.is_numeric_dtype(cleaned_df[column]):
                raise ValueError(
                    f"Median imputation requires a numeric column: {column}"
                )

            median_value = cleaned_df[column].median()

            cleaned_df[column] = cleaned_df[column].fillna(
                median_value
            )

        # Mode imputation for categorical columns
        elif action == "mode_imputation":

            if column not in cleaned_df.columns:
                raise ValueError(f"Column not found: {column}")

            mode_values = cleaned_df[column].mode()

            if not mode_values.empty:
                cleaned_df[column] = cleaned_df[column].fillna(
                    mode_values.iloc[0]
                )

        # Remove duplicate rows
        elif action == "remove_duplicates":

            cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)

        else:

            raise ValueError(f"Unsupported cleaning action: {action}")

    return cleaned_df