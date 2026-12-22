@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python chay_demo.py --interactive
) else (
  py -3 chay_demo.py --interactive
)
pause
