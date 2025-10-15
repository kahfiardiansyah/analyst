# backend/routes/upload_routes.py
from flask import Blueprint, request, jsonify
from datetime import datetime
import os

from backend.services.file_processor import FileProcessor
from backend.services.file_manager import FileManager

# Initialize services
file_processor = FileProcessor()
file_manager = FileManager()

# Create Blueprint
upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/api/upload', methods=['POST'])
def upload_file():
    """Enhanced file upload endpoint"""
    try:
        if 'file' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No file uploaded'
            }), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({
                'success': False, 
                'error': 'No file selected'
            }), 400
        
        # Check file extension
        allowed_extensions = ['.csv', '.xlsx', '.xls']
        file_extension = os.path.splitext(file.filename)[1].lower()
        if file_extension not in allowed_extensions:
            return jsonify({
                'success': False,
                'error': f'File type not supported. Allowed: {", ".join(allowed_extensions)}'
            }), 400
        
        # Process file
        file_info = file_processor.save_uploaded_file(file)
        file_info, df = file_processor.process_file(file_info)
        
        # Store metadata
        saved_info = file_manager.add_file(file_info)
        
        return jsonify({
            'success': True,
            'message': 'File uploaded and processed successfully',
            'file_info': {
                'id': saved_info['id'],
                'original_name': saved_info['original_name'],
                'upload_time': saved_info['upload_time'],
                'row_count': saved_info['row_count'],
                'column_count': saved_info['column_count'],
                'file_size_mb': saved_info['file_size_mb']
            },
            'preview': {
                'columns': saved_info['columns'],
                'sample_data': saved_info['sample_data'],
                'data_types': saved_info['data_types']
            },
            'timestamp': datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Upload failed: {str(e)}'
        }), 500

@upload_bp.route('/api/files', methods=['GET'])
def list_files():
    """List all uploaded files"""
    try:
        files = file_manager.list_files()
        
        return jsonify({
            'success': True,
            'total_files': len(files),
            'files': files,
            'timestamp': datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Failed to list files: {str(e)}'
        }), 500

@upload_bp.route('/api/files/<int:file_id>', methods=['GET'])
def get_file_info(file_id):
    """Get specific file information"""
    try:
        file_info = file_manager.get_file(file_id)
        if not file_info:
            return jsonify({
                'success': False,
                'error': 'File not found'
            }), 404
        
        return jsonify({
            'success': True,
            'file': file_info,
            'timestamp': datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Failed to get file: {str(e)}'
        }), 500

@upload_bp.route('/api/files/<int:file_id>', methods=['DELETE'])
def delete_file(file_id):
    """Delete a file"""
    try:
        success = file_manager.delete_file(file_id)
        if not success:
            return jsonify({
                'success': False,
                'error': 'File not found'
            }), 404
        
        return jsonify({
            'success': True,
            'message': 'File deleted successfully',
            'timestamp': datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Failed to delete file: {str(e)}'
        }), 500