from flask import jsonify, request
from services.file_processor import get_file_dataframe
from services.visualization import generate_chart_data

def init_visualization_routes(app):  # <- PASTIKAN NAMA FUNCTION INI
    @app.route('/visualize', methods=['POST'])
    def generate_visualization():
        try:
            data = request.json
            filename = data.get('filename', '')
            
            df = get_file_dataframe(filename, app.config['UPLOAD_FOLDER'])
            if df is None:
                return jsonify({'error': 'File tidak ditemukan'}), 404
            
            # Generate chart data
            chart_data = generate_chart_data(df)
            
            return jsonify({
                'success': True,
                'charts': chart_data,
                'message': 'Data visualisasi berhasil digenerate'
            })
            
        except Exception as e:
            return jsonify({'error': str(e)}), 500