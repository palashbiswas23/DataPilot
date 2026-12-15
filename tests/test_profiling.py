import pandas as pd

from modules.profiling import profile_dataset


def test_basic_dataset_profile():

    df = pd.DataFrame({
        "Name": ["Rahul", "Amit", "Priya"],
        "Salary": [35000, 42000, 50000]
    })

    result = profile_dataset(df)

    assert result["row_count"] == 3
    assert result["column_count"] == 2
    assert result["duplicate_rows"] == 0


def test_missing_values_detection():

    df = pd.DataFrame({
        "Name": ["Rahul", None, "Priya", None],
        "Salary": [35000, 42000, None, None]
    })

    result = profile_dataset(df)

    assert result["columns"]["Name"]["missing_count"] == 2
    assert result["columns"]["Salary"]["missing_count"] == 2

    assert result["columns"]["Name"]["missing_percentage"] == 50.0


def test_duplicate_rows_detection():

    df = pd.DataFrame({
        "Name": ["Rahul", "Amit", "Amit"],
        "Salary": [35000, 42000, 42000]
    })

    result = profile_dataset(df)

    assert result["duplicate_rows"] == 1


def test_unique_values_detection():

    df = pd.DataFrame({
        "Department": ["HR", "IT", "HR", "Finance"]
    })

    result = profile_dataset(df)

    assert result["columns"]["Department"]["unique_count"] == 3


def test_original_dataset_remains_unchanged():

    df = pd.DataFrame({
        "Name": ["Rahul", None],
        "Salary": [35000, 42000]
    })

    original = df.copy(deep=True)

    profile_dataset(df)

    pd.testing.assert_frame_equal(df, original)