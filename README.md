# SMTP Bulk Email Client

A full-stack application for sending personalized bulk emails via SMTP, with support for CSV/Excel file imports, HTML templates, and comprehensive logging.

## Features

- 📁 Import email data from CSV or Excel (.xlsx) files
- 🔐 Secure SMTP credential storage (encrypted)
- 📧 HTML email templates with variable personalization ({{name}}, {{email}}, etc.)
- ⏱️ Configurable delay between emails (anti-spam)
- 📊 Real-time progress tracking
- 📝 Comprehensive logging (sent/failed emails)
- 🎨 Modern web-based UI
- ⏸️ Start/Pause/Stop sending controls

## Installation

1. Install Python 3.8 or higher
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start (Recommended)

**On macOS/Linux:**
```bash
./start.sh
```

**On Windows:**
```cmd
start.bat
```

The startup script will automatically:
- Create a virtual environment (if needed)
- Install all dependencies
- Create necessary directories
- Start the server

### Manual Start

1. Create a virtual environment (optional but recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Start the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://localhost:5000
```

3. Configure SMTP settings:
   - Enter your SMTP host, port, username, and password
   - Choose encryption (SSL/TLS)
   - Test the connection

4. Upload a CSV or Excel file with columns:
   - `name` (required)
   - `email` (required)
   - `subject` (optional, can be in template)
   - Additional custom fields for personalization

5. Compose your email template using variables like:
   - `{{name}}`
   - `{{email}}`
   - `{{custom_field}}`

6. Start sending emails with configurable delays

## File Format

Your CSV/Excel file should have at least these columns:
- `name`: Recipient's name
- `email`: Recipient's email address
- `subject`: Email subject (optional if set in template)
- Additional columns can be used as template variables

Example CSV:
```csv
name,email,subject,company
John Doe,john@example.com,Welcome,Acme Corp
Jane Smith,jane@example.com,Welcome,Tech Inc
```

## Security

SMTP credentials are encrypted and stored locally using the `cryptography` library. The encryption key is generated automatically on first run.

## License

MIT

# Anagha-software
