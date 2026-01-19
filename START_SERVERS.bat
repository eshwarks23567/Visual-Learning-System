@echo off
echo ========================================
echo Stopping all Python processes...
echo ========================================
taskkill /F /IM python.exe /T 2>nul
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo Starting Backend Server (TinyLlama)...
echo ========================================
cd "c:\Users\ksesh\OneDrive\Desktop\Visual Learning Assistant\visual-learning-assistant\backend"
start "Backend Server" cmd /k "python main.py serve"

timeout /t 5 /nobreak >nul

echo.
echo ========================================
echo Starting Frontend Server...
echo ========================================
cd "c:\Users\ksesh\OneDrive\Desktop\Visual Learning Assistant\visual-learning-assistant\frontend"
start "Frontend Server" cmd /k "python serve.py"

echo.
echo ========================================
echo SERVERS STARTED!
echo ========================================
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Open in browser: http://localhost:3000/index_new.html
echo.
echo Press any key to exit this window...
pause >nul
