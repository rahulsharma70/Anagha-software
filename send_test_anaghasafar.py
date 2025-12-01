#!/usr/bin/env python3
"""
Send test emails using anaghasafar.com domain
Usage: python send_test_anaghasafar.py
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import sys

# Email addresses to send to
RECIPIENTS = [
    'rahulsharma70@gmail.com',
    'info@uabiotech.co.in'
]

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
                    From: {smtp_config['username']}<br>
                    Domain: anaghasafar.com
                </p>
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
        
        # Connect and send
        smtp_host = smtp_config['host']
        smtp_port = int(smtp_config['port'])
        encryption = smtp_config['encryption'].upper()
        
        print(f"    Connecting to {smtp_host}:{smtp_port} using {encryption}...", end=" ")
        
        if encryption == 'SSL':
            context = ssl.create_default_context()
            server = smtplib.SMTP_SSL(smtp_host, smtp_port, context=context)
        else:  # TLS
            server = smtplib.SMTP(smtp_host, smtp_port)
            server.starttls(context=ssl.create_default_context())
        
        print("Connected!")
        print(f"    Authenticating as {smtp_config['username']}...", end=" ")
        server.login(smtp_config['username'], smtp_config['password'])
        print("Authenticated!")
        print(f"    Sending email...", end=" ")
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

def try_smtp_configs(smtp_configs, password):
    """Try multiple SMTP configurations"""
    for config_name, config in smtp_configs.items():
        print(f"\n🔍 Trying: {config_name}")
        print(f"   Host: {config['host']}, Port: {config['port']}, Encryption: {config['encryption']}")
        
        test_config = config.copy()
        test_config['password'] = password
        
        # Test with first recipient
        result = send_test_email(test_config, RECIPIENTS[0])
        if result['success']:
            print(f"✅ Success with {config_name}!")
            return test_config
        else:
            print(f"❌ Failed: {result['error']}")
    
    return None

def main():
    print("📧 SMTP Test Email Sender - anaghasafar.com")
    print("=" * 60)
    print(f"From: info@anaghasafar.com")
    print(f"Recipients: {', '.join(RECIPIENTS)}")
    print()
    
    # Common SMTP server configurations to try
    smtp_configs = {
        'smtp.anaghasafar.com (TLS 587)': {
            'host': 'smtp.anaghasafar.com',
            'port': '587',
            'username': 'info@anaghasafar.com',
            'encryption': 'TLS'
        },
        'smtp.anaghasafar.com (SSL 465)': {
            'host': 'smtp.anaghasafar.com',
            'port': '465',
            'username': 'info@anaghasafar.com',
            'encryption': 'SSL'
        },
        'mail.anaghasafar.com (TLS 587)': {
            'host': 'mail.anaghasafar.com',
            'port': '587',
            'username': 'info@anaghasafar.com',
            'encryption': 'TLS'
        },
        'mail.anaghasafar.com (SSL 465)': {
            'host': 'mail.anaghasafar.com',
            'port': '465',
            'username': 'info@anaghasafar.com',
            'encryption': 'SSL'
        }
    }
    
    # Get password
    password = input(f"Enter password for info@anaghasafar.com: ").strip()
    if not password:
        print("❌ Password is required!")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Testing SMTP configurations...")
    print("=" * 60)
    
    # Try to find working configuration
    working_config = try_smtp_configs(smtp_configs, password)
    
    if not working_config:
        print("\n❌ None of the common SMTP configurations worked.")
        print("\nPlease check:")
        print("1. Your email hosting provider's documentation for SMTP settings")
        print("2. Common SMTP servers: smtp.anaghasafar.com, mail.anaghasafar.com")
        print("3. Common ports: 587 (TLS), 465 (SSL), 25 (unencrypted)")
        print("\nYou can also manually enter SMTP settings:")
        
        working_config = {
            'host': input("SMTP Host: ").strip(),
            'port': input("SMTP Port: ").strip(),
            'username': 'info@anaghasafar.com',
            'password': password,
            'encryption': input("Encryption (TLS/SSL): ").strip().upper() or 'TLS'
        }
        
        # Test manual config
        result = send_test_email(working_config, RECIPIENTS[0])
        if not result['success']:
            print(f"\n❌ Manual configuration also failed: {result['error']}")
            sys.exit(1)
    
    print("\n" + "=" * 60)
    print(f"✅ Using configuration: {working_config['host']}:{working_config['port']} ({working_config['encryption']})")
    print("=" * 60)
    print(f"\nSending test emails to {len(RECIPIENTS)} recipient(s)...\n")
    
    # Send emails to all recipients
    results = []
    for recipient in RECIPIENTS:
        print(f"📧 Sending to {recipient}...")
        result = send_test_email(working_config, recipient)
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
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

