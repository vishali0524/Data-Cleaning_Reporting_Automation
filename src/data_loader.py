import pandas as pd
import os

def load_data(file_path):
    """
    Loads data from a CSV or Excel file.
    
    Args:
        file_path (str): The path to the file.
        
    Returns:
        pd.DataFrame: The loaded dataset.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
        
    file_ext = os.path.splitext(file_path)[1].lower()
    
    try:
        if file_ext == '.csv':
            df = pd.read_csv(file_path)
        elif file_ext in ['.xls', '.xlsx']:
            df = pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_ext}. Please provide a CSV or Excel file.")
            
        print(f"Successfully loaded {len(df)} rows and {len(df.columns)} columns.")
        return df
        
    except Exception as e:
        print(f"Error loading file: {e}")
        raise e

def profile_data(df):
    """
    Generates an initial data profile before cleaning.
    """
    profile = {
        'Number of Rows': len(df),
        'Number of Columns': len(df.columns),
        'Memory Usage (MB)': round(df.memory_usage(deep=True).sum() / 1024 / 1024, 2),
        'Duplicate Rows': df.duplicated().sum(),
        'Missing Values': df.isnull().sum().sum()
    }
    
    # Detailed column profile
    col_profile = []
    for col in df.columns:
        col_profile.append({
            'Column': col,
            'DataType': str(df[col].dtype),
            'MissingCount': df[col].isnull().sum(),
            'MissingPercentage': round(df[col].isnull().sum() / len(df) * 100, 2),
            'UniqueValues': df[col].nunique()
        })
        
    return profile, pd.DataFrame(col_profile)
