# Data Cleaning & Reporting Automation

## 1. Project Overview
This project is an end-to-end automated data cleaning and reporting pipeline designed for business sales datasets. It demonstrates the complete workflow from ingesting messy raw data to outputting clean data, validation reports, and an interactive business dashboard.

## 2. Problem Statement
Real-world datasets are rarely perfect. They contain missing values, duplicates, inconsistent categories, invalid dates, and incorrect data types. Analyzing such data leads to incorrect business decisions. This project solves this by automating the data-cleaning process to guarantee data quality before analysis.

## 3. Objectives
- Automatically identify and fix common data quality issues.
- Provide a clear before-and-after comparison of data quality.
- Validate data against predefined business rules.
- Generate automated business reports.
- Provide an interactive Streamlit dashboard for users.

## 4. Dataset Description
The system uses a synthetic sales dataset (`messy_sales_data.csv`) that simulates a realistic messy business dataset with 1500+ records spanning 3 years. It includes columns like `OrderID`, `OrderDate`, `CustomerID`, `ProductCategory`, `Region`, `Quantity`, `UnitPrice`, `Discount`, and `Sales`.

## 5. Data Quality Problems Addressed
- **Missing values**: Found in categories and numerical columns.
- **Duplicate records**: Exact row duplicates and duplicate Order IDs.
- **Inconsistent values**: Mixed capitalization and extra spaces.
- **Invalid formats**: Dates in wrong formats, numeric values stored as strings with symbols (`$`, `%`).
- **Impossible values**: Negative quantities and prices, discounts > 100%.
- **Outliers**: Extreme values detected and capped.

## 6. Data Cleaning Methods
- **Missing Values**: Imputed using median for numeric and 'Unknown' for text.
- **Duplicates**: Exact duplicates removed.
- **Inconsistencies**: Whitespace stripped and text standardized to Title Case.
- **Outliers**: Capped using the Interquartile Range (IQR) method.

## 7. Validation Rules
- Quantity must be > 0.
- Unit Price must be >= 0.
- Discount must be between 0 and 100%.
- Sales cannot be negative.
- OrderID cannot be empty.

## 8. Reporting Automation
The system automatically generates:
- `data_quality_report.csv`
- `cleaning_summary.csv`
- `business_summary.csv`
- `automated_report.txt`

## 9. Technologies Used
- **Python**: Core logic.
- **Pandas / NumPy**: Data manipulation and cleaning.
- **Plotly**: Interactive visualizations.
- **Streamlit**: Dashboard deployment.

## 10. Project Structure
- `data/raw/`: Contains messy synthetic dataset.
- `data/cleaned/`: Contains final cleaned output.
- `src/`: Core Python modules for loading, cleaning, validating, reporting, and visualizing.
- `notebooks/`: Jupyter notebook demonstrating step-by-step cleaning.
- `reports/`: Output directory for generated CSV and text summaries.

## 11. How the Automation Works
1. Upload a dataset via the Streamlit UI.
2. The `data_loader.py` profiles the raw data.
3. The `data_cleaner.py` runs a 10-step pipeline to clean the data.
4. The `data_validator.py` checks against business rules.
5. The `report_generator.py` exports automated reports.
6. The UI updates dynamically.

## 12. How to Run Locally
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Generate the data (if needed): `python src/generate_synthetic_data.py`
4. Run the app: `streamlit run app.py` (or double-click `run_dashboard.bat` on Windows).

## 13. Limitations & Future Scope
**Limitations:** Uses a synthetic dataset for demonstration. Automated cleaning (like outlier capping) might not suit every specific business context.
**Future Scope:** Direct integration with SQL databases, scheduled daily reporting via email, and advanced anomaly detection using Machine Learning.

## 14. Conclusion
This project successfully automates a tedious data engineering process, ensuring high-quality, reliable data for business intelligence.
