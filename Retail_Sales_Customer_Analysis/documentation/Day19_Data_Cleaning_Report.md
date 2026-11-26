# DAY 19 — DATA CLEANING AND PREPROCESSING REPORT

## Project: Retail Sales & Customer Analysis

### 1. Objective

The objective of this task is to clean and preprocess the Sample Superstore dataset and prepare it for further data analysis.

### 2. Dataset Information

- Dataset: Sample - Superstore.csv
- Original Records: 9,994
- Original Columns: 21
- Cleaned Records: 9,994
- Cleaned Columns: 21

### 3. Data Cleaning Operations

The following operations were performed:

1. Duplicate Record Removal
   - Checked for exact duplicate records.
   - No duplicate records were found.

2. Text Standardization
   - Removed leading and trailing whitespace from text columns.

3. Category Standardization
   - Standardized category values using title case.
   - Reviewed missing category values.

4. Date Conversion
   - Converted Order Date into datetime format.
   - Converted Ship Date into datetime format.

5. Numeric Data Conversion
   - Converted Sales, Profit, Quantity and Discount into numeric data types.
   - Converted Postal Code into nullable integer format.

6. Missing Value Review
   - Checked missing values after preprocessing.
   - No remaining missing values were identified.

### 4. Before vs After Comparison

| Metric | Before | After |
|---|---:|---:|
| Total Records | 9,994 | 9,994 |
| Total Columns | 21 | 21 |
| Sales | 2,297,200.8603 | 2,297,200.8603 |
| Profit | 286,397.0217 | 286,397.0217 |
| Quantity | 37,873 | 37,873 |

### 5. Final Data Validation

- Remaining Duplicate Records: 0
- Remaining Missing Values: 0
- Order Date: datetime64
- Ship Date: datetime64
- Sales: float64
- Profit: float64
- Quantity: int64
- Discount: float64
- Postal Code: Int64

### 6. Output Files

- day19_data_cleaning.py
- retail_sales_cleaned.csv
- Day19_Cleaning_Summary.csv
- Day19_Before_After_Comparison.csv
- Day19_Data_Cleaning_Report.md

### 7. Tools & Technologies

- Python
- Pandas
- VS Code
- CSV Dataset

### 8. Conclusion

The Sample Superstore dataset was successfully processed and validated.

The cleaning workflow preserved all 9,994 records and 21 columns. Sales, Profit and Quantity totals remained unchanged after preprocessing.

The cleaned dataset is ready for subsequent exploratory data analysis.

**Status: Day 19 — Completed**
