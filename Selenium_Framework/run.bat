
@echo off
cd /d "%~dp0"
echo Activating Python Environment...
call "..\.venv\Scripts\activate.bat"
echo Running Selenium Test Cases...
python -m pytest -v -s testClasses/LoginTest6.py --browser=edge --html=Reports/SwagLabLogin6.html
python -m pytest -v -s testClasses/LoginTest6.py --browser=chrome --html=Reports/SwagLabLogin6.html
pause