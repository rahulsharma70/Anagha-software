# Quick Start Guide - Send Test Emails

## Using the Command Line Script

To send test emails using `info@anaghasafar.com`:

```bash
python3 send_test_anaghasafar.py
```

The script will:
1. Prompt you for the password for `info@anaghasafar.com`
2. Try common SMTP server configurations automatically:
   - `smtp.anaghasafar.com` (port 587 TLS)
   - `smtp.anaghasafar.com` (port 465 SSL)
   - `mail.anaghasafar.com` (port 587 TLS)
   - `mail.anaghasafar.com` (port 465 SSL)
3. Send test emails to:
   - rahulsharma70@gmail.com
   - info@uabiotech.co.in

## Using the Web Interface

1. Start the application:
   ```bash
   python3 app.py
   ```

2. Open browser: `http://localhost:5000`

3. Go to **⚙️ SMTP Settings** tab

4. Enter your SMTP configuration:
   - **SMTP Host**: `smtp.anaghasafar.com` (or `mail.anaghasafar.com`)
   - **SMTP Port**: `587` (for TLS) or `465` (for SSL)
   - **Username**: `info@anaghasafar.com`
   - **Password**: (your email password)
   - **Encryption**: `TLS` or `SSL`

5. Click **Test Connection** to verify settings

6. In the "Send Test Email" field, enter:
   ```
   rahulsharma70@gmail.com, info@uabiotech.co.in
   ```

7. Click **📧 Send Test Email**

## Common SMTP Settings for anaghasafar.com

If you're using a standard email hosting service, try these:

- **Host**: `smtp.anaghasafar.com` or `mail.anaghasafar.com`
- **Port**: `587` (TLS) or `465` (SSL)
- **Username**: `info@anaghasafar.com`
- **Encryption**: TLS (preferred) or SSL

If these don't work, check with your email hosting provider for the exact SMTP settings.

