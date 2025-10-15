from flask import jsonify

def validate_file_upload(file):
    """Validasi file upload"""
    if not file:
        return jsonify({'error': 'No file uploaded'}), 400
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    allowed_extensions = {'csv', 'xlsx', 'xls'}
    if not ('.' in file.filename and 
            file.filename.rsplit('.', 1)[1].lower() in allowed_extensions):
        return jsonify({'error': 'Hanya file CSV atau Excel yang didukung'}), 400
    
    return None  # No error