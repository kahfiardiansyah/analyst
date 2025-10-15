from flask import jsonify, request
from services.file_processor import get_file_dataframe
from services.data_analyzer import handle_analysis_question
from services.complex_analysis import handle_complex_question
from utils.helpers import convert_numpy_types

def init_analysis_routes(app):  # <- PASTIKAN NAMA FUNCTION INI
    @app.route('/analyze', methods=['POST'])
    def advanced_analyze():
        try:
            data = request.json
            question = data.get('question', '')
            filename = data.get('filename', '')
            
            df = get_file_dataframe(filename, app.config['UPLOAD_FOLDER'])
            if df is None:
                return jsonify({'error': 'File tidak ditemukan'}), 404
            
            # Gunakan COMPLEX ANALYSIS SYSTEM
            result = handle_complex_question(df, question)
            result = convert_numpy_types(result)
            
            return jsonify({'success': True, 'result': result})
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500