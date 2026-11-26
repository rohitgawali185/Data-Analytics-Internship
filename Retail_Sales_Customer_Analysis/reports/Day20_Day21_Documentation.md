# Retail Sales & Customer Performance Analysis
## Day 20 & Day 21 – KPI Engineering and SQL Development

### Day 20: KPI Definition and Feature Creation

**Objective:** Define consistent business KPIs and create an analysis-ready dataset.

**Business KPIs:**
1. Total Revenue – SUM(Sales)
2. Total Orders – COUNT(DISTINCT Order ID)
3. Average Order Value – Total Revenue / Total Orders
4. Total Units Sold – SUM(Quantity)
5. Product-wise Revenue
6. Category-wise Revenue

**Date Features Created:**
- Order Year
- Order Month
- Month Name
- Year-Month
- Quarter
- Year-Quarter

**Deliverables:**
- Day20_KPI_Dictionary.csv
- Day20_Analysis_Ready_Dataset.csv
- Day20_KPI_Feature_Creation.ipynb

### Day 21: SQL Database and Query Development

**Objective:** Store the analysis-ready dataset in SQLite and perform business analysis using SQL.

**Database:** retail_sales.db

**Table:** retail_sales

**SQL Analysis Performed:**
1. Total Revenue
2. Total Orders
3. Average Order Value
4. Total Units Sold
5. Category-wise Revenue
6. Monthly Revenue
7. Quarterly Revenue
8. Top 10 Products by Revenue
9. Region-wise Revenue
10. Segment-wise Revenue

**Deliverables:**
- retail_sales.db
- Day21_Business_Queries.sql
- SQL Query Result CSV files
- Day21_SQL_Analysis.ipynb

### Tools and Technologies

- Python
- Pandas
- NumPy
- SQLite
- SQL
- Jupyter Notebook
- VS Code
- Git and GitHub

### Business Value

This work establishes standardized business metrics and a structured SQL database for consistent reporting and further business intelligence analysis.

### Conclusion

Day 20 and Day 21 established the KPI framework, enhanced the dataset with time-based features, and implemented SQL-based business analysis for the Retail Sales & Customer Performance Analysis project.
