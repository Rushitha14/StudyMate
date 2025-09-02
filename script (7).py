# Create Windows batch file for easy startup
batch_script = '''@echo off
echo 🚀 Starting StudyMate...
echo.

REM Check if virtual environment exists
if exist "studymate_env\\Scripts\\activate" (
    echo 📦 Activating virtual environment...
    call studymate_env\\Scripts\\activate
    echo ✅ Virtual environment activated
    echo.
)

REM Check if Streamlit is installed
python -c "import streamlit" 2>nul
if errorlevel 1 (
    echo ❌ Streamlit not found. Please run setup.py first.
    echo.
    echo To setup, run: python setup.py
    pause
    exit /b 1
)

echo 🌐 Starting StudyMate web application...
echo 📚 Open http://localhost:8501 in your browser
echo.
echo Press Ctrl+C to stop the application
echo.

streamlit run studymate_app.py

echo.
echo 👋 StudyMate stopped
pause
'''

with open('run_studymate.bat', 'w') as f:
    f.write(batch_script)

print("✅ Created run_studymate.bat (Windows startup script)")