from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import ssl
import json
import time
import threading
from datetime import datetime
from cryptography.fernet import Fernet
import base64
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['SECRET_KEY'] = os.urandom(24)

# Ensure directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('logs', exist_ok=True)
os.makedirs('config', exist_ok=True)
os.makedirs('attachments', exist_ok=True)

# Global state for email sending
sending_state = {
    'is_running': False,
    'is_paused': False,
    'current_index': 0,
    'total_count': 0,
    'sent_count': 0,
    'failed_count': 0,
    'current_recipient': None,
    'error_message': None
}

# Email data storage
email_data = []
email_template = {
    'subject': '',
    'html_body': '',
    'text_body': ''
}
email_attachments = []  # Store attachment file paths

# Encryption key management
def get_or_create_key():
    key_file = 'config/encryption.key'
    if os.path.exists(key_file):
        with open(key_file, 'rb') as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(key_file, 'wb') as f:
            f.write(key)
        return key

encryption_key = get_or_create_key()
cipher = Fernet(encryption_key)

def encrypt_data(data):
    return cipher.encrypt(data.encode()).decode()

def decrypt_data(encrypted_data):
    return cipher.decrypt(encrypted_data.encode()).decode()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Parse file
            if filename.endswith('.csv'):
                df = pd.read_csv(filepath)
            elif filename.endswith('.xlsx'):
                df = pd.read_excel(filepath)
            else:
                return jsonify({'error': 'Unsupported file format'}), 400
            
            # Validate required columns
            if 'email' not in df.columns:
                return jsonify({'error': 'CSV/Excel must contain an "email" column'}), 400
            
            # Convert to list of dictionaries
            global email_data
            new_data = df.to_dict('records')
            
            # Replace NaN with empty strings
            for record in new_data:
                for key, value in record.items():
                    if pd.isna(value):
                        record[key] = ''
            
            # Merge with existing data (avoid duplicates by email)
            existing_emails = {rec.get('email', '').lower() for rec in email_data}
            for record in new_data:
                email = record.get('email', '').lower()
                if email and email not in existing_emails:
                    email_data.append(record)
                    existing_emails.add(email)
            
            return jsonify({
                'success': True,
                'count': len(email_data),
                'added': len(new_data),
                'columns': list(df.columns),
                'preview': email_data[:20]  # First 20 rows for preview
            })
        except Exception as e:
            return jsonify({'error': f'Error parsing file: {str(e)}'}), 500
    
    return jsonify({'error': 'Invalid file'}), 400

@app.route('/api/emails/add-manual', methods=['POST'])
def add_manual_emails():
    """Add emails manually"""
    try:
        data = request.json
        emails_input = data.get('emails', '').strip()
        default_name = data.get('default_name', '')
        default_subject = data.get('default_subject', '')
        
        if not emails_input:
            return jsonify({'error': 'No emails provided'}), 400
        
        # Parse emails - support both newline and comma separated
        emails_list = []
        for line in emails_input.split('\n'):
            line = line.strip()
            if not line:
                continue
            # Split by comma if present
            for email in line.split(','):
                email = email.strip()
                if email:
                    emails_list.append(email)
        
        # Validate and add emails
        global email_data
        existing_emails = {rec.get('email', '').lower() for rec in email_data}
        added_count = 0
        skipped_count = 0
        
        import re
        email_pattern = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
        
        for email in emails_list:
            email_lower = email.lower()
            # Validate email format
            if not email_pattern.match(email):
                skipped_count += 1
                continue
            
            # Skip if already exists
            if email_lower in existing_emails:
                skipped_count += 1
                continue
            
            # Create record
            record = {
                'email': email,
                'name': default_name if default_name else email.split('@')[0].title()
            }
            
            if default_subject:
                record['subject'] = default_subject
            
            email_data.append(record)
            existing_emails.add(email_lower)
            added_count += 1
        
        return jsonify({
            'success': True,
            'added': added_count,
            'skipped': skipped_count,
            'total': len(email_data),
            'preview': email_data[-20:] if len(email_data) > 20 else email_data  # Last 20 or all
        })
    except Exception as e:
        return jsonify({'error': f'Error adding emails: {str(e)}'}), 500

