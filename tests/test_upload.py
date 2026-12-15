import pytest
import pandas as pd
from io import BytesIO
from types import SimpleNamespace

from modules.upload import load_dataset


def test_valid_csv_upload():

    file = SimpleNamespace(
        name="sales.csv",
        getvalue=lambda: b"Name,Sales\nA,100\nB,200"
    )

    df = load_dataset(file)

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (2, 2)


def test_valid_excel_upload():

    buffer = BytesIO()

    original_df = pd.DataFrame({
        "Name": ["A", "B"],
        "Sales": [100, 200]
    })

    original_df.to_excel(buffer, index=False)

    file = SimpleNamespace(
        name="sales.xlsx",
        getvalue=lambda: buffer.getvalue()
    )

    df = load_dataset(file)

    assert isinstance(df, pd.DataFrame)
    assert df.shape == (2, 2)


def test_unsupported_file():

    file = SimpleNamespace(
        name="document.pdf",
        getvalue=lambda: b"Some content"
    )

    with pytest.raises(ValueError):
        load_dataset(file)


def test_empty_file():

    file = SimpleNamespace(
        name="empty.csv",
        getvalue=lambda: b""
    )

    with pytest.raises(ValueError):
        load_dataset(file)


def test_corrupted_excel():

    file = SimpleNamespace(
        name="corrupted.xlsx",
        getvalue=lambda: b"This is not an Excel file"
    )

    with pytest.raises(ValueError):
        load_dataset(file)