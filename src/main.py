import pandas as pd
import numpy as np
import sys
import os
import argparse
from scipy import stats

def load_data(file_path):
    """Load data from CSV, Excel, or JSON file."""
    ext = os.path.splitext(file_path)[1].lower()
    try:
        if ext == '.csv':
            return pd.read_csv(file_path)
        elif ext in ['.xlsx', '.xls']:
            return pd.read_excel(file_path)
        elif ext == '.json':
            return pd.read_json(file_path)
        else:
            print(f"Unsupported file format: {ext}")
            sys.exit(1)
    except Exception as e:
        print(f"Error loading file: {e}")
        sys.exit(1)

def calculate_null_percentages(df):
    """Calculate percentage of null values for each column."""
    null_counts = df.isnull().sum()
    total_rows = len(df)
    null_percentages = (null_counts / total_rows) * 100
    return null_percentages

def get_data_types(df):
    """Get data types for each column."""
    return df.dtypes

def detect_outliers(df, method='iqr', threshold=1.5):
    """Detect outliers in numeric columns using IQR or Z-score method."""
    outliers = {}
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    
    for col in numeric_cols:
        col_data = df[col].dropna()
        if len(col_data) == 0:
            continue
            
        if method == 'iqr':
            Q1 = col_data.quantile(0.25)
            Q3 = col_data.quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            outlier_mask = (col_data < lower_bound) | (col_data > upper_bound)
        elif method == 'zscore':
            z_scores = np.abs(stats.zscore(col_data))
            outlier_mask = z_scores > threshold
        else:
            print(f"Unknown outlier detection method: {method}")
            sys.exit(1)
            
        outlier_indices = col_data[outlier_mask].index.tolist()
        outlier_values = col_data[outlier_mask].values.tolist()
        
        if outlier_indices:
            outliers[col] = {
                'count': len(outlier_indices),
                'percentage': (len(outlier_indices) / len(col_data)) * 100,
                'indices': outlier_indices,
                'values': outlier_values,
                'lower_bound': lower_bound if method == 'iqr' else None,
                'upper_bound': upper_bound if method == 'iqr' else None
            }
    
    return outliers

def format_output(df, null_percentages, data_types, outliers, show_indices=False):
    """Format and display the analysis results."""
    print("\n" + "="*80)
    print("DATASET ANALYSIS REPORT")
    print("="*80)
    print(f"Dataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
    print("="*80)
    
    # Null Percentages
    print("\n📊 NULL PERCENTAGES")
    print("-"*80)
    print(f"{'Column':<30} {'Null Count':<12} {'Null %':<10}")
    print("-"*80)
    for col in df.columns:
        null_count = df[col].isnull().sum()
        null_pct = null_percentages[col]
        print(f"{col:<30} {null_count:<12} {null_pct:.2f}%")
    
    # Data Types
    print("\n🔤 DATA TYPES")
    print("-"*80)
    print(f"{'Column':<30} {'Data Type':<20}")
    print("-"*80)
    for col in df.columns:
        print(f"{col:<30} {str(data_types[col]):<20}")
    
    # Outliers
    print("\n⚠️  OUTLIER ANALYSIS")
    print("-"*80)
    if not outliers:
        print("No outliers detected in numeric columns.")
    else:
        for col, info in outliers.items():
            print(f"\nColumn: {col}")
            print(f"  Outlier Count: {info['count']}")
            print(f"  Outlier Percentage: {info['percentage']:.2f}%")
            if info['lower_bound'] is not None:
                print(f"  Bounds: [{info['lower_bound']:.2f}, {info['upper_bound']:.2f}]")
            if show_indices:
                print(f"  Indices: {info['indices'][:10]}{'...' if len(info['indices']) > 10 else ''}")
                print(f"  Values: {info['values'][:10]}{'...' if len(info['values']) > 10 else ''}")
    
    print("\n" + "="*80)
    print("Analysis Complete")
    print("="*80)

def main():
    parser = argparse.ArgumentParser(
        description='Analyze dataset for null percentages, data types, and outliers.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python dataset_analyzer.py data.csv
  python dataset_analyzer.py data.xlsx --method zscore --threshold 3
  python dataset_analyzer.py data.json --show-indices
        """
    )
    
    parser.add_argument('file_path', help='Path to the dataset file (CSV, Excel, or JSON)')
    parser.add_argument('--method', choices=['iqr', 'zscore'], default='iqr',
                       help='Outlier detection method (default: iqr)')
    parser.add_argument('--threshold', type=float, default=1.5,
                       help='Threshold for outlier detection (IQR multiplier or Z-score cutoff, default: 1.5)')
    parser.add_argument('--show-indices', action='store_true',
                       help='Show outlier indices and values')
    
    args = parser.parse_args()
    
    # Validate threshold
    if args.threshold <= 0:
        print("Error: Threshold must be positive.")
        sys.exit(1)
    
    # Load data
    df = load_data(args.file_path)
    
    if df.empty:
        print("Error: Dataset is empty.")
        sys.exit(1)
    
    # Perform analysis
    null_percentages = calculate_null_percentages(df)
    data_types = get_data_types(df)
    outliers = detect_outliers(df, method=args.method, threshold=args.threshold)
    
    # Display results
    format_output(df, null_percentages, data_types, outliers, show_indices=args.show_indices)

if __name__ == "__main__":
    main()