@app.route('/api/emails/clear', methods=['POST'])
def clear_all_emails():
    """Clear all email data"""
    try:
        global email_data
        count = len(email_data)
        email_data = []
        return jsonify({
            'success': True,
            'message': f'Cleared {count} records',
            'count': 0
        })
    except Exception as e:
        return jsonify({'error': f'Error clearing data: {str(e)}'}), 500

@app.route('/api/emails/list', methods=['GET'])
def list_emails():
    """Get current email data"""
    global email_data
    return jsonify({
        'count': len(email_data),
        'data': email_data,
        'preview': email_data[:20] if len(email_data) > 20 else email_data
    })

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ['csv', 'xlsx']

@app.route('/api/smtp/save', methods=['POST'])
def save_smtp_config():
    try:
        config = request.json
        required_fields = ['host', 'port', 'username', 'password', 'encryption']
        
        for field in required_fields:
            if field not in config:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Encrypt password
        config['password'] = encrypt_data(config['password'])
        
        # Save to file
        config_file = 'config/smtp_config.json'
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        return jsonify({'success': True, 'message': 'SMTP configuration saved'})
    except Exception as e:
        return jsonify({'error': f'Error saving config: {str(e)}'}), 500

@app.route('/api/smtp/load', methods=['GET'])
def load_smtp_config():
    try:
        config_file = 'config/smtp_config.json'
        if not os.path.exists(config_file):
            return jsonify({'config': None})
        
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        # Decrypt password
        if 'password' in config:
            config['password'] = decrypt_data(config['password'])
        
        return jsonify({'config': config})
    except Exception as e:
        return jsonify({'error': f'Error loading config: {str(e)}'}), 500

@app.route('/api/smtp/test', methods=['POST'])
def test_smtp_connection():
    try:
        config = request.json
        required_fields = ['host', 'port', 'username', 'password', 'encryption']
        
        for field in required_fields:
            if field not in config:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Test connection
        result = test_smtp(config)
        if result['success']:
            return jsonify({'success': True, 'message': 'SMTP connection successful'})
        else:
            return jsonify({'success': False, 'error': result['error']}), 400
    except Exception as e:
        return jsonify({'error': f'Error testing connection: {str(e)}'}), 500

@app.route('/api/smtp/send-test', methods=['POST'])
def send_test_email():
    try:
        data = request.json
        config = data.get('config')
        test_emails = data.get('emails', [])
        
        if not config:
            # Try to load from saved config
            config_file = 'config/smtp_config.json'
            if not os.path.exists(config_file):
                return jsonify({'error': 'No SMTP configuration found. Please configure SMTP settings first.'}), 400
            
            with open(config_file, 'r') as f:
                config = json.load(f)
            config['password'] = decrypt_data(config['password'])
        
        if not test_emails:
            return jsonify({'error': 'No test email addresses provided'}), 400
        
        required_fields = ['host', 'port', 'username', 'password', 'encryption']
        for field in required_fields:
            if field not in config:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Send test email to each address
        results = []
        for email in test_emails:
            test_recipient = {
                'email': email.strip(),
                'name': 'Test Recipient'
            }
            
            test_template = {
                'subject': 'Test Email from SMTP Bulk Email Client',
                'html_body': '''
                <html>
                    <body style="font-family: Arial, sans-serif; padding: 20px;">
                        <h2 style="color: #667eea;">✅ Test Email Successful!</h2>
                        <p>This is a test email from your SMTP Bulk Email Client.</p>
                        <p>If you received this email, your SMTP configuration is working correctly.</p>
                        <hr>
                        <p style="color: #666; font-size: 12px;">
                            Sent at: {{timestamp}}<br>
                            From: {{sender}}
                        </p>
                    </body>
                </html>
                ''',
                'text_body': 'Test Email Successful!\n\nThis is a test email from your SMTP Bulk Email Client.\n\nIf you received this email, your SMTP configuration is working correctly.'
            }
            
            # Replace variables in template
            test_template['html_body'] = test_template['html_body'].replace('{{timestamp}}', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            test_template['html_body'] = test_template['html_body'].replace('{{sender}}', config['username'])
            
            result = send_email(config, test_recipient, test_template, 0)
            results.append({
                'email': email.strip(),
                'success': result['success'],
                'error': result.get('error') if not result['success'] else None
            })
        
        success_count = sum(1 for r in results if r['success'])
        return jsonify({
            'success': True,
            'message': f'Test emails sent: {success_count}/{len(results)} successful',
            'results': results
        })
    except Exception as e:
        return jsonify({'error': f'Error sending test email: {str(e)}'}), 500

def test_smtp(config):
    try:
        smtp_host = config['host']
        smtp_port = int(config['port'])
        username = config['username']
        password = config['password']
        encryption = config['encryption'].upper()
        
        if encryption == 'SSL':
            context = ssl.create_default_context()
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, context=context)
        else:  # TLS
            server = smtplib.SMTP(smtp_host, smtp_port)
            server.starttls(context=ssl.create_default_context())
        
        server.login(username, password)
        server.quit()
        
        return {'success': True}
    except Exception as e:
        return {'success': False, 'error': str(e)}

