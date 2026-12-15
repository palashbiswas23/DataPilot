import pandas as pd
import sys
from pathlib import Path
from io import BytesIO
from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from modules.reports import (  # pyright: ignore[reportMissingImports]
    generate_pdf_report,
    generate_excel_report
)


def test_generate_pdf_report():
    df = pd.DataFrame({
        "price": [100, 200, 300],
        "category": ["A", "B", "A"]
    })

    pdf = generate_pdf_report(df)

    assert isinstance(pdf, bytes)
    assert pdf.startswith(b"%PDF")


def test_generate_excel_report():
    df = pd.DataFrame({
        "price": [100, 200, 300],
        "category": ["A", "B", "A"]
    })

    excel = generate_excel_report(df)

    assert isinstance(excel, bytes)
    assert excel.startswith(b"PK")


def test_excel_report_contains_all_analysis_sheets():
    df = pd.DataFrame({
        "price": [100, 200, 300, 400, 500],
        "quantity": [1, 2, 3, 4, 5],
        "category": ["A", "B", "A", "C", "B"]
    })

    excel = generate_excel_report(df)

    workbook = load_workbook(BytesIO(excel))

    expected_sheets = [
        "Overview",
        "Column Analysis",
        "Numeric Analysis",
        "Categorical Analysis",
        "Correlations",
        "Outliers",
        "Business Insights",
        "Cleaning Actions",
        "Data Preview"
    ]

    for sheet in expected_sheets:
        assert sheet in workbook.sheetnames

def test_pdf_report_contains_all_analysis_sections():

    df = pd.DataFrame({
        "price": [100, 200, 300, 400, 500],
        "quantity": [1, 2, 3, 4, 5],
        "category": ["A", "B", "A", "C", "B"]
    })

    pdf = generate_pdf_report(df)

    expected_sections = [
        b"Dataset Overview",
        b"Column Analysis",
        b"Numerical Statistics",
        b"Categorical Analysis",
        b"Correlations",
        b"Outlier Analysis",
        b"Business Insights",
        b"Cleaning Actions"
    ]

    for section in expected_sections:
        assert section in pdf