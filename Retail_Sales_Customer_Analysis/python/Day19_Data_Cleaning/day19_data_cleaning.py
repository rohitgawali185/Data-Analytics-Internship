
# ============================================================
# DAY 19 - DATA CLEANING AND PREPROCESSING
# Project: Retail Sales & Customer Analysis
# ============================================================

import pandas as pd
from pathlib import Path

# ------------------------------------------------------------
# 1. PROJECT PATH
# ------------------------------------------------------------

base_path = Path(__file__).resolve().parents[2]

dataset_path = (
    base_path
    / "data"
    / "raw"
    / "archive"
    / "Sample - Superstore.csv"
)

output_path = base_path / "data" / "processed"
report_path = base_path / "report" / "Day19_Data_Cleaning"

output_path.mkdir(parents=True, exist_ok=True)
report_path.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# 2. LOAD ORIGINAL DATASET
# ------------------------------------------------------------

data = pd.read_csv(dataset_path, encoding="latin1")

original_data = data.copy()

print("=" * 65)
print("       DAY 19 - DATA CLEANING AND PREPROCESSING")
print("=" * 65)

print("\nORIGINAL DATASET")
print("Records:", len(data))
print("Columns:", len(data.columns))

# Store original totals for comparison
key_columns = ["Sales", "Profit", "Quantity"]

before_totals = {
    column: pd.to_numeric(
        original_data[column], errors="coerce"
    ).sum()
    for column in key_columns
}

transformations = []

# ------------------------------------------------------------
# 3. REMOVE CONFIRMED DUPLICATES
# ------------------------------------------------------------

duplicate_count = data.duplicated().sum()

data = data.drop_duplicates().copy()

transformations.append({
    "Transformation": "Duplicate Removal",
    "Affected Records": int(duplicate_count),
    "Details": "Removed exact duplicate rows only"
})

print("\nDuplicate Records Removed:", duplicate_count)

# ------------------------------------------------------------
# 4. STANDARDIZE TEXT AND CATEGORY VALUES
# ------------------------------------------------------------

text_columns = data.select_dtypes(
    include=["object", "string"]
).columns

for column in text_columns:
    data[column] = data[column].str.strip()

transformations.append({
    "Transformation": "Text Standardization",
    "Affected Records": len(data),
    "Details": "Removed leading and trailing whitespace"
})

category_columns = [
    "Segment",
    "Region",
    "Category",
    "Sub-Category",
    "Ship Mode"
]

for column in category_columns:

    if column in data.columns:

        data[column] = (
            data[column]
            .str.strip()
            .str.title()
        )

        missing_count = data[column].isna().sum()

        if missing_count > 0:
            data[column] = data[column].fillna("Unknown")

        transformations.append({
            "Transformation": "Category Standardization",
            "Affected Records": int(missing_count),
            "Details": f"Standardized {column}; missing labels filled as Unknown"
        })

# ------------------------------------------------------------
# 5. CONVERT DATE COLUMNS
# ------------------------------------------------------------

date_columns = ["Order Date", "Ship Date"]

for column in date_columns:

    if column in data.columns:

        invalid_before = (
            data[column].notna()
            & pd.to_datetime(
                data[column], errors="coerce"
            ).isna()
        ).sum()

        data[column] = pd.to_datetime(
            data[column],
            errors="coerce"
        )

        transformations.append({
            "Transformation": "Date Conversion",
            "Affected Records": int(invalid_before),
            "Details": f"Converted {column} to datetime"
        })

        print(f"{column} converted to datetime")

# ------------------------------------------------------------
# 6. CONVERT NUMERIC COLUMNS
# ------------------------------------------------------------

numeric_columns = [
    "Sales",
    "Quantity",
    "Discount",
    "Profit",
    "Postal Code"
]

for column in numeric_columns:

    if column in data.columns:

        invalid_before = (
            data[column].notna()
            & pd.to_numeric(
                data[column], errors="coerce"
            ).isna()
        ).sum()

        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

        transformations.append({
            "Transformation": "Numeric Conversion",
            "Affected Records": int(invalid_before),
            "Details": f"Converted {column} to numeric"
        })

        print(f"{column} converted to numeric")

# Keep Postal Code as nullable integer where possible
if "Postal Code" in data.columns:
    data["Postal Code"] = data["Postal Code"].astype("Int64")

# ------------------------------------------------------------
# 7. CHECK REMAINING MISSING VALUES
# ------------------------------------------------------------

print("\nREMAINING MISSING VALUES")

missing_summary = data.isnull().sum()

print(missing_summary[missing_summary > 0])

transformations.append({
    "Transformation": "Missing Value Review",
    "Affected Records": int(data.isnull().sum().sum()),
    "Details": "Reviewed missing values; business metrics were not blindly imputed"
})

# ------------------------------------------------------------
# 8. BEFORE VS AFTER COMPARISON
# ------------------------------------------------------------

after_totals = {
    column: data[column].sum()
    for column in key_columns
}

comparison = []

for column in key_columns:

    comparison.append({
        "Metric": column,
        "Before Cleaning": before_totals[column],
        "After Cleaning": after_totals[column],
        "Difference": after_totals[column] - before_totals[column]
    })

comparison.append({
    "Metric": "Total Records",
    "Before Cleaning": len(original_data),
    "After Cleaning": len(data),
    "Difference": len(data) - len(original_data)
})

# ------------------------------------------------------------
# 9. SAVE CLEANED DATASET
# ------------------------------------------------------------

cleaned_file = output_path / "retail_sales_cleaned.csv"

data.to_csv(
    cleaned_file,
    index=False,
    encoding="utf-8-sig"
)

# ------------------------------------------------------------
# 10. SAVE CLEANING SUMMARY
# ------------------------------------------------------------

summary_file = report_path / "Day19_Cleaning_Summary.csv"

pd.DataFrame(transformations).to_csv(
    summary_file,
    index=False
)

comparison_file = report_path / "Day19_Before_After_Comparison.csv"

pd.DataFrame(comparison).to_csv(
    comparison_file,
    index=False
)

# ------------------------------------------------------------
# 11. FINAL DATASET VALIDATION
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("              CLEANING SUMMARY")
print("=" * 65)

print("Original Records:", len(original_data))
print("Cleaned Records:", len(data))
print("Original Columns:", len(original_data.columns))
print("Cleaned Columns:", len(data.columns))

print("\nRemaining Duplicates:", data.duplicated().sum())
print("Remaining Missing Values:", data.isnull().sum().sum())

print("\nFINAL DATA TYPES")
print(data.dtypes)

print("\nBEFORE VS AFTER TOTALS")

for column in key_columns:
    print(f"{column}:")
    print("Before:", before_totals[column])
    print("After :", after_totals[column])

print("\nFILES SAVED SUCCESSFULLY")
print("Cleaned Dataset:", cleaned_file)
print("Cleaning Summary:", summary_file)
print("Comparison Report:", comparison_file)

print("\nDAY 19 DATA CLEANING COMPLETED")
print("=" * 65)