@app.route('/api/template/save', methods=['POST'])
def save_template():
    try:
        global email_template
        email_template = request.json
        return jsonify({'success': True, 'message': 'Template saved'})
    except Exception as e:
        return jsonify({'error': f'Error saving template: {str(e)}'}), 500

@app.route('/api/template/load', methods=['GET'])
def load_template():
    return jsonify({'template': email_template})

def replace_variables(text, data):
    """Replace {{variable}} with actual values from data dictionary"""
    if not text:
        return text
    
    result = text
    for key, value in data.items():
        placeholder = f'{{{{{key}}}}}'
        result = result.replace(placeholder, str(value))
    
    return result

def send_email(config, recipient_data, template, delay=0, attachments=None):
    """Send a single email with optional attachments"""
    try:
        smtp_host = config['host']
        smtp_port = int(config['port'])
        username = config['username']
        password = config['password']
        encryption = config['encryption'].upper()
        
        # Prepare email - use 'mixed' if attachments, 'alternative' if no attachments
        if attachments:
            msg = MIMEMultipart('mixed')
        else:
            msg = MIMEMultipart('alternative')
        
        # Replace variables in subject and body
        subject = replace_variables(template['subject'], recipient_data)
        html_body = replace_variables(template['html_body'], recipient_data)
        text_body = replace_variables(template['text_body'], recipient_data)
        
        msg['Subject'] = subject
        msg['From'] = username
        msg['To'] = recipient_data.get('email', '')
        
        # If we have attachments, wrap body in alternative part
        if attachments:
            body_msg = MIMEMultipart('alternative')
            if html_body:
                body_msg.attach(MIMEText(html_body, 'html'))
            if text_body:
                body_msg.attach(MIMEText(text_body, 'plain'))
            msg.attach(body_msg)
        else:
            # Add body directly if no attachments
            if html_body:
                msg.attach(MIMEText(html_body, 'html'))
            if text_body:
                msg.attach(MIMEText(text_body, 'plain'))
        
        # Add attachments if provided
        if attachments:
            for attachment_path in attachments:
                if os.path.exists(attachment_path):
                    try:
                        with open(attachment_path, 'rb') as f:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(f.read())
                            encoders.encode_base64(part)
                            
                            filename = os.path.basename(attachment_path)
                            part.add_header(
                                'Content-Disposition',
                                f'attachment; filename= {filename}'
                            )
                            msg.attach(part)
                    except Exception as e:
                        print(f"Warning: Could not attach {attachment_path}: {e}")
        
        # Connect and send
        if encryption == 'SSL':
            context = ssl.create_default_context()
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, context=context)
        else:  # TLS
            server = smtplib.SMTP(smtp_host, smtp_port)
            server.starttls(context=ssl.create_default_context())
        
        server.login(username, password)
        server.send_message(msg)
        server.quit()
        
        return {'success': True}
    except Exception as e:
        return {'success': False, 'error': str(e)}

