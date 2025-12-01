# Additional routes for file attachments
from flask import request, jsonify
import os
from werkzeug.utils import secure_filename

ALLOWED_ATTACHMENT_EXTENSIONS = {'pdf', 'doc', 'docx', 'jpg', 'jpeg', 'png', 'gif', 'bmp', 'txt', 'xlsx', 'xls', 'csv'}

def allowed_attachment_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_ATTACHMENT_EXTENSIONS

@app.route('/api/attachments/upload', methods=['POST'])
def upload_attachment():
    """Upload attachment files"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_attachment_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join('attachments', filename)
            file.save(filepath)
            
            global email_attachments
            if filepath not in email_attachments:
                email_attachments.append(filepath)
            
            return jsonify({
                'success': True,
                'filename': filename,
                'filepath': filepath,
                'attachments_count': len(email_attachments)
            })
        else:
            return jsonify({'error': 'File type not allowed. Allowed: PDF, Word, Images, Excel, CSV, TXT'}), 400
    except Exception as e:
        return jsonify({'error': f'Error uploading file: {str(e)}'}), 500

@app.route('/api/attachments/list', methods=['GET'])
def list_attachments():
    """Get list of uploaded attachments"""
    global email_attachments
    attachments_info = []
    for filepath in email_attachments:
        if os.path.exists(filepath):
            filename = os.path.basename(filepath)
            size = os.path.getsize(filepath)
            attachments_info.append({
                'filename': filename,
                'filepath': filepath,
                'size': size,
                'size_mb': round(size / (1024 * 1024), 2)
            })
    return jsonify({'attachments': attachments_info})

@app.route('/api/attachments/remove', methods=['POST'])
def remove_attachment():
    """Remove an attachment"""
    try:
        data = request.json
        filepath = data.get('filepath')
        
        global email_attachments
        if filepath in email_attachments:
            email_attachments.remove(filepath)
            # Optionally delete the file
            if os.path.exists(filepath) and data.get('delete_file', False):
                os.remove(filepath)
            
            return jsonify({
                'success': True,
                'message': 'Attachment removed',
                'attachments_count': len(email_attachments)
            })
        else:
            return jsonify({'error': 'Attachment not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Error removing attachment: {str(e)}'}), 500

@app.route('/api/attachments/clear', methods=['POST'])
def clear_attachments():
    """Clear all attachments"""
    try:
        global email_attachments
        email_attachments = []
        return jsonify({'success': True, 'message': 'All attachments cleared'})
    except Exception as e:
        return jsonify({'error': f'Error clearing attachments: {str(e)}'}), 500

