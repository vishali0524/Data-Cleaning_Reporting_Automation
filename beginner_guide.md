# Beginner's Learning Guide to Data Cleaning

## 1. What is Data Cleaning?
Data cleaning (or data cleansing) is the process of detecting, fixing, or removing inaccurate, incomplete, or unreasonable data from a dataset. Think of it like tidying up a messy room before you invite guests over.

## 2. Why is Data Cleaning important?
"Garbage In, Garbage Out." If you analyze messy data, your conclusions will be wrong. Clean data ensures accurate reporting and reliable business decisions.

## 3. What are missing values?
These are empty cells in your dataset. For example, a customer might have forgotten to fill in their 'Region'. We handle them by either deleting the row, or filling it with a logical replacement (like "Unknown" or the mathematical average).

## 4. What are duplicates?
Duplicates happen when the exact same transaction is recorded twice by accident. We must remove these so we don't accidentally double-count our sales.

## 5. What are inconsistent values?
Inconsistencies happen due to human error. For example, "North", "north", and " NORTH " all mean the same thing, but a computer sees them as three different categories. We standardize them.

## 6. What are invalid values?
Values that break business logic. For example, a `Quantity` of -5 is impossible, or a price stored as the word "Ten" instead of the number 10.

## 7. What are outliers?
Outliers are extreme values that look suspicious. For example, a customer buying 5,000 laptops in a single order when the average is 2. They might be real, or they might be typos.

## 8. What is data validation?
Data validation is checking the cleaned data against business rules to make sure it makes sense (e.g., checking that no `Discount` is over 100%).

## 9. What is data preprocessing?
It is the overall step of preparing raw data for analysis or machine learning. Data cleaning is the biggest part of data preprocessing.

## 10. What is automation?
Automation means writing a script (code) that does a repetitive task automatically without a human having to click buttons manually in Excel.

## 11. What is reporting automation?
It means writing code that automatically calculates business metrics (like Total Sales) and generates summary files or PDFs instantly.

## 12. What is a data-quality report?
A summary document that shows exactly how healthy a dataset is (e.g., "5% of data is missing, 10 duplicate rows found").

## 13. What is Streamlit?
Streamlit is a Python library that lets you build interactive web applications and dashboards very easily, using just Python code.

## 14. Why use pandas?
Pandas is the most popular Python library for data manipulation. It acts like an extremely fast, programmable version of Excel.

## 15. Why use Plotly?
Plotly is a library for making interactive charts (you can hover over them, zoom in, etc.), which makes dashboards much more engaging than static images.

## 16. How does this pipeline work?
1. It reads the raw file using pandas.
2. It passes it to the `DataCleaner`, which automatically runs 10 specific cleaning functions in order.
3. It validates the output.
4. It creates charts with Plotly and displays them using Streamlit.
