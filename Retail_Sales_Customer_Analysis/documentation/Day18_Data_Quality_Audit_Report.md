# DAY 18 — DATA QUALITY AUDIT REPORT

## Project: Retail Sales & Customer Analysis

### 1. Objective
The objective of this task is to identify data quality issues in the Sample Superstore dataset before performing further analysis.

### 2. Dataset Information

- Dataset Name: Sample - Superstore.csv
- Total Records: 9,994
- Total Columns: 21
- Missing Values: 0
- Duplicate Records: 0

### 3. Data Quality Checks

The following checks were performed:

1. Dataset structure validation
2. Missing value identification
3. Duplicate record detection
4. Date validation
5. Data type inspection
6. Negative value detection
7. Potential outlier identification using the IQR method

### 4. Audit Findings

| Quality Check | Result |
|---|---:|
| Missing Values | 0 |
| Duplicate Records | 0 |
| Invalid Order Dates | 0 |
| Invalid Ship Dates | 0 |
| Negative Sales | 0 |
| Negative Quantity | 0 |
| Negative Discount | 0 |
| Negative Profit | 1,871 |
| Sales Potential Outliers | 1,167 |
| Quantity Potential Outliers | 170 |
| Discount Potential Outliers | 856 |
| Profit Potential Outliers | 1,881 |

### 5. Data Type Observations

The Order Date and Ship Date columns are currently stored as string (object) data types.

These columns require datetime conversion before further analysis.

### 6. Important Observations

- No missing values were identified.
- No duplicate records were found.
- No invalid dates were detected during date validation.
- Negative profit values require business investigation because they may represent genuine losses.
- Potential outliers require further investigation and should not be automatically removed.

### 7. Tools & Technologies

- Python
- Pandas
- VS Code
- CSV Dataset

### 8. Deliverables

- day18_data_quality_audit.py
- Day18_Data_Quality_Audit_Report.csv
- Day18_Data_Profile.csv
- Day18_Data_Quality_Audit_Report.md

### 9. Conclusion

The Data Quality Audit successfully identified the structure, data types, negative values, and potential outliers in the Sample Superstore dataset.

The dataset is ready for the next stage of data cleaning and preprocessing, subject to investigating the identified findings.

**Status: Day 18 — Completed**