
import pandas as pd


def clean_column_names(df):
    """Standardise column names."""
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.replace(r"[^a-zA-Z0-9_]", "", regex=True)
        .str.lower()
    )
    return df


def remove_duplicates(df):
    """Remove duplicate records."""
    return df.drop_duplicates().copy()


def handle_missing_values(df):
    """Handle missing values using simple column-based rules."""
    df = df.copy()

    for column in df.columns:
        if df[column].isnull().any():

            if pd.api.types.is_numeric_dtype(df[column]):
                median_value = df[column].median()
                df[column] = df[column].fillna(median_value)

            else:
                df[column] = df[column].fillna("Unknown")

    return df


def clean_dataset(df):
    """Apply the complete data-cleaning process."""
    df = clean_column_names(df)
    df = remove_duplicates(df)
    df = handle_missing_values(df)

    return df


def validate_dataset(df):
    """Generate a basic data-quality report."""
    report = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_values": int(df.isnull().sum().sum()),
    }

    return report


if __name__ == "__main__":
    print("Banking Customer Churn - Data Cleaning Module")
    print("Import clean_dataset() to process your datasets.")
