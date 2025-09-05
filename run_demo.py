#!/usr/bin/env python3
"""
Retail Sales Data Generator Demo Launcher
Simple script to launch the Streamlit demo application.
"""

import subprocess
import sys
import os

def check_dependencies():
    """Check if required dependencies are installed."""
    try:
        import streamlit
        import pandas
        import numpy
        import plotly
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False

def install_dependencies():
    """Install required dependencies."""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def launch_demo():
    """Launch the Streamlit demo application."""
    print("🚀 Launching Retail Sales Data Generator Demo...")
    print("📱 The demo will open in your default web browser")
    print("🔗 URL: http://localhost:8501")
    print("\n" + "="*50)
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "retail_sales_demo_app.py"])
    except KeyboardInterrupt:
        print("\n👋 Demo stopped by user")
    except Exception as e:
        print(f"❌ Error launching demo: {e}")

def main():
    """Main launcher function."""
    print("🏪 Retail Sales Data Generator Demo Launcher")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("retail_sales_demo_app.py"):
        print("❌ Error: retail_sales_demo_app.py not found!")
        print("Please run this script from the directory containing the demo files.")
        return
    
    # Check dependencies
    if not check_dependencies():
        print("🔧 Installing missing dependencies...")
        if not install_dependencies():
            print("❌ Failed to install dependencies. Please install manually:")
            print("   pip install -r requirements.txt")
            return
    
    # Launch the demo
    launch_demo()

if __name__ == "__main__":
    main()
