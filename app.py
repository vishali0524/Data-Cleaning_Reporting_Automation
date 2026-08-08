import streamlit as st
import pandas as pd
import os
import io

from src.data_loader import load_data, profile_data
from src.data_cleaner import DataCleaner
from src.data_validator import DataValidator
from src.report_generator import generate_data_quality_report, generate_cleaning_summary, generate_business_summary, generate_text_report
from src.visualizations import plot_missing_before_after, plot_sales_trend, plot_sales_by_category, plot_sales_by_region, plot_sales_by_customer_type, plot_discount_vs_sales

st.set_page_config(page_title="Data Cleaning & Reporting", layout="wide", page_icon="🧹")

# Use session state to persist data across pages
if 'raw_df' not in st.session_state:
    st.session_state.raw_df = None
if 'clean_df' not in st.session_state:
    st.session_state.clean_df = None
if 'before_profile' not in st.session_state:
    st.session_state.before_profile = None
if 'after_profile' not in st.session_state:
    st.session_state.after_profile = None
if 'cleaning_log' not in st.session_state:
    st.session_state.cleaning_log = None
if 'dq_score_before' not in st.session_state:
    st.session_state.dq_score_before = 0
if 'dq_score_after' not in st.session_state:
    st.session_state.dq_score_after = 0
if 'validation_results' not in st.session_state:
    st.session_state.validation_results = None

def calculate_dq_score(profile_df, df_len):
    if df_len == 0: return 0
    # Score based on missing values and valid rules (simplified)
    missing_penalty = profile_df['MissingPercentage'].mean()
    base_score = 100 - missing_penalty
    return max(0, min(100, base_score))

st.sidebar.title("🧹 Data Cleaning & Reporting")
st.sidebar.markdown("---")
page = st.sidebar.radio("Navigation", [
    "1. Executive Overview", 
    "2. Upload Data", 
    "3. Data Quality", 
    "4. Cleaning Results", 
    "5. Business Analysis", 
    "6. Automated Reports", 
    "7. Dataset Explorer"
])

# Utility to safely read data
def load_and_profile(file_path_or_buffer, is_default=False):
    try:
        if isinstance(file_path_or_buffer, str):
            df = pd.read_csv(file_path_or_buffer)
        else:
            df = pd.read_csv(file_path_or_buffer)
            
        profile, col_profile = profile_data(df)
        st.session_state.raw_df = df
        st.session_state.before_profile = {'summary': profile, 'cols': col_profile}
        st.session_state.dq_score_before = calculate_dq_score(col_profile, len(df))
        
        # Reset cleaned state if new data is loaded
        st.session_state.clean_df = None
        if not is_default:
            st.success("File uploaded successfully!")
    except Exception as e:
        st.error(f"Error loading file: {str(e)}")

# Fallback to generated data if exists and nothing uploaded yet
if st.session_state.raw_df is None:
    default_path = "data/raw/messy_sales_data.csv"
    if os.path.exists(default_path):
        load_and_profile(default_path, is_default=True)

# -----------------
# 1. Executive Overview
# -----------------
if page == "1. Executive Overview":
    st.title("Data Cleaning & Reporting Automation")
    st.subheader("Automated Data Preprocessing, Quality Analysis & Business Reporting")
    
    if st.session_state.clean_df is not None:
        st.markdown("### 📊 Project Status: **Data Cleaned**")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Clean Records", len(st.session_state.clean_df))
        c2.metric("Data Quality Score (Before)", f"{st.session_state.dq_score_before:.1f}/100")
        c3.metric("Data Quality Score (After)", f"{st.session_state.dq_score_after:.1f}/100")
        
        missing_fixed = st.session_state.before_profile['summary']['Missing Values'] - st.session_state.after_profile['summary']['Missing Values']
        c4.metric("Missing Values Fixed", missing_fixed)
        
        st.markdown("---")
        st.markdown("### 🚀 Quick Insights")
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(plot_sales_trend(st.session_state.clean_df), use_container_width=True)
        with col2:
            st.plotly_chart(plot_sales_by_category(st.session_state.clean_df), use_container_width=True)
            
    elif st.session_state.raw_df is not None:
        st.markdown("### ⚠️ Project Status: **Raw Data Loaded, Needs Cleaning**")
        st.info("Navigate to 'Upload Data' to change dataset, or 'Cleaning Results' to run the pipeline.")
        c1, c2, c3 = st.columns(3)
        c1.metric("Raw Records", len(st.session_state.raw_df))
        c2.metric("Data Quality Score", f"{st.session_state.dq_score_before:.1f}/100")
        c3.metric("Missing Values", st.session_state.before_profile['summary']['Missing Values'])
    else:
        st.warning("No data found. Please upload a dataset in the 'Upload Data' section.")