def log_email(recipient_data, status, error=None):
    """Log email sending result"""
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'email': recipient_data.get('email', ''),
        'name': recipient_data.get('name', ''),
        'status': status,
        'error': error or ''
    }
    
    log_file = 'logs/sent.csv' if status == 'sent' else 'logs/failed.csv'
    file_exists = os.path.exists(log_file)
    
    df = pd.DataFrame([log_entry])
    df.to_csv(log_file, mode='a', header=not file_exists, index=False)

def send_emails_worker(config, template, delay_seconds, attachments=None):
    """Worker thread for sending emails"""
    global sending_state, email_data
    
    sending_state['total_count'] = len(email_data)
    sending_state['sent_count'] = 0
    sending_state['failed_count'] = 0
    
    for i, recipient in enumerate(email_data):
        # Check if paused or stopped
        while sending_state['is_paused'] and sending_state['is_running']:
            time.sleep(0.5)
        
        if not sending_state['is_running']:
            break
        
        sending_state['current_index'] = i
        sending_state['current_recipient'] = recipient.get('email', 'Unknown')
        sending_state['error_message'] = None
        
        # Send email with attachments
        result = send_email(config, recipient, template, delay_seconds, attachments)
        
        if result['success']:
            sending_state['sent_count'] += 1
            log_email(recipient, 'sent')
        else:
            sending_state['failed_count'] += 1
            sending_state['error_message'] = result.get('error', 'Unknown error')
            log_email(recipient, 'failed', result.get('error', 'Unknown error'))
        
        # Delay between emails (except for the last one) - minimum 120 seconds enforced
        if i < len(email_data) - 1:
            actual_delay = max(delay_seconds, 120)  # Ensure at least 120 seconds
            time.sleep(actual_delay)
    
    sending_state['is_running'] = False
    sending_state['is_paused'] = False

@app.route('/api/send/start', methods=['POST'])
def start_sending():
    try:
        global sending_state, email_data, email_template
        
        if not email_data or len(email_data) == 0:
            return jsonify({'error': 'No email data loaded. Please upload a CSV/Excel file or add emails manually first.'}), 400
        
        if sending_state['is_running']:
            return jsonify({'error': 'Sending already in progress'}), 400
        
        # Validate template
        if not email_template.get('subject') or not email_template.get('html_body'):
            return jsonify({'error': 'Email template is incomplete. Please compose and save your email template.'}), 400
        
        # Load SMTP config
        config_file = 'config/smtp_config.json'
        if not os.path.exists(config_file):
            return jsonify({'error': 'SMTP configuration not found. Please configure SMTP settings first.'}), 400
        
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        # Decrypt password
        config['password'] = decrypt_data(config['password'])
        
        # Get delay from request (minimum 120 seconds)
        delay_seconds = request.json.get('delay', 120)
        if delay_seconds < 120:
            delay_seconds = 120  # Enforce minimum 120 seconds (2 minutes)
        
        # Start sending
        sending_state['is_running'] = True
        sending_state['is_paused'] = False
        sending_state['current_index'] = 0
        
        # Get attachments
        global email_attachments
        attachments = email_attachments if email_attachments else None
        
        # Start worker thread
        thread = threading.Thread(
            target=send_emails_worker,
            args=(config, email_template, delay_seconds, attachments)
        )
        thread.daemon = True
        thread.start()
        
        return jsonify({'success': True, 'message': 'Sending started'})
    except Exception as e:
        sending_state['is_running'] = False
        return jsonify({'error': f'Error starting send: {str(e)}'}), 500

@app.route('/api/send/pause', methods=['POST'])
def pause_sending():
    sending_state['is_paused'] = True
    return jsonify({'success': True, 'message': 'Sending paused'})

@app.route('/api/send/resume', methods=['POST'])
def resume_sending():
    sending_state['is_paused'] = False
    return jsonify({'success': True, 'message': 'Sending resumed'})

