import pandas as pd

from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from modules.analytics import (
    analyze_numeric_columns,
    analyze_categorical_columns,
    analyze_correlations,
    analyze_outliers,
    generate_insights
)
from openpyxl.styles import Font, PatternFill

def generate_pdf_report(df, cleaning_actions=None):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        pageCompression=0
    )

    styles = getSampleStyleSheet()
    elements = []

    # Report Title
    elements.append(
        Paragraph("DataPilot - Data Analysis Report", styles["Title"])
    )
    elements.append(Spacer(1, 20))

    def add_section(title, data, headers):

        elements.append(
            Paragraph(title, styles["Heading2"])
        )
        elements.append(Spacer(1, 8))

        if not data:
            data = [["No data available"]]
        else:
            data = [headers] + data

        table = Table(data, repeatRows=1)

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365D")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 6)
        ]))

        elements.append(table)
        elements.append(Spacer(1, 15))

    # 1. Dataset Overview
    overview_data = [
        ["Total Rows", str(len(df))],
        ["Total Columns", str(len(df.columns))],
        ["Duplicate Rows", str(int(df.duplicated().sum()))],
        ["Missing Values", str(int(df.isnull().sum().sum()))]
    ]

    add_section(
        "Dataset Overview",
        overview_data,
        ["Metric", "Value"]
    )

    # 2. Column Analysis
    column_data = []

    for column in df.columns:
        column_data.append([
            str(column),
            str(df[column].dtype),
            str(int(df[column].isnull().sum())),
            str(int(df[column].nunique()))
        ])

    add_section(
        "Column Analysis",
        column_data,
        ["Column", "Data Type", "Missing Values", "Unique Values"]
    )

    # 3. Numerical Statistics
    numeric_results = analyze_numeric_columns(df)
    numeric_data = []

    for column, details in numeric_results.items():
      numeric_data.append([
    str(column),
    str(details["mean"]),
    str(details["median"]),
    str(details["minimum"]),
    str(details["maximum"]),
    str(details["standard_deviation"])
])

    add_section(
        "Numerical Statistics",
        numeric_data,
        ["Column", "Mean", "Median", "Minimum", "Maximum", "Std Dev"]
    )

    # 4. Categorical Analysis
    categorical_results = analyze_categorical_columns(df)
    categorical_data = []

    for column, details in categorical_results.items():
        categorical_data.append([
            str(column),
            str(details["unique_count"]),
            str(details["most_frequent"]),
            str(details["most_frequent_count"])
        ])

    add_section(
        "Categorical Analysis",
        categorical_data,
        ["Column", "Unique Values", "Most Frequent", "Frequency"]
    )

    # 5. Correlations
    correlation_df = analyze_correlations(df)

    correlation_data = []

    if not correlation_df.empty:
        correlation_data.append(
            ["Column"] + [str(col) for col in correlation_df.columns]
        )

        for index, row in correlation_df.iterrows():
            correlation_data.append(
                [str(index)] + [str(round(value, 3)) for value in row]
            )

        # Remove the extra header row because add_section adds one.
        correlation_headers = correlation_data.pop(0)
    else:
        correlation_headers = ["Correlation"]
        correlation_data = []

    add_section(
        "Correlations",
        correlation_data,
        correlation_headers
    )

    # 6. Outlier Analysis
    outlier_results = analyze_outliers(df)
    outlier_data = []

    for column, details in outlier_results.items():
        outlier_data.append([
            str(column),
            str(details["outlier_count"]),
            str(details["lower_limit"]),
            str(details["upper_limit"]),
            str(details["outlier_values"])
        ])

    add_section(
        "Outlier Analysis",
        outlier_data,
        ["Column", "Outlier Count", "Lower Limit", "Upper Limit", "Values"]
    )

    # 7. Business Insights
    insights = generate_insights(df)

    insight_data = [[str(insight)] for insight in insights]

    add_section(
        "Business Insights",
        insight_data,
        ["Insights"]
    )

    # 8. Cleaning Actions
    if cleaning_actions is None:
        cleaning_data = []
    elif isinstance(cleaning_actions, pd.DataFrame):
        cleaning_data = cleaning_actions.fillna("").astype(str).values.tolist()
    elif isinstance(cleaning_actions, dict):
        cleaning_data = [
            [str(action), str(details)]
            for action, details in cleaning_actions.items()
        ]
    else:
        cleaning_data = [[str(action)] for action in cleaning_actions]

    if isinstance(cleaning_actions, pd.DataFrame) and not cleaning_actions.empty:
        cleaning_headers = [str(col) for col in cleaning_actions.columns]
    elif isinstance(cleaning_actions, dict):
        cleaning_headers = ["Action", "Details"]
    else:
        cleaning_headers = ["Action"]

    add_section(
        "Cleaning Actions",
        cleaning_data,
        cleaning_headers
    )

    document.build(elements)

    return buffer.getvalue()