# -----------------
# 2. Upload Data
# -----------------
elif page == "2. Upload Data":
    st.title("Upload Raw Dataset")
    st.markdown("Upload your messy CSV file here. The system will automatically profile it.")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
    if uploaded_file is not None:
        if st.button("Load File"):
            load_and_profile(uploaded_file)
            
    if st.session_state.raw_df is not None:
        st.markdown("### Current File Info")
        c1, c2, c3 = st.columns(3)
        c1.metric("Rows", st.session_state.before_profile['summary']['Number of Rows'])
        c2.metric("Columns", st.session_state.before_profile['summary']['Number of Columns'])
        c3.metric("Memory Usage (MB)", st.session_state.before_profile['summary']['Memory Usage (MB)'])
        
        st.markdown("### Data Preview")
        st.dataframe(st.session_state.raw_df.head(10))

# -----------------
# 3. Data Quality
# -----------------
elif page == "3. Data Quality":
    st.title("Data Quality Analysis (Before Cleaning)")
    
    if st.session_state.raw_df is not None:
        st.markdown(f"### Current Data Quality Score: **{st.session_state.dq_score_before:.1f}/100**")
        st.markdown("*Note: The score is calculated based on the percentage of missing values across all columns.*")
        
        c1, c2 = st.columns(2)
        c1.metric("Total Missing Values", st.session_state.before_profile['summary']['Missing Values'])
        c2.metric("Duplicate Rows", st.session_state.before_profile['summary']['Duplicate Rows'])
        
        st.markdown("### Column Profile")
        st.dataframe(st.session_state.before_profile['cols'])
    else:
        st.warning("Please upload data first.")

# -----------------
# 4. Cleaning Results
# -----------------
elif page == "4. Cleaning Results":
    st.title("Automated Data Cleaning")
    
    if st.session_state.raw_df is not None:
        if st.button("Run Automated Cleaning Pipeline 🚀", type="primary"):
            with st.spinner('Cleaning data...'):
                cleaner = DataCleaner(st.session_state.raw_df)
                clean_df, logs = cleaner.run_pipeline()
                
                # Validation
                validator = DataValidator(clean_df)
                validation_results = validator.validate()
                
                # Profiling Cleaned Data
                prof, col_prof = profile_data(clean_df)
                
                st.session_state.clean_df = clean_df
                st.session_state.cleaning_log = logs
                st.session_state.after_profile = {'summary': prof, 'cols': col_prof}
                st.session_state.dq_score_after = calculate_dq_score(col_prof, len(clean_df))
                st.session_state.validation_results = validation_results
                
                # Save cleaned data to disk
                os.makedirs("data/cleaned", exist_ok=True)
                clean_df.to_csv("data/cleaned/cleaned_sales_data.csv", index=False)
                
            st.success("Cleaning Pipeline completed successfully!")
            
        if st.session_state.clean_df is not None:
            st.markdown("### 📈 Before vs After Metrics")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Rows", st.session_state.after_profile['summary']['Number of Rows'], 
                      delta=st.session_state.after_profile['summary']['Number of Rows'] - st.session_state.before_profile['summary']['Number of Rows'])
            c2.metric("Missing Values", st.session_state.after_profile['summary']['Missing Values'], 
                      delta=st.session_state.after_profile['summary']['Missing Values'] - st.session_state.before_profile['summary']['Missing Values'], delta_color="inverse")
            c3.metric("Duplicate Rows", st.session_state.after_profile['summary']['Duplicate Rows'], 
                      delta=st.session_state.after_profile['summary']['Duplicate Rows'] - st.session_state.before_profile['summary']['Duplicate Rows'], delta_color="inverse")
            c4.metric("Data Quality Score", f"{st.session_state.dq_score_after:.1f}", 
                      delta=round(st.session_state.dq_score_after - st.session_state.dq_score_before, 1))
            
            st.markdown("### 📊 Missing Values Comparison")
            st.plotly_chart(plot_missing_before_after(st.session_state.before_profile['cols'], st.session_state.after_profile['cols']), use_container_width=True)
            
            st.markdown("### 🧹 Cleaning Actions Performed")
            for log in st.session_state.cleaning_log:
                st.markdown(f"- ✅ {log}")
                
            st.markdown("### ✅ Validation Results")
            st.dataframe(st.session_state.validation_results)
            
    else:
        st.warning("Please upload data first.")

