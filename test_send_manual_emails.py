#!/usr/bin/env python3
"""
Test script to add emails manually and send test emails
"""

import requests
import json
import time

BASE_URL = "http://localhost:8080"

# Test email addresses
test_emails = [
    "rahulsharma70@gmail.com",
    "tapusi1943@gmail.com",
    "alaysharma17@gmail.com",
    "info@uabiotech.in",
    "anagha@anagha.solutions"
]

def add_emails_manually():
    """Add emails manually via API"""
    print("📧 Adding emails manually...")
    
    emails_text = "\n".join(test_emails)
    
    response = requests.post(
        f"{BASE_URL}/api/emails/add-manual",
        json={
            "emails": emails_text,
            "default_name": "Test Recipient",
            "default_subject": "Test Email"
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Successfully added {data.get('added', 0)} emails")
        print(f"   Skipped: {data.get('skipped', 0)}")
        print(f"   Total records: {data.get('total', 0)}")
        return True
    else:
        print(f"❌ Error: {response.json().get('error', 'Unknown error')}")
        return False

def check_email_data():
    """Check current email data"""
    print("\n📊 Checking email data...")
    response = requests.get(f"{BASE_URL}/api/emails/list")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Total emails in system: {data.get('count', 0)}")
        if data.get('count', 0) > 0:
            print("   Sample emails:")
            for i, email_rec in enumerate(data.get('data', [])[:5], 1):
                print(f"   {i}. {email_rec.get('email', 'N/A')}")
        return data.get('count', 0) > 0
    else:
        print(f"❌ Error checking data")
        return False

def send_test_emails():
    """Send test emails"""
    print("\n🚀 Starting email sending...")
    
    # First, we need to set up a simple template
    template = {
        "subject": "Test Email from Anagha Solutions Email Client",
        "html_body": """
        <html>
            <body style="font-family: Arial, sans-serif; padding: 20px;">
                <h2 style="color: #6366f1;">✅ Test Email Successful!</h2>
                <p>This is a test email from Anagha Solutions Email Client.</p>
                <p>If you received this email, the system is working correctly.</p>
                <hr>
                <p style="color: #666; font-size: 12px;">
                    Sent at: {{timestamp}}<br>
                    From: Anagha Solutions Email Client
                </p>
            </body>
        </html>
        """,
        "text_body": "Test Email Successful!\n\nThis is a test email from Anagha Solutions Email Client."
    }
    
    # Save template
    print("💾 Saving email template...")
    response = requests.post(
        f"{BASE_URL}/api/template/save",
        json=template
    )
    
    if response.status_code != 200:
        print(f"❌ Error saving template: {response.json().get('error', 'Unknown')}")
        return False
    
    print("✅ Template saved")
    
    # Start sending
    print("\n📤 Starting email send...")
    response = requests.post(
        f"{BASE_URL}/api/send/start",
        json={"delay": 120}
    )
    
    if response.status_code == 200:
        print("✅ Email sending started!")
        print("   This will take a few minutes (120 seconds between each email)")
        print("   Check the 'Send Emails' tab for progress")
        return True
    else:
        error_data = response.json()
        print(f"❌ Error: {error_data.get('error', 'Unknown error')}")
        return False

def main():
    print("=" * 60)
    print("🧪 Testing Manual Email Entry and Sending")
    print("=" * 60)
    print()
    
    # Step 1: Add emails manually
    if not add_emails_manually():
        print("\n❌ Failed to add emails. Exiting.")
        return
    
    # Step 2: Verify emails are loaded
    if not check_email_data():
        print("\n❌ No email data found. Exiting.")
        return
    
    # Step 3: Send test emails
    print("\n" + "=" * 60)
    print("Ready to send test emails!")
    print("=" * 60)
    print("\n⚠️  Note: This will send real emails to the test addresses.")
    print("   Make sure SMTP settings are configured correctly.")
    print()
    
    confirm = input("Do you want to proceed with sending? (yes/no): ").strip().lower()
    
    if confirm == 'yes':
        send_test_emails()
    else:
        print("\n✅ Emails added successfully. You can now send them from the UI.")
        print("   Go to: http://localhost:8080")
        print("   Tab: Send Emails")

if __name__ == '__main__':
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to server.")
        print("   Make sure the server is running at http://localhost:8080")
    except Exception as e:
        print(f"\n❌ Error: {e}")

