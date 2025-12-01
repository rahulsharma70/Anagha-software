#!/usr/bin/env python3
"""
Send test emails using anaghasafar.com with provided configuration
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# Email addresses to send to
RECIPIENTS = [
    'rahulsharma70@gmail.com',
    'info@uabiotech.co.in'
]

# SMTP Configuration
SMTP_CONFIG = {
    'host': 'mail.anaghasafar.com',
    'port': 465,
    'username': 'info@anaghasafar.com',
    'password': 'Uabiotech*2309',
    'encryption': 'SSL'  # Port 465 uses SSL
}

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
            <body style="font-family: Arial, sans-serif; padding: 20px; background-color: #f5f5f5;">
                <div style="max-width: 600px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                    <h2 style="color: #667eea; margin-bottom: 20px;">✅ Test Email Successful!</h2>
                    <p style="font-size: 16px; line-height: 1.6; color: #333;">
                        This is a test email from your SMTP Bulk Email Client.
                    </p>
                    <p style="font-size: 16px; line-height: 1.6; color: #333;">
                        If you received this email, your SMTP configuration is working correctly.
                    </p>
                    <hr style="border: none; border-top: 1px solid #e0e0e0; margin: 30px 0;">
                    <p style="color: #666; font-size: 12px; margin: 0;">
                        <strong>Sent at:</strong> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}<br>
                        <strong>From:</strong> {smtp_config['username']}<br>
                        <strong>Domain:</strong> anaghasafar.com
                    </p>
                </div>
            </body>
        </html>
        '''
        
        text_body = f'''Test Email Successful!

This is a test email from your SMTP Bulk Email Client.

If you received this email, your SMTP configuration is working correctly.

Sent at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
From: {smtp_config['username']}
Domain: anaghasafar.com
        '''
        
        msg.attach(MIMEText(text_body, 'plain'))
        msg.attach(MIMEText(html_body, 'html'))
        
        # Connect and send using SSL (port 465)
        print(f"    Connecting to {smtp_config['host']}:{smtp_config['port']} using SSL...", end=" ")
        context = ssl.create_default_context()
        server = smtplib.SMTP_SSL(smtp_config['host'], smtp_config['port'], context=context)
        print("Connected!")
        
        print(f"    Authenticating as {smtp_config['username']}...", end=" ")
        server.login(smtp_config['username'], smtp_config['password'])
        print("Authenticated!")
        
        print(f"    Sending email to {recipient_email}...", end=" ")
        server.send_message(msg)
        server.quit()
        print("Sent!")
        
        return {'success': True}
    except smtplib.SMTPAuthenticationError as e:
        return {'success': False, 'error': f'Authentication failed: {str(e)}'}
    except smtplib.SMTPConnectError as e:
        return {'success': False, 'error': f'Connection failed: {str(e)}'}
    except Exception as e:
        return {'success': False, 'error': str(e)}

def main():
    print("📧 SMTP Test Email Sender - anaghasafar.com")
    print("=" * 60)
    print(f"From: {SMTP_CONFIG['username']}")
    print(f"SMTP Server: {SMTP_CONFIG['host']}:{SMTP_CONFIG['port']} ({SMTP_CONFIG['encryption']})")
    print(f"Recipients: {', '.join(RECIPIENTS)}")
    print("=" * 60)
    print()
    
    # Send emails to all recipients
    results = []
    for recipient in RECIPIENTS:
        print(f"📧 Sending to {recipient}...")
        result = send_test_email(SMTP_CONFIG, recipient)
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
        print("\nFailed emails:")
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

