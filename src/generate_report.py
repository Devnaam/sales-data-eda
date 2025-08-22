import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime

def generate_executive_summary():
    """Generate executive summary report"""
    
    # Load processed data
    df = pd.read_csv('../data/processed/cleaned_sales_data.csv')
    
    # Basic statistics
    stats = {
        'total_records': len(df),
        'date_range': f"{df['Order Date'].min()} to {df['Order Date'].max()}" if 'Order Date' in df.columns else "N/A",
        'total_sales': df['Sales'].sum() if 'Sales' in df.columns else 0,
        'unique_customers': df['Customer ID'].nunique() if 'Customer ID' in df.columns else 0,
        'unique_products': df['Product Name'].nunique() if 'Product Name' in df.columns else 0
    }
    
    # Generate markdown report
    report = f"""
# Sales Data Analysis - Executive Summary

**Analysis Date:** {datetime.now().strftime('%Y-%m-%d')}

## 📊 Dataset Overview
- **Total Records:** {stats['total_records']:,}
- **Date Range:** {stats['date_range']}
- **Total Sales:** ${stats['total_sales']:,.2f}
- **Unique Customers:** {stats['unique_customers']:,}
- **Unique Products:** {stats['unique_products']:,}

## 🔍 Key Insights
[To be filled based on analysis results]

## 📈 Recommendations
[To be filled based on analysis results]

---
*Generated automatically by Sales EDA Pipeline*
"""
    
    # Save report
    with open('../reports/executive_summary.md', 'w') as f:
        f.write(report)
    
    print("📋 Executive summary generated!")

if __name__ == "__main__":
    generate_executive_summary()
