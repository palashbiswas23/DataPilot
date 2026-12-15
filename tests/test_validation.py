import pandas as pd

from modules.validation import validate_dataset


def test_validation_detects_missing_values():

    df = pd.DataFrame({
        "name": ["A", "B", None],
        "age": [20, None, 25]
    })

    result = validate_dataset(df)

    assert result["missing_values"]["name"] == 1
    assert result["missing_values"]["age"] == 1


def test_validation_detects_duplicate_rows():

    df = pd.DataFrame({
        "name": ["A", "B", "A"],
        "age": [20, 25, 20]
    })

    result = validate_dataset(df)

    assert result["duplicate_rows"] == 1


def test_validation_does_not_modify_original_data():

    df = pd.DataFrame({
        "name": ["A", "B", None],
        "age": [20, None, 25]
    })

    original_df = df.copy(deep=True)

    validate_dataset(df)

    pd.testing.assert_frame_equal(df, original_df)