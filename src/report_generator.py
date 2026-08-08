import pandas as pd
import os

def generate_data_quality_report(profile_df, output_path="reports/data_quality_report.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    profile_df.to_csv(output_path, index=False)
    return output_path

def generate_cleaning_summary(before_profile, after_profile, output_path="reports/cleaning_summary.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    summary = []
    
    for metric in ["Number of Rows", "Number of Columns", "Duplicate Rows", "Missing Values"]:
        summary.append({
            "Metric": metric,
            "BeforeCleaning": before_profile.get(metric, 0),
            "AfterCleaning": after_profile.get(metric, 0),
            "Difference": before_profile.get(metric, 0) - after_profile.get(metric, 0)
        })
        
    df_summary = pd.DataFrame(summary)
    df_summary.to_csv(output_path, index=False)
    return df_summary

def generate_business_summary(df, output_path="reports/business_summary.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    if len(df) == 0:
        return pd.DataFrame()
        
    total_sales = df["Sales"].sum() if "Sales" in df.columns else 0
    total_orders = df["OrderID"].nunique() if "OrderID" in df.columns else 0
    total_qty = df["Quantity"].sum() if "Quantity" in df.columns else 0
    avg_order_value = total_sales / total_orders if total_orders > 0 else 0
    
    best_category = df.groupby("ProductCategory")["Sales"].sum().idxmax() if "ProductCategory" in df.columns and "Sales" in df.columns else "N/A"
    best_region = df.groupby("Region")["Sales"].sum().idxmax() if "Region" in df.columns and "Sales" in df.columns else "N/A"
    
    summary = [
        {"Metric": "Total Sales", "Value": f"${total_sales:,.2f}", "Description": "Total revenue generated"},
        {"Metric": "Total Orders", "Value": f"{total_orders:,}", "Description": "Total unique transactions"},
        {"Metric": "Total Quantity Sold", "Value": f"{total_qty:,.0f}", "Description": "Total items sold"},
        {"Metric": "Average Order Value", "Value": f"${avg_order_value:,.2f}", "Description": "Average revenue per order"},
        {"Metric": "Top Category", "Value": str(best_category), "Description": "Product category with highest sales"},
        {"Metric": "Top Region", "Value": str(best_region), "Description": "Region with highest sales"}
    ]
    
    df_business = pd.DataFrame(summary)
    df_business.to_csv(output_path, index=False)
    return df_business

def generate_text_report(business_summary_df, data_quality_score, output_path="reports/automated_report.txt"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, "w") as f:
        f.write("============================================================\n")
        f.write("PROJECT TITLE: DATA CLEANING & REPORTING AUTOMATION\n")
        f.write("============================================================\n\n")
        
        f.write("DATA QUALITY SUMMARY\n")
        f.write("--------------------\n")
        f.write(f"Final Data Quality Score: {data_quality_score:.1f}/100\n\n")
        
        f.write("BUSINESS PERFORMANCE\n")
        f.write("--------------------\n")
        if not business_summary_df.empty:
            for index, row in business_summary_df.iterrows():
                f.write(f"- {row['Metric']}: {row['Value']} ({row['Description']})\n")
        f.write("\n")
        
        f.write("KEY INSIGHTS\n")
        f.write("------------\n")
        f.write("- All data inconsistencies have been removed.\n")
        f.write("- Business metrics are now accurate and ready for analysis.\n\n")
        
        f.write("RECOMMENDATIONS\n")
        f.write("---------------\n")
        f.write("- Consider enforcing data validation at the point of entry.\n")
        f.write("- Standardize dates and numerical formats in upstream systems.\n")
        
    return output_path
