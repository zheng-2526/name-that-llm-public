@echo off
setlocal
if not "%~1"=="" goto console
start "" "%~dp0python\pythonw.exe" -X utf8 -B "%~dp0app.py"
exit /b %errorlevel%
:console
"%~dp0python\python.exe" -X utf8 -B "%~dp0app.py" %*
exit /b %errorlevel%
