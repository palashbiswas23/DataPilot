
import streamlit as st
import hashlib
import pandas as pd

from io import BytesIO

from modules.upload import load_dataset
from modules.profiling import profile_dataset
from modules.recommendations import generate_recommendations
from modules.cleaning import apply_approved_cleaning

from modules.analytics import (
    analyze_numeric_columns,
    analyze_categorical_columns,
    analyze_correlations,
    analyze_outliers,
    generate_insights
)

from modules.visualization import (
    create_numeric_histogram,
    create_categorical_bar_chart,
    create_correlation_heatmap,
    create_outlier_box_plot
)

from modules.reports import (
    generate_pdf_report,
    generate_excel_report
)


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="DataPilot",
    page_icon="📊",
    layout="wide"
)


# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown(
    """
    <h1 style="font-size: 42px; margin-bottom: 0;">
        📊 DataPilot
    </h1>

    <p style="font-size: 19px; color: #808495;">
        Intelligent Data Cleaning & Analytics Platform
    </p>

    <p style="font-size: 15px;">
        Transform raw data into meaningful insights through
        automated profiling, intelligent cleaning, analytics,
        visualization and reporting.
    </p>
    """,
    unsafe_allow_html=True
)
st.divider()


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.title("🚀 DataPilot")

    st.caption("Intelligent Analytics Platform")

    st.divider()

    st.subheader("Navigation")

    selected_section = st.radio(
        "Go to",
        [
            "Dashboard",
            "Data Profiling",
            "Data Cleaning",
            "Analytics",
            "Visualizations",
            "Reports"
        ]
    )

    st.divider()

    st.caption("Supported Formats")

    st.write("📄 CSV")
    st.write("📊 Excel")

    st.divider()

    st.caption("DataPilot | Version 1.0")


# =====================================================
# DATASET UPLOAD
# =====================================================

uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx", "xls"]
)


