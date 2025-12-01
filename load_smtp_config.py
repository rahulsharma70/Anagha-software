#!/usr/bin/env python3
"""
Helper script to load SMTP configuration into the web app
This will encrypt and save the password securely
"""

import json
import sys
import os
from cryptography.fernet import Fernet

# Configuration
CONFIG = {
    "host": "mail.anaghasafar.com",
    "port": "465",
    "username": "info@anaghasafar.com",
    "password": "Uabiotech*2309",
    "encryption": "SSL",
    "imap_host": "mail.anaghasafar.com",
    "imap_port": "995"
}

def get_or_create_key():
    key_file = 'config/encryption.key'
    if os.path.exists(key_file):
        with open(key_file, 'rb') as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        os.makedirs('config', exist_ok=True)
        with open(key_file, 'wb') as f:
            f.write(key)
        return key

def encrypt_data(data, key):
    cipher = Fernet(key)
    return cipher.encrypt(data.encode()).decode()

def main():
    print("🔐 Loading SMTP Configuration for anaghasafar.com")
    print("=" * 60)
    
    # Ensure config directory exists
    os.makedirs('config', exist_ok=True)
    
    # Get encryption key
    key = get_or_create_key()
    
    # Encrypt password
    config = CONFIG.copy()
    config['password'] = encrypt_data(config['password'], key)
    
    # Save to file
    config_file = 'config/smtp_config.json'
    with open(config_file, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"✅ Configuration saved to {config_file}")
    print(f"   Host: {CONFIG['host']}")
    print(f"   Port: {CONFIG['port']}")
    print(f"   Username: {CONFIG['username']}")
    print(f"   Encryption: {CONFIG['encryption']}")
    print()
    print("You can now use the web interface without entering SMTP settings!")
    print("Start the app with: python3 app.py")

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

