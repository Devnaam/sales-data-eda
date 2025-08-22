import pandas as pd
import numpy as np
from pathlib import Path

def load_raw_data(filename):
    """Load raw data and perform initial inspection"""
    data_path = Path("../data/raw/sales_data_sample.csv") / filename
    df = pd.read_csv(data_path)
    
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst few rows:")
    print(df.head())
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isnull().sum())
    
    return df

def basic_info(df):
    """Get basic information about the dataset"""
    info = {
        'shape': df.shape,
        'columns': list(df.columns),
        'missing_percentage': (df.isnull().sum() / len(df) * 100).round(2),
        'numeric_columns': df.select_dtypes(include=[np.number]).columns.tolist(),
        'categorical_columns': df.select_dtypes(include=['object']).columns.tolist()
    }
    return info
