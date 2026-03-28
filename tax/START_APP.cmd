@echo off
REM Start OptiHire Interview Portal using gunicorn
REM This resolves Windows path issues with Flask's development server

cd /d "%~dp0"

echo ===============================================
echo OptiHire Interview Portal - Starting...
echo ===============================================
echo.
echo Access the app at: http://localhost:5000
echo.
echo Demo Credentials:
echo   Recruiter: recruiter@example.com / password123
echo   Candidate: candidate@example.com / password123
echo.
echo Press Ctrl+C to stop the server
echo ===============================================
echo.

.venv\Scripts\gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 --reload "run:app"

pause
