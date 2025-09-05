#!/usr/bin/env python3
"""
Interactive credential setup for SageMaker Endpoint as Tool.
"""

import os
import getpass

def setup_credentials():
    """Interactive setup of credentials."""
    print("🔧 Interactive Credential Setup")
    print("=" * 40)
    print("This script will help you set up your credentials interactively.")
    print("Press Enter to skip any credential you don't want to set now.\n")
    
    # Read current .env file
    env_file = ".env"
    if not os.path.exists(env_file):
        print("❌ .env file not found. Please run: cp env_example.txt .env")
        return False
    
    with open(env_file, 'r') as f:
        content = f.read()
    
    # OpenAI API Key
    print("1. OpenAI API Key")
    print("   Get it from: https://platform.openai.com/account/api-keys")
    openai_key = getpass.getpass("   Enter your OpenAI API key (or press Enter to skip): ").strip()
    if openai_key:
        content = content.replace("your_openai_api_key_here", openai_key)
        print("   ✅ OpenAI API key updated")
    else:
        print("   ⏭️  Skipped OpenAI API key")
    
    print()
    
    # AWS Access Key ID
    print("2. AWS Access Key ID")
    print("   Get it from: https://console.aws.amazon.com/iam/")
    aws_access_key = input("   Enter your AWS Access Key ID (or press Enter to skip): ").strip()
    if aws_access_key:
        content = content.replace("your_aws_access_key_here", aws_access_key)
        print("   ✅ AWS Access Key ID updated")
    else:
        print("   ⏭️  Skipped AWS Access Key ID")
    
    print()
    
    # AWS Secret Access Key
    print("3. AWS Secret Access Key")
    aws_secret_key = getpass.getpass("   Enter your AWS Secret Access Key (or press Enter to skip): ").strip()
    if aws_secret_key:
        content = content.replace("your_aws_secret_key_here", aws_secret_key)
        print("   ✅ AWS Secret Access Key updated")
    else:
        print("   ⏭️  Skipped AWS Secret Access Key")
    
    print()
    
    # AWS Region
    print("4. AWS Region")
    current_region = "us-east-1"
    aws_region = input(f"   Enter AWS region (default: {current_region}): ").strip()
    if aws_region:
        content = content.replace(f"AWS_REGION={current_region}", f"AWS_REGION={aws_region}")
        print(f"   ✅ AWS Region updated to {aws_region}")
    else:
        print(f"   ✅ Using default region: {current_region}")
    
    print()
    
    # SageMaker Endpoints
    print("5. SageMaker Endpoints")
    print("   Enter comma-separated endpoint names (or press Enter to skip)")
    endpoints = input("   Enter SageMaker endpoints: ").strip()
    if endpoints:
        content = content.replace("my-model-endpoint,another-endpoint", endpoints)
        print(f"   ✅ SageMaker endpoints updated to: {endpoints}")
    else:
        print("   ⏭️  Using default placeholder endpoints")
    
    # Write updated content
    with open(env_file, 'w') as f:
        f.write(content)
    
    print("\n" + "=" * 40)
    print("✅ Credentials setup complete!")
    print(f"📁 Updated file: {env_file}")
    print("\nNext steps:")
    print("1. Run: python3 verify_credentials.py")
    print("2. Run: python3 demo.py")
    print("3. Run: python3 main.py")
    
    return True

if __name__ == "__main__":
    setup_credentials()
