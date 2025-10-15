# backend/services/file_processor.py
import os
import pandas as pd
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename

class FileProcessor:
    def __init__(self, upload_folder='uploads'):
        self.upload_folder = upload_folder
        self.processed_folder = os.path.join(upload_folder, 'processed')
        self.temp_folder = os.path.join(upload_folder, 'temp')
        self.ensure_directories()
    
    def ensure_directories(self):
        """Create necessary directories"""
        os.makedirs(self.upload_folder, exist_ok=True)
        os.makedirs(self.processed_folder, exist_ok=True)
        os.makedirs(self.temp_folder, exist_ok=True)
        print(f"📁 Directories ensured: {self.upload_folder}")
    
    def save_uploaded_file(self, file):
        """Save uploaded file with better organization"""
        try:
            # Generate unique filename
            file_id = str(uuid.uuid4())[:8]
            original_name = secure_filename(file.filename)
            file_extension = os.path.splitext(original_name)[1]
            
            filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file_id}{file_extension}"
            filepath = os.path.join(self.upload_folder, filename)
            
            # Save file
            file.save(filepath)
            print(f"💾 File saved: {filename}")
            
            return {
                'file_id': file_id,
                'filename': filename,
                'original_name': original_name,
                'filepath': filepath,
                'upload_time': datetime.now().isoformat(),
                'size': os.path.getsize(filepath)
            }
            
        except Exception as e:
            print(f"❌ Error saving file: {e}")
            raise e
    
    def process_file(self, file_info):
        """Process uploaded file and extract metadata"""
        try:
            print(f"🔍 Processing file: {file_info['filename']}")
            
            # Read file based on extension
            if file_info['filename'].endswith('.csv'):
                df = pd.read_csv(file_info['filepath'])
            elif file_info['filename'].endswith(('.xlsx', '.xls')):
                df = pd.read_excel(file_info['filepath'])
            else:
                raise ValueError("Unsupported file format. Only CSV and Excel files are supported.")
            
            # Extract file metadata
            file_info.update({
                'row_count': len(df),
                'column_count': len(df.columns),
                'columns': df.columns.tolist(),
                'data_types': df.dtypes.astype(str).to_dict(),
                'sample_data': df.head(3).to_dict('records'),  # First 3 rows for preview
                'file_size_mb': round(file_info['size'] / (1024 * 1024), 2)
            })
            
            # Move to processed folder
            processed_path = os.path.join(self.processed_folder, file_info['filename'])
            os.rename(file_info['filepath'], processed_path)
            file_info['filepath'] = processed_path
            
            print(f"✅ File processed: {file_info['row_count']} rows, {file_info['column_count']} columns")
            
            return file_info, df
            
        except Exception as e:
            # Move to temp folder if processing fails
            temp_path = os.path.join(self.temp_folder, file_info['filename'])
            if os.path.exists(file_info['filepath']):
                os.rename(file_info['filepath'], temp_path)
            print(f"❌ Error processing file: {e}")
            raise e
    
    def get_file_dataframe(self, filepath):
        """Load DataFrame from filepath"""
        try:
            if filepath.endswith('.csv'):
                return pd.read_csv(filepath)
            elif filepath.endswith(('.xlsx', '.xls')):
                return pd.read_excel(filepath)
            else:
                raise ValueError("Unsupported file format")
        except Exception as e:
            print(f"❌ Error loading file: {e}")
            raise e