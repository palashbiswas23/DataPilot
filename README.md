# 📊 DataPilot – Intelligent Data Cleaning & Analytics Automation Platform

DataPilot is a Python-based data analytics platform that simplifies the process of data cleaning, profiling, analysis, and visualization.

It allows users to upload CSV and Excel datasets, inspect data quality, receive intelligent cleaning recommendations, approve cleaning operations, explore analytical insights, and generate downloadable PDF and Excel reports.

The platform is built using Python and Streamlit, with an interactive dashboard designed to make data analysis easier and more efficient.

## 🚀 Key Features

### 1. Data Upload
- Upload CSV and Excel datasets.
- Validate uploaded files.
- Handle empty and unsupported files.

### 2. Data Profiling
- Total rows and columns.
- Missing value detection.
- Duplicate row identification.
- Column data types.
- Unique value counts.
- Missing value percentages.

### 3. Intelligent Cleaning Recommendations
- Median imputation for numerical columns.
- Mode imputation for categorical columns.
- Duplicate row removal recommendations.
- User approval before applying cleaning operations.

### 4. Data Cleaning
- Apply approved cleaning operations.
- Preserve the original dataset.
- Generate a cleaned dataset.
- Compare original and cleaned data.

### 5. Data Analytics
- Mean, median, minimum, and maximum.
- Standard deviation.
- Categorical frequency analysis.
- Correlation analysis.
- Outlier detection using the IQR method.
- Automated analytical insights.

### 6. Interactive Visualizations
- Numerical distribution histograms.
- Categorical bar charts.
- Correlation heatmaps.
- Outlier box plots.

### 7. Automated Reporting
Generate downloadable reports in two formats:

**PDF Report**
- Dataset overview.
- Column analysis.
- Numerical statistics.
- Categorical analysis.
- Correlation analysis.
- Outlier analysis.
- Business insights.
- Cleaning actions.

**Excel Report**
- Overview.
- Column Analysis.
- Numeric Analysis.
- Categorical Analysis.
- Correlations.
- Outliers.
- Business Insights.
- Cleaning Actions.
- Data Preview.

## 📸 Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Data Profiling
![Data Profiling](screenshots/data_profiling.png)

### Data Cleaning
![Data Cleaning](screenshots/data_cleaning.png)

### Analytics
![Analytics](screenshots/analytics.png)

### Visualizations
![Visualizations](screenshots/visualization.png)

### Reports
![Reports](screenshots/reports.png)

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Plotly | Interactive visualizations |
| OpenPyXL | Excel report generation |
| ReportLab | PDF report generation |
| Pytest | Automated testing |

## 📁 Project Structure

```text
DataPilot/
│
├── app.py
├── requirements.txt
├── README.md
│
├── modules/
│   ├── __init__.py
│   ├── upload.py
│   ├── profiling.py
│   ├── validation.py
│   ├── recommendations.py
│   ├── cleaning.py
│   ├── analytics.py
│   ├── visualization.py
│   └── reports.py
│
├── tests/
│   ├── test_upload.py
│   ├── test_profiling.py
│   ├── test_validation.py
│   ├── test_recommendations.py
│   ├── test_cleaning.py
│   ├── test_analytics.py
│   ├── test_visualization.py
│   └── test_reports.py
│
├── uploads/
└── reports/
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or later.
- pip package manager.
- Git.

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project directory

```bash
cd DataPilot
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🧪 Testing

DataPilot uses Pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest -v
```

The current project test suite contains **50 passing tests**.

Testing covers:
- File uploads.
- Data profiling.
- Data validation.
- Cleaning recommendations.
- Cleaning operations.
- Analytical calculations.
- Visualizations.
- PDF and Excel report generation.

## 🔄 Application Workflow

```text
Upload Dataset
      ↓
Data Profiling
      ↓
Data Validation
      ↓
Cleaning Recommendations
      ↓
User Approval
      ↓
Data Cleaning
      ↓
Data Analytics
      ↓
Interactive Visualizations
      ↓
PDF & Excel Reports
```

## 🎯 Project Objective

The objective of DataPilot is to simplify repetitive data preparation and analysis tasks through an interactive and semi-automated workflow.

Instead of automatically modifying datasets without user consent, DataPilot recommends suitable cleaning operations and allows users to approve them before execution.

This approach provides users with greater control over data quality and analytical outcomes.

## 🔮 Future Enhancements

- Advanced data quality scoring.
- More intelligent cleaning recommendations.
- Additional statistical analysis.
- Machine learning-based anomaly detection.
- Support for more file formats.
- Database connectivity.
- Advanced dashboard customization.
- Cloud deployment.

## 👨‍💻 Project Status

**Current Status: Core application developed and tested.**

The application includes functional upload, profiling, cleaning, analytics, visualization, and reporting modules, with 50 automated tests currently passing.

---

**DataPilot – Turning Raw Data into Meaningful Insights.**