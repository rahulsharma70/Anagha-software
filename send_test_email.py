#!/usr/bin/env python3
"""
Quick script to send test emails
Usage: python send_test_email.py
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import sys

def send_test_email(smtp_config, recipient_email):
    """Send a test email"""
    try:
        # Prepare email
        msg = MIMEMultipart('alternative')
        msg['Subject'] = 'Test Email from SMTP Bulk Email Client'
        msg['From'] = smtp_config['username']
        msg['To'] = recipient_email
        
        # HTML body
        html_body = f'''
        <html>
            <body style="font-family: Arial, sans-serif; padding: 20px;">
                <h2 style="color: #667eea;">✅ Test Email Successful!</h2>
                <p>This is a test email from your SMTP Bulk Email Client.</p>
                <p>If you received this email, your SMTP configuration is working correctly.</p>
                <hr>
                <p style="color: #666; font-size: 12px;">
                    Sent at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}<br>
                    From: {smtp_config['username']}
                </p>
            </body>
        </html>
        '''
        
        text_body = f'''Test Email Successful!

This is a test email from your SMTP Bulk Email Client.

If you received this email, your SMTP configuration is working correctly.

Sent at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
From: {smtp_config['username']}
        '''
        
        msg.attach(MIMEText(text_body, 'plain'))
        msg.attach(MIMEText(html_body, 'html'))
        
        # Connect and send
        smtp_host = smtp_config['host']
        smtp_port = int(smtp_config['port'])
        encryption = smtp_config['encryption'].upper()
        
        if encryption == 'SSL':
            context = ssl.create_default_context()
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, context=context)
        else:  # TLS
            server = smtplib.SMTP(smtp_host, smtp_port)
            server.starttls(context=ssl.create_default_context())
        
        server.login(smtp_config['username'], smtp_config['password'])
        server.send_message(msg)
        server.quit()
        
        return {'success': True}
    except Exception as e:
        return {'success': False, 'error': str(e)}

def main():
    print("📧 SMTP Test Email Sender")
    print("=" * 50)
    print()
    
    # Get SMTP configuration
    print("Please enter your SMTP configuration:")
    smtp_config = {
        'host': input("SMTP Host (e.g., smtp.gmail.com): ").strip(),
        'port': input("SMTP Port (e.g., 587 for TLS, 465 for SSL): ").strip(),
        'username': input("Username/Email: ").strip(),
        'password': input("Password: ").strip(),
        'encryption': input("Encryption (TLS/SSL) [default: TLS]: ").strip() or 'TLS'
    }
    
    # Get recipient emails
    print()
    recipients_input = input("Enter recipient emails (comma-separated): ").strip()
    recipients = [email.strip() for email in recipients_input.split(',') if email.strip()]
    
    if not recipients:
        print("❌ No recipients provided!")
        sys.exit(1)
    
    print()
    print(f"Sending test emails to {len(recipients)} recipient(s)...")
    print()
    
    # Send emails
    results = []
    for recipient in recipients:
        print(f"Sending to {recipient}...", end=" ")
        result = send_test_email(smtp_config, recipient)
        results.append((recipient, result))
        
        if result['success']:
            print("✅ Success!")
        else:
            print(f"❌ Failed: {result['error']}")
    
    print()
    print("=" * 50)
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

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

