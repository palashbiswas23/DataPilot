import pandas as pd

from modules.recommendations import generate_recommendations

def test_recommends_median_for_numeric_missing_values():

    df = pd.DataFrame({
        "age": [20, 25, None, 30],
        "salary": [20000, 30000, 40000, 50000]
    })

    result = generate_recommendations(df)

    assert any(
        recommendation["column"] == "age"
        and recommendation["action"] == "median_imputation"
        for recommendation in result
    )


def test_recommends_mode_for_categorical_missing_values():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", None, "Pune"]
    })

    result = generate_recommendations(df)

    assert any(
        recommendation["column"] == "city"
        and recommendation["action"] == "mode_imputation"
        for recommendation in result
    )


def test_recommends_duplicate_removal():

    df = pd.DataFrame({
        "name": ["A", "B", "A"],
        "age": [20, 25, 20]
    })

    result = generate_recommendations(df)

    assert any(
        recommendation["action"] == "remove_duplicates"
        for recommendation in result
    )


def test_does_not_modify_original_dataset():

    df = pd.DataFrame({
        "age": [20, None, 30],
        "city": ["Pune", "Mumbai", None]
    })

    original_df = df.copy(deep=True)

    generate_recommendations(df)

    pd.testing.assert_frame_equal(df, original_df)