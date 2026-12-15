import pandas as pd
from io import BytesIO


def load_dataset(uploaded_file):

    file_name = uploaded_file.name.lower()

    file_content = uploaded_file.getvalue()

    # Check empty file
    if not file_content:
        raise ValueError("The uploaded file is empty.")

    try:

        # Read CSV
        if file_name.endswith(".csv"):

            df = pd.read_csv(BytesIO(file_content))

        # Read Excel
        elif file_name.endswith((".xlsx", ".xls")):

            df = pd.read_excel(BytesIO(file_content))

        else:

            raise ValueError(
                "Unsupported file format. Upload CSV or Excel."
            )

        # Check whether dataset contains columns
        if df.empty and len(df.columns) == 0:
            raise ValueError("The uploaded dataset contains no data.")

        return df

    except ValueError:
        raise

    except Exception as error:

        raise ValueError(
            f"Unable to read the uploaded file: {error}"
        ) from error