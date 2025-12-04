@echo off
REM Startup script for Windows

echo 🎓 Mini Advancement CRM Analytics Dashboard
echo ==============================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/update dependencies
echo Installing dependencies...
pip install -q -r requirements.txt

REM Check if database exists
if not exist "data\advancement_crm.db" (
    echo.
    echo ⚠️  Database not found. Generating sample data...
    python scripts\generate_sample_data.py
    echo.
)

REM Start Streamlit app
echo Starting dashboard...
echo Dashboard will open in your browser at http://localhost:8501
echo.
streamlit run app.py

pause