def generate_excel_report(df, cleaning_actions=None):

    buffer = BytesIO()

    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:

        # 1. Dataset Overview
        overview = pd.DataFrame({
            "Metric": [
                "Total Rows",
                "Total Columns",
                "Duplicate Rows",
                "Missing Values"
            ],
            "Value": [
                len(df),
                len(df.columns),
                int(df.duplicated().sum()),
                int(df.isnull().sum().sum())
            ]
        })

        overview.to_excel(writer, sheet_name="Overview", index=False)

        # 2. Column Analysis
        column_info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": [str(df[col].dtype) for col in df.columns],
            "Missing Values": [
                int(df[col].isnull().sum()) for col in df.columns
            ],
            "Unique Values": [
                int(df[col].nunique()) for col in df.columns
            ]
        })

        column_info.to_excel(
            writer,
            sheet_name="Column Analysis",
            index=False
        )

        # 3. Numeric Analysis
        numeric_results = analyze_numeric_columns(df)
        numeric_df = pd.DataFrame.from_dict(
            numeric_results,
            orient="index"
        )
        numeric_df.index.name = "Column"

        numeric_df.to_excel(writer, sheet_name="Numeric Analysis")

        # 4. Categorical Analysis
        categorical_results = analyze_categorical_columns(df)

        categorical_summary = {
            column: {
                "Unique Values": details["unique_count"],
                "Most Frequent": details["most_frequent"],
                "Frequency": details["most_frequent_count"]
            }
            for column, details in categorical_results.items()
        }

        categorical_df = pd.DataFrame.from_dict(
            categorical_summary,
            orient="index"
        )
        categorical_df.index.name = "Column"

        categorical_df.to_excel(
            writer,
            sheet_name="Categorical Analysis"
        )

        # 5. Correlations
        correlation_df = analyze_correlations(df)

        correlation_df.to_excel(
            writer,
            sheet_name="Correlations"
        )

        # 6. Outlier Analysis
        outlier_results = analyze_outliers(df)

        outlier_summary = {
            column: {
                "Outlier Count": details["outlier_count"],
                "Outlier Values": str(details["outlier_values"]),
                "Lower Limit": details["lower_limit"],
                "Upper Limit": details["upper_limit"]
            }
            for column, details in outlier_results.items()
        }

        outlier_df = pd.DataFrame.from_dict(
            outlier_summary,
            orient="index"
        )
        outlier_df.index.name = "Column"

        outlier_df.to_excel(writer, sheet_name="Outliers")

        # 7. Business Insights
        insights = generate_insights(df)

        insights_df = pd.DataFrame({
            "Business Insights": insights
        })

        insights_df.to_excel(
            writer,
            sheet_name="Business Insights",
            index=False
        )

        # 8. Cleaning Actions
        if isinstance(cleaning_actions, pd.DataFrame):
            cleaning_df = cleaning_actions.copy()

        elif isinstance(cleaning_actions, dict):
            cleaning_df = pd.DataFrame(
                list(cleaning_actions.items()),
                columns=["Action", "Details"]
            )

        elif cleaning_actions is None:
            cleaning_df = pd.DataFrame(columns=["Action"])

        else:
            cleaning_df = pd.DataFrame({
                "Action": [str(action) for action in cleaning_actions]
            })

        cleaning_df.to_excel(
            writer,
            sheet_name="Cleaning Actions",
            index=False
        )

        # 9. Data Preview
        df.head(1000).to_excel(
            writer,
            sheet_name="Data Preview",
            index=False
        )

        # Excel Formatting
        for worksheet in writer.book.worksheets:

            worksheet.freeze_panes = "A2"

            for cell in worksheet[1]:
                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    start_color="17365D",
                    end_color="17365D",
                    fill_type="solid"
                )

            for column_cells in worksheet.columns:

                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column_cells
                )

                worksheet.column_dimensions[
                    column_cells[0].column_letter
                ].width = min(max_length + 2, 40)

    return buffer.getvalue()
