@echo off
REM Double-click to set up (first time) and start the app on Windows.

set PYTHON_CMD=python
py -3.12 --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set PYTHON_CMD=py -3.12
)

if not exist venv (
    echo Creating virtual environment with %PYTHON_CMD%...
    %PYTHON_CMD% -m venv venv
)

if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
) else (
    echo Warning: venv activate script not found. Proceeding with system environment.
)

pip install -r requirements.txt
streamlit run app.py
pause
