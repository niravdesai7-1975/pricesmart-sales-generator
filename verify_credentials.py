#!/usr/bin/env python3
"""
Verify credentials setup for SageMaker Endpoint as Tool.
"""

import os
from dotenv import load_dotenv

def verify_credentials():
    """Verify that all required credentials are set."""
    print("🔍 Verifying Credentials Setup")
    print("=" * 40)
    
    # Load environment variables
    load_dotenv()
    
    # Check OpenAI credentials
    openai_key = os.getenv("OPENAI_API_KEY")
    if openai_key and openai_key != "your_openai_api_key_here":
        print("✅ OpenAI API Key: Set")
    else:
        print("❌ OpenAI API Key: Not set or using placeholder")
    
    # Check AWS credentials
    aws_access_key = os.getenv("AWS_ACCESS_KEY_ID")
    aws_secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
    aws_region = os.getenv("AWS_REGION", "us-east-1")
    
    if aws_access_key and aws_access_key != "your_aws_access_key_here":
        print("✅ AWS Access Key ID: Set")
    else:
        print("❌ AWS Access Key ID: Not set or using placeholder")
    
    if aws_secret_key and aws_secret_key != "your_aws_secret_key_here":
        print("✅ AWS Secret Access Key: Set")
    else:
        print("❌ AWS Secret Access Key: Not set or using placeholder")
    
    print(f"✅ AWS Region: {aws_region}")
    
    # Check SageMaker endpoints
    endpoints = os.getenv("SAGEMAKER_ENDPOINTS", "")
    if endpoints and "my-model-endpoint" not in endpoints:
        print(f"✅ SageMaker Endpoints: {endpoints}")
    else:
        print("⚠️  SageMaker Endpoints: Using default placeholders")
    
    print("\n" + "=" * 40)
    
    # Overall status
    all_set = (
        openai_key and openai_key != "your_openai_api_key_here" and
        aws_access_key and aws_access_key != "your_aws_access_key_here" and
        aws_secret_key and aws_secret_key != "your_aws_secret_key_here"
    )
    
    if all_set:
        print("🎉 All credentials are properly set!")
        print("You can now run: python3 main.py")
    else:
        print("⚠️  Some credentials need to be updated.")
        print("Please edit the .env file with your actual credentials.")
    
    return all_set

if __name__ == "__main__":
    verify_credentials()
