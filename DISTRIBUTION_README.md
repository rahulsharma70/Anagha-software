# SMTP Bulk Email Client - Distribution Package

## 📦 What's Included

This package contains everything needed to run the SMTP Bulk Email Client on Windows, macOS, or Linux.

## 🚀 Quick Start

### Windows Users:
1. Double-click **START.bat**
2. Wait for dependencies to install (first time only)
3. Open your browser to: **http://localhost:5000**

### macOS/Linux Users:
1. Open Terminal in this folder
2. Run: `./START.sh`
3. Open your browser to: **http://localhost:5000**

## ⚙️ Configuration

### SMTP Settings (Pre-configured for anaghasafar.com)

The application comes with SMTP settings pre-configured:
- **Server**: mail.anaghasafar.com
- **Port**: 465 (SSL)
- **Username**: info@anaghasafar.com
- **Password**: (stored securely, encrypted)

To change settings:
1. Go to **⚙️ SMTP Settings** tab
2. Update your SMTP configuration
3. Click **Save Configuration**

## 📧 Sending Emails

### Step 1: Import Data
- Upload a CSV or Excel file with columns:
  - `email` (required)
  - `name` (recommended)
  - Additional columns can be used as template variables

### Step 2: Compose Email
- Use variables like `{{name}}`, `{{email}}` in your template
- Supports HTML and plain text

### Step 3: Send
- **Minimum delay**: 120 seconds (2 minutes) between emails
- This is enforced to prevent spam detection
- Use Start/Pause/Stop controls as needed

## 📊 Features

✅ CSV/Excel file import  
✅ HTML email templates with variables  
✅ Secure SMTP credential storage  
✅ Real-time progress tracking  
✅ Comprehensive logging  
✅ Export logs to CSV  
✅ Start/Pause/Stop controls  

## 📁 Folder Structure

When you run the application, these folders are created:

- **uploads/** - Place your CSV/Excel files here
- **logs/** - Email sending logs (sent.csv, failed.csv)
- **config/** - SMTP settings (encrypted)

## 🔒 Security

- SMTP passwords are encrypted using industry-standard encryption
- All data is stored locally on your computer
- No data is sent to external servers (except your SMTP server)

## ⚠️ Important Notes

1. **Minimum Delay**: The application enforces a minimum 120-second delay between emails to prevent spam detection. This cannot be reduced.

2. **SMTP Limits**: Check with your email provider for daily sending limits.

3. **First Run**: The first time you run the application, it will:
   - Install Python dependencies (if needed)
   - Create necessary folders
   - Set up encryption keys

## 🐛 Troubleshooting

### Port 5000 already in use
- Close other applications using port 5000
- Or modify `app.py` to use a different port

### SMTP Connection Failed
- Verify your SMTP settings
- Check firewall/antivirus settings
- Ensure your email provider allows SMTP access

### Import Error
- Ensure CSV/Excel file has an `email` column
- Check file format (CSV or .xlsx)

## 📞 Support

For issues or questions:
1. Check the logs in the `logs/` folder
2. Review error messages in the application
3. Verify SMTP settings are correct

## 📝 License

This software is provided as-is for your use.

---

**Version**: 1.0  
**Last Updated**: 2024

