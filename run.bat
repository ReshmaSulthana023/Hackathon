@echo off
echo Starting GitHub Repository Evaluator...
echo.
echo Starting backend server...
cd backend
start cmd /k "python main.py"
timeout /t 3 /nobreak >nul
echo.
echo Backend server started on http://localhost:8000
echo.
echo Opening frontend in browser...
cd ..
start frontend\index.html
echo.
echo Application is ready!
echo.
echo To stop the server, close the backend command window.
pause