# -----------------
# 5. Business Analysis
# -----------------
elif page == "5. Business Analysis":
    st.title("Business Analysis & Dashboard")
    
    if st.session_state.clean_df is not None:
        df = st.session_state.clean_df
        
        # Sidebar Filters
        st.sidebar.markdown("### Filters")
        regions = ["All"] + list(df['Region'].dropna().unique())
        selected_region = st.sidebar.selectbox("Region", regions)
        
        categories = ["All"] + list(df['ProductCategory'].dropna().unique())
        selected_category = st.sidebar.selectbox("Category", categories)
        
        # Apply filters
        filtered_df = df.copy()
        if selected_region != "All":
            filtered_df = filtered_df[filtered_df['Region'] == selected_region]
        if selected_category != "All":
            filtered_df = filtered_df[filtered_df['ProductCategory'] == selected_category]
            
        st.markdown("### Key Performance Indicators")
        total_sales = filtered_df['Sales'].sum() if 'Sales' in filtered_df else 0
        total_orders = filtered_df['OrderID'].nunique() if 'OrderID' in filtered_df else 0
        avg_order = total_sales / total_orders if total_orders > 0 else 0
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Sales", f"${total_sales:,.2f}")
        c2.metric("Total Orders", f"{total_orders:,}")
        c3.metric("Avg Order Value", f"${avg_order:,.2f}")
        
        st.markdown("### Visualizations")
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(plot_sales_trend(filtered_df), use_container_width=True)
            st.plotly_chart(plot_sales_by_region(filtered_df), use_container_width=True)
        with col2:
            st.plotly_chart(plot_sales_by_category(filtered_df), use_container_width=True)
            st.plotly_chart(plot_sales_by_customer_type(filtered_df), use_container_width=True)
            
        st.markdown("### Advanced Analysis")
        st.plotly_chart(plot_discount_vs_sales(filtered_df), use_container_width=True)
        
    else:
        st.warning("Please run the cleaning pipeline first.")

# -----------------
# 6. Automated Reports
# -----------------
elif page == "6. Automated Reports":
    st.title("Automated Business Reports")
    
    if st.session_state.clean_df is not None:
        st.markdown("Generate and download comprehensive reports based on the cleaned data.")
        
        if st.button("Generate All Reports", type="primary"):
            with st.spinner("Generating reports..."):
                # 1. Data Quality Report
                generate_data_quality_report(st.session_state.after_profile['cols'])
                
                # 2. Cleaning Summary
                generate_cleaning_summary(st.session_state.before_profile['summary'], st.session_state.after_profile['summary'])
                
                # 3. Business Summary
                df_biz = generate_business_summary(st.session_state.clean_df)
                
                # 4. Text Report
                generate_text_report(df_biz, st.session_state.dq_score_after)
                
            st.success("All reports generated successfully and saved to the 'reports' folder.")
            
        st.markdown("### Available Downloads")
        
        # Read files for download
        if os.path.exists("reports/business_summary.csv"):
            with open("reports/business_summary.csv", "rb") as f:
                st.download_button("Download Business Summary (CSV)", f, "business_summary.csv", "text/csv")
                
        if os.path.exists("reports/automated_report.txt"):
            with open("reports/automated_report.txt", "rb") as f:
                st.download_button("Download Automated Text Report (TXT)", f, "automated_report.txt", "text/plain")
                
        if os.path.exists("reports/cleaning_summary.csv"):
            with open("reports/cleaning_summary.csv", "rb") as f:
                st.download_button("Download Cleaning Summary (CSV)", f, "cleaning_summary.csv", "text/csv")
                
        if os.path.exists("data/cleaned/cleaned_sales_data.csv"):
            with open("data/cleaned/cleaned_sales_data.csv", "rb") as f:
                st.download_button("Download Cleaned Dataset (CSV)", f, "cleaned_sales_data.csv", "text/csv")
                
    else:
        st.warning("Please run the cleaning pipeline first.")

# -----------------
# 7. Dataset Explorer
# -----------------
elif page == "7. Dataset Explorer":
    st.title("Dataset Explorer")
    
    dataset_choice = st.radio("Select Dataset", ["Cleaned Data", "Raw Data"])
    
    if dataset_choice == "Cleaned Data":
        if st.session_state.clean_df is not None:
            st.markdown(f"Showing **{len(st.session_state.clean_df)}** records.")
            st.dataframe(st.session_state.clean_df)
        else:
            st.warning("Cleaned data not available yet.")
            
    else:
        if st.session_state.raw_df is not None:
            st.markdown(f"Showing **{len(st.session_state.raw_df)}** records.")
            st.dataframe(st.session_state.raw_df)
        else:
            st.warning("Raw data not available yet.")
