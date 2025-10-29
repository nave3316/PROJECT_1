@echo off
echo Starting PolySpeak Application...
echo.
echo Starting Backend...
start "PolySpeak Backend" cmd /k "cd backend && python -m venv venv && call venv\Scripts\activate && pip install -r requirements.txt && python app.py"
echo.
echo Waiting 5 seconds for backend to start...
timeout /t 5 /nobreak >nul
echo.
echo Starting Frontend...
start "PolySpeak Frontend" cmd /k "cd frontend && npm install && npm run dev"
echo.
echo Both servers are starting...
echo Backend will be available at: http://localhost:5000
echo Frontend will be available at: http://localhost:5173
echo.
pause
