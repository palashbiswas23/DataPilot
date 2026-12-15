import pandas as pd

from modules.analytics import generate_insights
from modules.analytics import analyze_outliers
from modules.analytics import analyze_correlations
from modules.analytics import analyze_numeric_columns
from modules.analytics import analyze_categorical_columns


def test_numeric_column_statistics():

    df = pd.DataFrame({
        "sales": [100, 200, 300, 400, 500]
    })

    result = analyze_numeric_columns(df)

    assert result["sales"]["mean"] == 300
    assert result["sales"]["median"] == 300
    assert result["sales"]["minimum"] == 100
    assert result["sales"]["maximum"] == 500


def test_multiple_numeric_columns():

    df = pd.DataFrame({
        "sales": [100, 200, 300],
        "quantity": [2, 4, 6]
    })

    result = analyze_numeric_columns(df)

    assert "sales" in result
    assert "quantity" in result


def test_dataset_without_numeric_columns():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Kolkata"]
    })

    result = analyze_numeric_columns(df)

    assert result == {}


def test_original_dataset_remains_unchanged():

    df = pd.DataFrame({
        "sales": [100, 200, 300]
    })

    original_df = df.copy(deep=True)

    analyze_numeric_columns(df)

    pd.testing.assert_frame_equal(df, original_df)


def test_categorical_column_analysis():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Pune", "Kolkata", "Pune"]
    })

    result = analyze_categorical_columns(df)

    assert result["city"]["unique_count"] == 3
    assert result["city"]["most_frequent"] == "Pune"
    assert result["city"]["most_frequent_count"] == 3


def test_multiple_categorical_columns():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Pune"],
        "department": ["IT", "HR", "IT"]
    })

    result = analyze_categorical_columns(df)

    assert "city" in result
    assert "department" in result


def test_dataset_without_categorical_columns():

    df = pd.DataFrame({
        "sales": [100, 200, 300]
    })

    result = analyze_categorical_columns(df)

    assert result == {}


def test_categorical_analysis_does_not_modify_original_dataset():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Pune"]
    })

    original_df = df.copy(deep=True)

    analyze_categorical_columns(df)

    pd.testing.assert_frame_equal(df, original_df)


def test_correlation_between_numeric_columns():

    df = pd.DataFrame({
        "advertising": [100, 200, 300, 400],
        "sales": [200, 400, 600, 800],
        "profit": [400, 300, 200, 100]
    })

    result = analyze_correlations(df)

    assert result.loc["advertising", "sales"] == 1.0
    assert result.loc["advertising", "profit"] == -1.0


def test_correlation_without_numeric_columns():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Kolkata"],
        "department": ["IT", "HR", "Finance"]
    })

    result = analyze_correlations(df)

    assert result.empty


def test_correlation_with_single_numeric_column():

    df = pd.DataFrame({
        "sales": [100, 200, 300]
    })

    result = analyze_correlations(df)

    assert result.loc["sales", "sales"] == 1.0


def test_correlation_does_not_modify_original_dataset():

    df = pd.DataFrame({
        "sales": [100, 200, 300],
        "profit": [50, 100, 150]
    })

    original_df = df.copy(deep=True)

    analyze_correlations(df)

    pd.testing.assert_frame_equal(df, original_df)


def test_detect_outliers_using_iqr():

    df = pd.DataFrame({
        "sales": [10, 12, 13, 14, 15, 16, 1000]
    })

    result = analyze_outliers(df)

    assert result["sales"]["outlier_count"] == 1
    assert result["sales"]["outlier_values"] == [1000]


def test_dataset_without_outliers():

    df = pd.DataFrame({
        "sales": [10, 12, 13, 14, 15, 16, 18]
    })

    result = analyze_outliers(df)

    assert result["sales"]["outlier_count"] == 0
    assert result["sales"]["outlier_values"] == []


def test_dataset_without_numeric_columns():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Kolkata"]
    })

    result = analyze_outliers(df)

    assert result == {}


def test_detect_outliers_using_iqr():

    df = pd.DataFrame({
        "sales": [10, 12, 13, 14, 15, 16, 1000]
    })

    result = analyze_outliers(df)

    assert result["sales"]["outlier_count"] == 1
    assert result["sales"]["outlier_values"] == [1000]


def test_dataset_without_outliers():

    df = pd.DataFrame({
        "sales": [10, 12, 13, 14, 15, 16, 18]
    })

    result = analyze_outliers(df)

    assert result["sales"]["outlier_count"] == 0
    assert result["sales"]["outlier_values"] == []


def test_outlier_analysis_without_numeric_columns():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Kolkata"]
    })

    result = analyze_outliers(df)

    assert result == {}


def test_outlier_analysis_does_not_modify_original_dataset():

    df = pd.DataFrame({
        "sales": [10, 12, 13, 14, 15, 16, 1000]
    })

    original_df = df.copy(deep=True)

    analyze_outliers(df)

    pd.testing.assert_frame_equal(df, original_df)

def test_generate_numeric_insights():

    df = pd.DataFrame({
        "sales": [100, 200, 300, 400, 500]
    })

    result = generate_insights(df)

    assert any("sales" in insight.lower() for insight in result)
    assert any("300" in insight for insight in result)


def test_generate_categorical_insights():

    df = pd.DataFrame({
        "city": ["Pune", "Mumbai", "Pune", "Kolkata", "Pune"]
    })

    result = generate_insights(df)

    assert any("Pune" in insight for insight in result)


def test_generate_insights_without_data():

    df = pd.DataFrame()

    result = generate_insights(df)

    assert result == []


def test_insight_generation_does_not_modify_original_dataset():

    df = pd.DataFrame({
        "sales": [100, 200, 300],
        "city": ["Pune", "Mumbai", "Pune"]
    })

    original_df = df.copy(deep=True)

    generate_insights(df)

    pd.testing.assert_frame_equal(df, original_df)