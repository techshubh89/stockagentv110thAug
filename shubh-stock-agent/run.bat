@echo off
echo 🚀 Starting Shubh's Stock Agent...
echo 📈 Your Smart Investment Advisor
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if requirements are installed
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing required packages...
    pip install -r requirements.txt
)

echo ✅ Dependencies checked!
echo 🌐 Starting Streamlit application...
echo 📱 The app will open in your default browser
echo.

REM Run the Streamlit app
streamlit run app.py

pause