@app.route('/api/send/stop', methods=['POST'])
def stop_sending():
    sending_state['is_running'] = False
    sending_state['is_paused'] = False
    return jsonify({'success': True, 'message': 'Sending stopped'})

@app.route('/api/send/status', methods=['GET'])
def get_send_status():
    return jsonify({
        'is_running': sending_state['is_running'],
        'is_paused': sending_state['is_paused'],
        'current_index': sending_state['current_index'],
        'total_count': sending_state['total_count'],
        'sent_count': sending_state['sent_count'],
        'failed_count': sending_state['failed_count'],
        'current_recipient': sending_state['current_recipient'],
        'error_message': sending_state['error_message']
    })

@app.route('/api/logs/sent', methods=['GET'])
def get_sent_logs():
    try:
        log_file = 'logs/sent.csv'
        if not os.path.exists(log_file):
            return jsonify({'logs': []})
        
        df = pd.read_csv(log_file)
        return jsonify({'logs': df.to_dict('records')})
    except Exception as e:
        return jsonify({'error': f'Error reading logs: {str(e)}'}), 500

@app.route('/api/logs/failed', methods=['GET'])
def get_failed_logs():
    try:
        log_file = 'logs/failed.csv'
        if not os.path.exists(log_file):
            return jsonify({'logs': []})
        
        df = pd.read_csv(log_file)
        return jsonify({'logs': df.to_dict('records')})
    except Exception as e:
        return jsonify({'error': f'Error reading logs: {str(e)}'}), 500

@app.route('/api/logs/export', methods=['GET'])
def export_logs():
    try:
        log_type = request.args.get('type', 'all')
        
        if log_type == 'sent':
            log_file = 'logs/sent.csv'
            if not os.path.exists(log_file):
                return jsonify({'error': 'No sent logs to export'}), 404
            return send_file(log_file, as_attachment=True, download_name='email_logs_sent.csv')
        elif log_type == 'failed':
            log_file = 'logs/failed.csv'
            if not os.path.exists(log_file):
                return jsonify({'error': 'No failed logs to export'}), 404
            return send_file(log_file, as_attachment=True, download_name='email_logs_failed.csv')
        else:
            # Merge both logs
            sent_df = pd.DataFrame()
            failed_df = pd.DataFrame()
            
            if os.path.exists('logs/sent.csv'):
                try:
                    sent_df = pd.read_csv('logs/sent.csv')
                except:
                    pass
            
            if os.path.exists('logs/failed.csv'):
                try:
                    failed_df = pd.read_csv('logs/failed.csv')
                except:
                    pass
            
            if sent_df.empty and failed_df.empty:
                return jsonify({'error': 'No logs to export'}), 404
            
            if not sent_df.empty and not failed_df.empty:
                merged_df = pd.concat([sent_df, failed_df], ignore_index=True)
            elif not sent_df.empty:
                merged_df = sent_df
            else:
                merged_df = failed_df
            
            export_file = 'logs/export_all.csv'
            merged_df.to_csv(export_file, index=False)
            return send_file(export_file, as_attachment=True, download_name='email_logs_all.csv')
    except Exception as e:
        return jsonify({'error': f'Error exporting logs: {str(e)}'}), 500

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

if __name__ == '__main__':
    import sys
    import socket
    
    # Try ports in order: 8080, 3000, 5001, 5000
    ports_to_try = [8080, 3000, 5001, 5000]
    port = None
    
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    else:
        for p in ports_to_try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            result = sock.connect_ex(('127.0.0.1', p))
            sock.close()
            if result != 0:  # Port is free
                port = p
                if p != 5000:
                    print(f"⚠️  Port 5000 is in use (likely AirPlay), using port {p} instead")
                break
        
        if port is None:
            port = 8080
            print("⚠️  All common ports busy, using port 8080")
    
    print(f"🚀 Starting Anagha Solutions Email Client")
    print(f"🌐 Server URL: http://localhost:{port}")
    print(f"📱 Network URL: http://0.0.0.0:{port}")
    print("")
    app.run(debug=True, host='0.0.0.0', port=port, use_reloader=False)