if uploaded_file is not None:

    try:

        # ---------------------------------------------
        # IDENTIFY UPLOADED DATASET
        # ---------------------------------------------

        file_signature = hashlib.sha256(
            uploaded_file.getvalue()
        ).hexdigest()

        # Reset previous cleaning results when file changes

        if st.session_state.get("file_signature") != file_signature:

            st.session_state["file_signature"] = file_signature

            st.session_state.pop("cleaned_dataset", None)

            st.session_state.pop("approved_recommendations", None)

        # Load original dataset

        df = load_dataset(uploaded_file)

        # Use cleaned dataset for analytics if available

        analysis_df = st.session_state.get(
            "cleaned_dataset",
            df
        )

        st.success("Dataset uploaded successfully!")


        # =================================================
        # 1. DASHBOARD
        # =================================================

        if selected_section == "Dashboard":

            result = profile_dataset(df)

            st.header("📊 Dataset Overview")

            # Calculate KPIs

            total_rows = result["row_count"]

            total_columns = result["column_count"]

            duplicate_rows = result["duplicate_rows"]

            total_missing_values = sum(
                details["missing_count"]
                for details in result["columns"].values()
            )

            total_cells = total_rows * total_columns

            data_completeness = (
                ((total_cells - total_missing_values) / total_cells) * 100
                if total_cells > 0
                else 100
            )

            # Display KPI Cards

            col1, col2, col3, col4, col5 = st.columns(5)

            col1.metric(
                "Total Rows",
                f"{total_rows:,}"
            )

            col2.metric(
                "Total Columns",
                f"{total_columns:,}"
            )

            col3.metric(
                "Duplicate Rows",
                f"{duplicate_rows:,}"
            )

            col4.metric(
                "Missing Values",
                f"{total_missing_values:,}"
            )

            col5.metric(
                "Data Completeness",
                f"{data_completeness:.2f}%"
            )

            st.divider()

            # Dataset Preview

            st.header("Dataset Preview")

            st.dataframe(
                df.head(10),
                use_container_width=True
            )


        # =================================================
        # 2. DATA PROFILING
        # =================================================

        elif selected_section == "Data Profiling":

            result = profile_dataset(df)

            st.header("🔍 Column-wise Data Profiling")

            st.write(
                "Explore data types, missing values, "
                "missing percentages and unique values."
            )

            for column, details in result["columns"].items():

                with st.expander(f"📌 {column}"):

                    st.write(
                        f"Data Type: {details['data_type']}"
                    )

                    st.write(
                        f"Missing Values: {details['missing_count']}"
                    )

                    st.write(
                        f"Missing Percentage: "
                        f"{details['missing_percentage']}%"
                    )

                    st.write(
                        f"Unique Values: {details['unique_count']}"
                    )


        # =================================================
        # 3. DATA CLEANING
        # =================================================

        elif selected_section == "Data Cleaning":

            st.header("🧹 Intelligent Cleaning Recommendations")

            recommendations = generate_recommendations(df)

            if recommendations:

                st.write(
                    "Review the suggested cleaning actions "
                    "and approve only the actions you want to apply."
                )

                approved_recommendations = []

                with st.form("cleaning_approval_form"):

                    for index, recommendation in enumerate(recommendations):

                        st.subheader(
                            f"Issue {index + 1}: "
                            f"{recommendation['issue']}"
                        )

                        st.write(
                            f"Column: {recommendation['column']}"
                        )

                        st.write(
                            f"Suggested Action: "
                            f"{recommendation['action']}"
                        )

                        st.write(
                            f"Reason: {recommendation['reason']}"
                        )

                        approved = st.checkbox(
                            "Approve this cleaning action",
                            key=f"recommendation_{file_signature}_{index}"
                        )

                        if approved:

                            approved_recommendations.append(
                                recommendation
                            )

                        st.divider()

                    submitted = st.form_submit_button(
                        "Confirm Approved Actions"
                    )

                    if submitted:

                        st.session_state["approved_recommendations"] = (
                            approved_recommendations
                        )

                        # Clear previous cleaning results

                        st.session_state.pop(
                            "cleaned_dataset",
                            None
                        )

                        if approved_recommendations:

                            cleaned_df = apply_approved_cleaning(
                                df,
                                approved_recommendations
                            )

                            st.session_state["cleaned_dataset"] = (
                                cleaned_df
                            )

                            st.success(
                                f"{len(approved_recommendations)} "
                                "cleaning actions successfully applied!"
                            )

                        else:

                            st.info(
                                "No cleaning actions were approved."
                            )

            else:

                st.success(
                    "No cleaning recommendations found. "
                    "Your dataset has no issues detected by the current rules."
                )

            # Display cleaned dataset

            if "cleaned_dataset" in st.session_state:

                cleaned_df = st.session_state["cleaned_dataset"]

                st.divider()

                st.header("✅ Cleaned Dataset")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Original Rows",
                    len(df)
                )

                col2.metric(
                    "Cleaned Rows",
                    len(cleaned_df)
                )

                st.subheader("Cleaned Dataset Preview")

                st.dataframe(
                    cleaned_df.head(10),
                    use_container_width=True
                )

                # Download Cleaned CSV

                csv_data = cleaned_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    label="📥 Download Cleaned CSV",
                    data=csv_data,
                    file_name="datapilot_cleaned.csv",
                    mime="text/csv"
                )

                # Download Cleaned Excel

                excel_buffer = BytesIO()

                cleaned_df.to_excel(
                    excel_buffer,
                    index=False,
                    engine="openpyxl"
                )

                st.download_button(
                    label="📥 Download Cleaned Excel",
                    data=excel_buffer.getvalue(),
                    file_name="datapilot_cleaned.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )


        # =================================================
        # 4. ANALYTICS
        # =================================================

        elif selected_section == "Analytics":

            st.header("📊 Automated Analytics Dashboard")

            st.write(
                "Analytics are automatically generated using "
                "your current dataset."
            )

            tab1, tab2, tab3, tab4, tab5 = st.tabs(
                [
                    "Numerical Analysis",
                    "Categorical Analysis",
                    "Correlation",
                    "Outlier Detection",
                    "Business Insights"
                ]
            )

            # Numerical Analysis

            with tab1:

                numeric_results = analyze_numeric_columns(
                    analysis_df
                )

                if numeric_results:

                    numeric_df = pd.DataFrame.from_dict(
                        numeric_results,
                        orient="index"
                    )

                    st.dataframe(
                        numeric_df,
                        use_container_width=True
                    )

                else:

                    st.info("No numerical columns found.")

            # Categorical Analysis

            with tab2:

                categorical_results = analyze_categorical_columns(
                    analysis_df
                )

                if categorical_results:

                    categorical_summary = {}

                    for column, details in categorical_results.items():

                        categorical_summary[column] = {
                            "Unique Values": details["unique_count"],
                            "Most Frequent": details["most_frequent"],
                            "Frequency": details["most_frequent_count"]
                        }

                    categorical_df = pd.DataFrame.from_dict(
                        categorical_summary,
                        orient="index"
                    )

                    st.dataframe(
                        categorical_df,
                        use_container_width=True
                    )

                else:

                    st.info("No categorical columns found.")

            # Correlation Analysis

            with tab3:

                correlation_results = analyze_correlations(
                    analysis_df
                )

                if not correlation_results.empty:

                    st.dataframe(
                        correlation_results,
                        use_container_width=True
                    )

                else:

                    st.info(
                        "Not enough numerical data for correlation analysis."
                    )

            # Outlier Detection

            with tab4:

                outlier_results = analyze_outliers(
                    analysis_df
                )

                if outlier_results:

                    outlier_summary = {}

                    for column, details in outlier_results.items():

                        outlier_summary[column] = {
                            "Outlier Count": details["outlier_count"],
                            "Outlier Values": details["outlier_values"],
                            "Lower Limit": details["lower_limit"],
                            "Upper Limit": details["upper_limit"]
                        }

                    outlier_df = pd.DataFrame.from_dict(
                        outlier_summary,
                        orient="index"
                    )

                    st.dataframe(
                        outlier_df,
                        use_container_width=True
                    )

                else:

                    st.info(
                        "No numerical columns available for outlier detection."
                    )

            # Business Insights

            with tab5:

                insights = generate_insights(
                    analysis_df
                )

                if insights:

                    for index, insight in enumerate(
                        insights,
                        start=1
                    ):

                        st.write(
                            f"{index}. {insight}"
                        )

                else:

                    st.info("No insights available for this dataset.")


        # =================================================
        # 5. VISUALIZATIONS
        # =================================================

        elif selected_section == "Visualizations":

            st.header("📈 Interactive Data Visualization")

            visualization_tab1, visualization_tab2, visualization_tab3, visualization_tab4 = st.tabs(
                [
                    "Numerical Distribution",
                    "Categorical Distribution",
                    "Correlation Heatmap",
                    "Outlier Visualization"
                ]
            )

            numeric_columns = analysis_df.select_dtypes(
                include="number"
            ).columns.tolist()

            categorical_columns = analysis_df.select_dtypes(
                include=["object", "str", "category", "bool"]
            ).columns.tolist()

            # Numerical Distribution

            with visualization_tab1:

                if numeric_columns:

                    selected_numeric = st.selectbox(
                        "Select numerical column",
                        numeric_columns,
                        key="histogram_column"
                    )

                    fig = create_numeric_histogram(
                        analysis_df,
                        selected_numeric
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                else:

                    st.info("No numerical columns available.")

            # Categorical Distribution

            with visualization_tab2:

                if categorical_columns:

                    selected_categorical = st.selectbox(
                        "Select categorical column",
                        categorical_columns,
                        key="bar_chart_column"
                    )

                    fig = create_categorical_bar_chart(
                        analysis_df,
                        selected_categorical
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                else:

                    st.info("No categorical columns available.")

            # Correlation Heatmap

            with visualization_tab3:

                if len(numeric_columns) >= 2:

                    fig = create_correlation_heatmap(
                        analysis_df
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                else:

                    st.info(
                        "At least two numerical columns are required "
                        "for correlation analysis."
                    )

            # Outlier Visualization

            with visualization_tab4:

                if numeric_columns:

                    selected_outlier = st.selectbox(
                        "Select numerical column",
                        numeric_columns,
                        key="box_plot_column"
                    )

                    fig = create_outlier_box_plot(
                        analysis_df,
                        selected_outlier
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                else:

                    st.info("No numerical columns available.")


        # =================================================
        # 6. REPORT GENERATION
        # =================================================

        elif selected_section == "Reports":

            st.header("📄 Automated Report Generation")

            st.write(
                "Generate downloadable PDF and Excel reports "
                "containing dataset analysis and approved cleaning actions."
            )

            # Retrieve approved cleaning actions

            approved_actions = st.session_state.get(
                "approved_recommendations",
                []
            )

            cleaning_actions_df = pd.DataFrame(
                approved_actions
            )

            if cleaning_actions_df.empty:

                cleaning_actions_df = pd.DataFrame(
                    columns=[
                        "Issue",
                        "Column",
                        "Action",
                        "Reason"
                    ]
                )

            # Generate Reports

            col1, col2 = st.columns(2)

            with col1:

                pdf_report = generate_pdf_report(
                    analysis_df,
                    cleaning_actions=cleaning_actions_df
                )

                st.download_button(
                    label="📥 Download PDF Report",
                    data=pdf_report,
                    file_name="datapilot_analysis_report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            with col2:

                excel_report = generate_excel_report(
                    analysis_df,
                    cleaning_actions=cleaning_actions_df
                )

                st.download_button(
                    label="📥 Download Excel Report",
                    data=excel_report,
                    file_name="datapilot_analysis_report.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )


    # =================================================
    # ERROR HANDLING
    # =================================================

    except ValueError as error:

        st.error(str(error))

    except Exception as error:

        st.error(f"Something went wrong: {error}")


else:

    st.info(
        "👆 Upload a CSV or Excel dataset to get started with DataPilot."
    )
