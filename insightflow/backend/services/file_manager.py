# backend/services/file_manager.py
import json
import os
from datetime import datetime

class FileManager:
    def __init__(self, metadata_file='data/file_metadata.json'):
        self.metadata_file = metadata_file
        self.ensure_data_directory()
        self.load_metadata()
    
    def ensure_data_directory(self):
        """Create data directory if not exists"""
        os.makedirs('data', exist_ok=True)
    
    def load_metadata(self):
        """Load file metadata from JSON"""
        try:
            if os.path.exists(self.metadata_file):
                with open(self.metadata_file, 'r', encoding='utf-8') as f:
                    self.metadata = json.load(f)
                print(f"📂 Loaded metadata: {len(self.metadata.get('files', []))} files")
            else:
                self.metadata = {'files': []}
                self.save_metadata()
                print("📂 Created new metadata file")
        except Exception as e:
            print(f"❌ Error loading metadata: {e}")
            self.metadata = {'files': []}
    
    def save_metadata(self):
        """Save file metadata to JSON"""
        try:
            with open(self.metadata_file, 'w', encoding='utf-8') as f:
                json.dump(self.metadata, f, indent=2, ensure_ascii=False)
            print("💾 Metadata saved")
        except Exception as e:
            print(f"❌ Error saving metadata: {e}")
            raise e
    
    def add_file(self, file_info):
        """Add file to metadata"""
        try:
            file_info['id'] = len(self.metadata['files']) + 1
            file_info['created_at'] = datetime.now().isoformat()
            file_info['status'] = 'processed'
            
            self.metadata['files'].append(file_info)
            self.save_metadata()
            
            print(f"✅ File added to metadata: {file_info['original_name']} (ID: {file_info['id']})")
            return file_info
            
        except Exception as e:
            print(f"❌ Error adding file to metadata: {e}")
            raise e
    
    def get_file(self, file_id):
        """Get file info by ID"""
        try:
            for file in self.metadata['files']:
                if file['id'] == file_id:
                    return file
            return None
        except Exception as e:
            print(f"❌ Error getting file: {e}")
            return None
    
    def list_files(self):
        """List all uploaded files"""
        try:
            files = self.metadata.get('files', [])
            # Return basic info only for listing
            basic_files = []
            for file in files:
                basic_files.append({
                    'id': file['id'],
                    'original_name': file['original_name'],
                    'upload_time': file['upload_time'],
                    'row_count': file.get('row_count', 0),
                    'column_count': file.get('column_count', 0),
                    'file_size_mb': file.get('file_size_mb', 0)
                })
            return basic_files
        except Exception as e:
            print(f"❌ Error listing files: {e}")
            return []
    
    def delete_file(self, file_id):
        """Delete file from metadata and filesystem"""
        try:
            file_info = self.get_file(file_id)
            if not file_info:
                return False
            
            # Remove from filesystem
            if os.path.exists(file_info['filepath']):
                os.remove(file_info['filepath'])
            
            # Remove from metadata
            self.metadata['files'] = [f for f in self.metadata['files'] if f['id'] != file_id]
            self.save_metadata()
            
            print(f"🗑️ File deleted: {file_info['original_name']}")
            return True
            
        except Exception as e:
            print(f"❌ Error deleting file: {e}")
            return False