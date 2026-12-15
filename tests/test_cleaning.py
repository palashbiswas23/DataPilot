import pandas as pd

from modules.cleaning import apply_approved_cleaning


def test_apply_median_imputation():

    df = pd.DataFrame({
        "age": [20, 30, None, 40]
    })

    approved = [
        {
            "column": "age",
            "action": "median_imputation"
        }
    ]

    result = apply_approved_cleaning(df, approved)

    assert result["age"].isnull().sum() == 0
    assert result["age"].iloc[2] == 30


def test_apply_mode_imputation():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", None, "Pune"]
    })

    approved = [
        {
            "column": "city",
            "action": "mode_imputation"
        }
    ]

    result = apply_approved_cleaning(df, approved)

    assert result["city"].isnull().sum() == 0
    assert result["city"].iloc[2] == "Pune"


def test_remove_duplicate_rows():

    df = pd.DataFrame({
        "name": ["A", "B", "A"],
        "age": [20, 25, 20]
    })

    approved = [
        {
            "column": "All Columns",
            "action": "remove_duplicates"
        }
    ]

    result = apply_approved_cleaning(df, approved)

    assert len(result) == 2


def test_original_dataset_remains_unchanged():

    df = pd.DataFrame({
        "age": [20, None, 30]
    })

    original_df = df.copy(deep=True)

    approved = [
        {
            "column": "age",
            "action": "median_imputation"
        }
    ]

    apply_approved_cleaning(df, approved)

    pd.testing.assert_frame_equal(df, original_df)


def test_unapproved_recommendations_are_not_applied():

    df = pd.DataFrame({
        "age": [20, None, 30]
    })

    result = apply_approved_cleaning(df, [])

    assert result["age"].isnull().sum() == 1