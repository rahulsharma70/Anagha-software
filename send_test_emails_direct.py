#!/usr/bin/env python3
"""
Direct test script to add emails and send test emails
Uses the existing SMTP config and sends directly
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json
import os

# Test email addresses
test_emails = [
    "rahulsharma70@gmail.com",
    "tapusi1943@gmail.com",
    "alaysharma17@gmail.com",
    "info@uabiotech.in",
    "anagha@anagha.solutions"
]

# Load SMTP config
def load_smtp_config():
    from cryptography.fernet import Fernet
    
    config_file = 'config/smtp_config.json'
    if not os.path.exists(config_file):
        print("❌ SMTP configuration not found!")
        return None
    
    with open(config_file, 'r') as f:
        config = json.load(f)
    
    # Decrypt password
    key_file = 'config/encryption.key'
    if os.path.exists(key_file):
        with open(key_file, 'rb') as f:
            key = f.read()
        cipher = Fernet(key)
        config['password'] = cipher.decrypt(config['password'].encode()).decode()
    
    return config

def send_test_email(config, recipient_email):
    """Send a test email"""
    try:
        # Prepare email
        msg = MIMEMultipart('alternative')
        msg['Subject'] = 'Test Email from Anagha Solutions Email Client'
        msg['From'] = config['username']
        msg['To'] = recipient_email
        
        # HTML body
        html_body = f'''
        <html>
            <body style="font-family: Arial, sans-serif; padding: 20px; background-color: #f5f5f5;">
                <div style="max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                    <h2 style="color: #6366f1; margin-bottom: 20px;">✅ Test Email Successful!</h2>
                    <p style="font-size: 16px; line-height: 1.6; color: #333;">
                        This is a test email from Anagha Solutions Email Client.
                    </p>
                    <p style="font-size: 16px; line-height: 1.6; color: #333;">
                        If you received this email, the system is working correctly.
                    </p>
                    <hr style="border: none; border-top: 1px solid #e0e0e0; margin: 30px 0;">
                    <p style="color: #666; font-size: 12px; margin: 0;">
                        <strong>Sent at:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}<br>
                        <strong>From:</strong> {config['username']}<br>
                        <strong>Domain:</strong> anaghasafar.com
                    </p>
                </div>
            </body>
        </html>
        '''
        
        text_body = f'''Test Email Successful!

This is a test email from Anagha Solutions Email Client.

If you received this email, the system is working correctly.

Sent at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
From: {config['username']}
Domain: anaghasafar.com
        '''
        
        msg.attach(MIMEText(text_body, 'plain'))
        msg.attach(MIMEText(html_body, 'html'))
        
        # Connect and send using SSL (port 465)
        smtp_host = config['host']
        smtp_port = int(config['port'])
        encryption = config['encryption'].upper()
        
        print(f"    Connecting to {smtp_host}:{smtp_port} using {encryption}...", end=" ")
        
        if encryption == 'SSL':
            context = ssl.create_default_context()
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, context=context)
        else:  # TLS
            server = smtplib.SMTP(smtp_host, smtp_port)
            server.starttls(context=ssl.create_default_context())
        
        print("Connected!")
        print(f"    Authenticating as {config['username']}...", end=" ")
        server.login(config['username'], config['password'])
        print("Authenticated!")
        print(f"    Sending email to {recipient_email}...", end=" ")
        server.send_message(msg)
        server.quit()
        print("Sent!")
        
        return {'success': True}
    except Exception as e:
        return {'success': False, 'error': str(e)}

def main():
    print("=" * 60)
    print("🧪 Testing Email Sending")
    print("=" * 60)
    print()
    
    # Load SMTP config
    print("📧 Loading SMTP configuration...")
    config = load_smtp_config()
    if not config:
        return
    
    print(f"✅ Configuration loaded:")
    print(f"   Host: {config['host']}")
    print(f"   Port: {config['port']}")
    print(f"   Username: {config['username']}")
    print()
    
    print(f"Sending test emails to {len(test_emails)} recipients...")
    print()
    
    # Send emails
    results = []
    for recipient in test_emails:
        print(f"📧 Sending to {recipient}...")
        result = send_test_email(config, recipient)
        results.append((recipient, result))
        
        if result['success']:
            print(f"   ✅ Success!\n")
        else:
            print(f"   ❌ Failed: {result['error']}\n")
    
    print("=" * 60)
    print("Summary:")
    success_count = sum(1 for _, r in results if r['success'])
    print(f"✅ Sent: {success_count}/{len(results)}")
    print(f"❌ Failed: {len(results) - success_count}/{len(results)}")
    
    if success_count < len(results):
        print()
        print("Failed emails:")
        for recipient, result in results:
            if not result['success']:
                print(f"  - {recipient}: {result['error']}")
    else:
        print("\n🎉 All test emails sent successfully!")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

