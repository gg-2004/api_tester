@echo off
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting API Tester...
python main.py
pause

