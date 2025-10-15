import pandas as pd
import numpy as np
from utils.helpers import convert_numpy_types

def analyze_dataframe(df):  # <- PASTIKAN NAMA INI
    """Fungsi untuk analisis data lengkap"""
    analysis = {
        'basic_info': {
            'rows': len(df),
            'columns': len(df.columns),
            'memory_usage': int(df.memory_usage(deep=True).sum()),
            'duplicated_rows': int(df.duplicated().sum())
        },
        'data_quality': {
            'missing_values': df.isnull().sum().astype(int).to_dict(),
            'missing_percentage': (df.isnull().sum() / len(df) * 100).round(2).astype(float).to_dict(),
            'complete_cases': int(len(df.dropna()))
        },
        'statistical_summary': {},
        'column_types': df.dtypes.astype(str).to_dict()
    }
    
    # Statistical summary untuk numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        numeric_stats = df[numeric_cols].describe()
        # Convert semua values ke native Python types
        analysis['statistical_summary']['numeric'] = {
            col: {
                stat: convert_numpy_types(numeric_stats.loc[stat, col])
                for stat in numeric_stats.index
            }
            for col in numeric_cols
        }
    
    # Info untuk categorical columns
    categorical_cols = df.select_dtypes(include=['object']).columns
    if len(categorical_cols) > 0:
        categorical_info = {}
        for col in categorical_cols:
            mode_values = df[col].mode()
            top_value = mode_values.iloc[0] if len(mode_values) > 0 else 'N/A'
            top_count = int((df[col] == top_value).sum()) if len(mode_values) > 0 else 0
            
            categorical_info[col] = {
                'unique_values': int(df[col].nunique()),
                'top_value': str(top_value),
                'top_count': top_count
            }
        analysis['statistical_summary']['categorical'] = categorical_info
    
    return analysis

def handle_analysis_question(df, question):  # <- PASTIKAN NAMA INI
    """Handle different types of analysis questions"""
    question_lower = question.lower()
    
    if 'missing' in question_lower:
        missing_data = df.isnull().sum()
        return {
            'question': question,
            'answer': 'Analisis Missing Values:',
            'data': missing_data[missing_data > 0].astype(int).to_dict(),
            'type': 'missing_values'
        }
    elif 'duplikat' in question_lower or 'duplicate' in question_lower:
        duplicates = df[df.duplicated()]
        return {
            'question': question,
            'answer': f'Ditemukan {len(duplicates)} baris duplikat',
            'data': convert_numpy_types(duplicates.head(5).to_dict('records')),
            'type': 'duplicates'
        }
    elif 'statistik' in question_lower or 'statistic' in question_lower:
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            stats_data = df[numeric_cols].describe()
            stats_dict = {
                col: {
                    stat: convert_numpy_types(stats_data.loc[stat, col])
                    for stat in stats_data.index
                }
                for col in numeric_cols
            }
            return {
                'question': question,
                'answer': 'Statistik Deskriptif untuk kolom numerik:',
                'data': stats_dict,
                'type': 'statistics'
            }
        else:
            return {
                'question': question,
                'answer': 'Tidak ada kolom numerik dalam dataset',
                'data': {},
                'type': 'info'
            }
    elif 'tipe' in question_lower or 'type' in question_lower:
        return {
            'question': question,
            'answer': 'Tipe Data Kolom:',
            'data': df.dtypes.astype(str).to_dict(),
            'type': 'data_types'
        }
    else:
        return {
            'question': question,
            'answer': 'Gunakan fitur AI analysis untuk pertanyaan kompleks! 🚀',
            'type': 'info'
        }