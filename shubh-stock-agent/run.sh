#!/bin/bash

echo "🚀 Starting Shubh's Stock Agent..."
echo "📈 Your Smart Investment Advisor"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if requirements are installed
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "📦 Installing required packages..."
    pip3 install -r requirements.txt
fi

echo "✅ Dependencies checked!"
echo "🌐 Starting Streamlit application..."
echo "📱 The app will open in your default browser"
echo ""

# Run the Streamlit app
streamlit run app.py
