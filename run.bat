@echo off
REM Run script for UAF Website Replica

echo.
echo ============================================
echo  UAF University Website Replica
echo ============================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run server
echo Starting Django development server...
echo Visit: http://localhost:8000
echo Admin: http://localhost:8000/admin
echo.
python manage.py runserver 0.0.0.0:8000

pause
