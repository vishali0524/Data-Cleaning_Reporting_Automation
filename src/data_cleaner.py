import pandas as pd
import numpy as np

class DataCleaner:
    def __init__(self, df):
        self.raw_df = df.copy()
        self.df = df.copy()
        self.cleaning_log = []
        
    def _log_action(self, action):
        self.cleaning_log.append(action)

    def remove_empty_records(self):
        initial_rows = len(self.df)
        initial_cols = len(self.df.columns)
        
        self.df = self.df.dropna(how='all')
        self.df = self.df.dropna(axis=1, how='all')
        
        dropped_rows = initial_rows - len(self.df)
        dropped_cols = initial_cols - len(self.df.columns)
        
        if dropped_rows > 0:
            self._log_action(f"Removed {dropped_rows} completely empty rows.")
        if dropped_cols > 0:
            self._log_action(f"Removed {dropped_cols} completely empty columns.")
            
    def remove_duplicates(self):
        initial_rows = len(self.df)
        self.df = self.df.drop_duplicates(keep='first')
        dropped_rows = initial_rows - len(self.df)
        
        if dropped_rows > 0:
            self._log_action(f"Removed {dropped_rows} exact duplicate rows.")
            
    def standardize_column_names(self):
        # Convert columns to PascalCase or similar consistent format without spaces
        new_cols = []
        for col in self.df.columns:
            # Strip spaces, title case, remove internal spaces
            clean_col = str(col).strip().title().replace(" ", "").replace("_", "")
            # Custom mappings for known inconsistencies
            if clean_col.lower() == "orderid": clean_col = "OrderID"
            elif clean_col.lower() == "orderdate": clean_col = "OrderDate"
            elif clean_col.lower() == "customerid": clean_col = "CustomerID"
            elif clean_col.lower() == "productcategory": clean_col = "ProductCategory"
            elif clean_col.lower() == "customertype": clean_col = "CustomerType"
            elif clean_col.lower() == "paymentmethod": clean_col = "PaymentMethod"
            elif clean_col.lower() == "unitprice": clean_col = "UnitPrice"
            
            new_cols.append(clean_col)
            
        self.df.columns = new_cols
        self._log_action("Standardized column names.")

    def clean_text_columns(self):
        text_cols = self.df.select_dtypes(include=['object']).columns
        
        for col in text_cols:
            if col not in ["OrderID", "CustomerID"]: # Don't lower/title IDs unnecessarily
                # Convert to string, strip whitespace, title case for consistency
                self.df[col] = self.df[col].astype(str).str.strip().str.title()
                
                # specific standardizations based on business rules
                if col == "PaymentMethod":
                    self.df[col] = self.df[col].replace({"Cc": "Credit Card", "Creditcard": "Credit Card"})
                elif col == "CustomerType":
                    self.df[col] = self.df[col].replace({"New Customer": "New"})
                
                # Re-replace string "Nan" back to actual np.nan
                self.df[col] = self.df[col].replace({"Nan": np.nan, "None": np.nan})
                
        self._log_action("Standardized text capitalization and stripped whitespace.")

    def clean_numeric_columns(self):
        numeric_cols = ["Quantity", "UnitPrice", "Discount", "Sales"]
        
        for col in numeric_cols:
            if col in self.df.columns:
                # Remove symbols if stored as string
                if self.df[col].dtype == 'object':
                    self.df[col] = self.df[col].astype(str).str.replace('$', '', regex=False)
                    self.df[col] = self.df[col].astype(str).str.replace('%', '', regex=False)
                    self.df[col] = self.df[col].astype(str).str.replace('units', '', regex=False, case=False)
                    self.df[col] = self.df[col].astype(str).str.strip()
                    self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
                    
        self._log_action("Cleaned numeric columns (removed symbols and converted types).")

    def clean_dates(self):
        if "OrderDate" in self.df.columns:
            # Coerce invalid formats to NaT
            self.df['OrderDate'] = pd.to_datetime(self.df['OrderDate'], errors='coerce')
            
            # Extract useful parts
            self.df['Year'] = self.df['OrderDate'].dt.year
            self.df['Month'] = self.df['OrderDate'].dt.month_name()
            self.df['MonthNumber'] = self.df['OrderDate'].dt.month
            self.df['Quarter'] = self.df['OrderDate'].dt.quarter
            
            self._log_action("Converted OrderDate to standard datetime and extracted Year/Month/Quarter.")

    def handle_missing_values(self):
        # Numeric missing values - replace with Median to avoid outlier skew
        num_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in num_cols:
            if self.df[col].isnull().any():
                median_val = self.df[col].median()
                self.df[col] = self.df[col].fillna(median_val)
                
        # Categorical missing values - replace with 'Unknown'
        cat_cols = self.df.select_dtypes(include=['object']).columns
        for col in cat_cols:
            if self.df[col].isnull().any():
                self.df[col] = self.df[col].fillna('Unknown')
                
        # For dates, drop rows with missing dates if necessary, or leave NaT
        # Let's drop records with missing dates as they are usually critical for sales
        if "OrderDate" in self.df.columns:
            initial_len = len(self.df)
            self.df = self.df.dropna(subset=['OrderDate'])
            dropped = initial_len - len(self.df)
            if dropped > 0:
                self._log_action(f"Dropped {dropped} rows with unparseable/missing OrderDate.")
                
        self._log_action("Handled missing values (Median for numeric, 'Unknown' for categorical).")

    def handle_invalid_values(self):
        # Business logic rules
        if "Quantity" in self.df.columns:
            # Fix zero or negative quantity by replacing with median or 1
            mask = self.df["Quantity"] <= 0
            if mask.any():
                self.df.loc[mask, "Quantity"] = 1 # assume at least 1
                
        if "UnitPrice" in self.df.columns:
            # Fix negative prices by taking absolute value (assuming data entry error)
            mask = self.df["UnitPrice"] < 0
            if mask.any():
                self.df.loc[mask, "UnitPrice"] = self.df.loc[mask, "UnitPrice"].abs()
                
        if "Discount" in self.df.columns:
            mask_neg = self.df["Discount"] < 0
            mask_high = self.df["Discount"] > 100
            if mask_neg.any():
                self.df.loc[mask_neg, "Discount"] = 0
            if mask_high.any():
                self.df.loc[mask_high, "Discount"] = 100
                
        # Re-calculate sales just in case
        if all(c in self.df.columns for c in ["Quantity", "UnitPrice", "Discount"]):
            self.df["Sales"] = (self.df["Quantity"] * self.df["UnitPrice"]) * (1 - self.df["Discount"]/100)
            
        self._log_action("Handled invalid numerical business logic (negative quantities/prices, invalid discounts).")

    def handle_outliers(self):
        # We will just CAP the extreme outliers using IQR method to preserve the row but reduce skew
        for col in ["Quantity", "UnitPrice"]:
            if col in self.df.columns:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                upper_bound = Q3 + 3 * IQR # Using 3x IQR for extreme outliers
                
                # Cap the outliers instead of deleting
                mask = self.df[col] > upper_bound
                if mask.any():
                    self.df.loc[mask, col] = upper_bound
                    
        # Recalculate Sales after capping
        if all(c in self.df.columns for c in ["Quantity", "UnitPrice", "Discount"]):
            self.df["Sales"] = (self.df["Quantity"] * self.df["UnitPrice"]) * (1 - self.df["Discount"]/100)
            
        self._log_action("Capped extreme outliers using the IQR method.")

    def run_pipeline(self):
        self.remove_empty_records()
        self.remove_duplicates()
        self.standardize_column_names()
        self.clean_text_columns()
        self.clean_numeric_columns()
        self.clean_dates()
        self.handle_invalid_values() # Fix invalid before filling missing, or vice versa
        self.handle_missing_values()
        self.handle_outliers()
        
        return self.df, self.cleaning_log
