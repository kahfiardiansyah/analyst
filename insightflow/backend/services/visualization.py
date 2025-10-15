import pandas as pd
import numpy as np
from utils.helpers import convert_numpy_types

def generate_chart_data(df):
    """Generate data untuk visualisasi chart"""
    chart_data = {}
    
    # Chart untuk numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        chart_data['histograms'] = {}
        for col in numeric_cols[:3]:  # Maksimal 3 kolom
            hist, bins = np.histogram(df[col].dropna(), bins=10)
            chart_data['histograms'][col] = {
                'labels': [f"{bins[i]:.1f}-{bins[i+1]:.1f}" for i in range(len(hist))],
                'data': hist.tolist()
            }
    
    # Chart untuk categorical columns  
    categorical_cols = df.select_dtypes(include=['object']).columns
    if len(categorical_cols) > 0:
        chart_data['barcharts'] = {}
        for col in categorical_cols[:3]:
            value_counts = df[col].value_counts().head(10)
            chart_data['barcharts'][col] = {
                'labels': value_counts.index.tolist(),
                'data': value_counts.values.tolist()
            }
    
    # Correlation heatmap data
    if len(numeric_cols) > 1:
        correlation_matrix = df[numeric_cols].corr()
        chart_data['correlation'] = {
            'labels': numeric_cols.tolist(),
            'data': convert_numpy_types(correlation_matrix.values.tolist())
        }
    
    return chart_data