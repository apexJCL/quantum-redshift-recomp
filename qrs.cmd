@echo off
rem qrs: the project CLI (qrs.py). Python 3.9 or newer.
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 "%~dp0qrs.py" %*
) else (
    python "%~dp0qrs.py" %*
)
exit /b %errorlevel%
