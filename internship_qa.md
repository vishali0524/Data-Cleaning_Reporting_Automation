# Internship Explanation & Q&A

## 3-Minute Explanation for Mentor
"For my project, I tackled the problem of messy business data. Raw data often contains errors that disrupt analytics, so I built an automated Data Cleaning and Reporting Pipeline using Python and pandas. 

First, the system ingests raw sales data and profiles it to find missing values, duplicates, and format errors. Next, it runs it through an automated cleaning process: standardizing text, parsing dates, fixing negative values, imputing missing data, and capping extreme outliers. After cleaning, it validates the data against business rules.

Finally, I wrapped this entirely in a Streamlit dashboard. It allows users to upload their own datasets, instantly see a before-and-after data quality score, explore the cleaned data visually, and download automated business summaries. The final outcome is a robust, reusable tool that guarantees data reliability for business intelligence."

---

## 25 Mentor Questions & Answers

**1. What is data cleaning?**
It is the process of identifying and correcting inaccurate, incomplete, or irrelevant records in a dataset.

**2. Why is it important?**
Because analyzing dirty data leads to incorrect business insights. High-quality data is necessary for accurate reporting.

**3. How did you handle missing values?**
For numeric columns, I used the median. For categorical columns, I filled them with "Unknown". If the `OrderDate` was missing, I dropped the row since date is critical for sales time-series analysis.

**4. Why did you use median instead of mean?**
The mean is heavily influenced by extreme outliers, whereas the median is robust and provides a better typical value for skewed business data.

**5. How did you handle duplicates?**
I used pandas `drop_duplicates()` to remove exact row matches. For duplicate OrderIDs, I flagged them, but didn't blindly drop them because they might be multiple items within the same order.

**6. How did you identify inconsistent values?**
I used string manipulation in pandas (`.str.strip().str.title()`) to standardize capitalization and remove extra spaces.

**7. How did you clean dates?**
I used `pd.to_datetime(errors='coerce')` which safely converts valid strings to dates and turns invalid ones into NaT (Not a Time), which I then handled.

**8. How did you handle invalid numeric values?**
I applied business rules. For example, if a price was negative, I took the absolute value assuming a data entry typo. If a discount was >100%, I capped it at 100%.

**9. What are outliers?**
They are extreme data points that differ significantly from other observations.

**10. Did you remove all outliers?**
No, I didn't delete them because they might be legitimate bulk orders. Instead, I capped them using the Interquartile Range (IQR) method to reduce their skew on averages.

**11. What is data validation?**
It is the step of verifying that the cleaned data adheres to defined business constraints.

**12. What are business rules?**
Logical rules specific to the domain, such as "Quantity cannot be zero or negative".

**13. What is automation?**
Using code to run the entire cleaning and reporting process instantly without manual human intervention.

**14. Why did you use Python?**
Python is the industry standard for data science and has powerful libraries specifically designed for data manipulation.

**15. Why pandas?**
It handles tabular data efficiently and has built-in functions for almost every data cleaning task.

**16. Why Streamlit?**
Streamlit allows rapid development of interactive web applications directly from Python scripts, making it perfect for data tools.

**17. Why Plotly?**
Plotly creates interactive charts that users can hover over, zoom, and filter, providing a better user experience than static images.

**18. How does the automated pipeline work?**
It's a sequence of functions wrapped in a `DataCleaner` class. Data flows in, goes through 10 sequential cleaning steps, and clean data flows out.

**19. How did you calculate the data-quality score?**
It is a simple heuristic based primarily on the percentage of completeness (non-missing values) and adherence to validation rules.

**20. What reports are generated?**
A Data Quality profile, a Cleaning Summary, a Business Performance summary, and a consolidated Text Report.

**21. What are the limitations?**
The pipeline uses specific business logic (like standardizing specific payment methods) which might need adjustment for entirely different datasets.

**22. How can this system be improved?**
By adding machine learning models to detect anomalies (like Isolation Forests) instead of basic statistical capping.

**23. Can this system work with another dataset?**
Yes, the core logic handles missing values and text formatting generically, though specific column names might need mapping.

**24. How would you deploy this?**
I can deploy this on Streamlit Community Cloud directly from my GitHub repository.

**25. What business value does this project provide?**
It saves hundreds of hours of manual Excel cleaning and guarantees that the analytics team is basing their decisions on reliable, accurate data.
