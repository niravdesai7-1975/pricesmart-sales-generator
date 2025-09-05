#!/bin/bash
# Retail Sales Data Generator Demo Launcher (macOS/Linux)

echo "🏪 Retail Sales Data Generator Demo Launcher"
echo "=============================================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "retail_sales_demo_app.py" ]; then
    echo "❌ Error: retail_sales_demo_app.py not found!"
    echo "Please run this script from the directory containing the demo files."
    exit 1
fi

# Install dependencies if needed
echo "📦 Checking dependencies..."
python3 -c "import streamlit, pandas, numpy, plotly" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "🔧 Installing dependencies..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies"
        exit 1
    fi
fi

# Launch the demo
echo "🚀 Launching Retail Sales Data Generator Demo..."
echo "📱 The demo will open in your default web browser"
echo "🔗 URL: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the demo"
echo "=============================================="

python3 -m streamlit run retail_sales_demo_app.py
