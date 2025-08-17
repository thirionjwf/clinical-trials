@echo off
echo Starting Clinical Trials Backend Server...
cd /d "%~dp0backend"
.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause
