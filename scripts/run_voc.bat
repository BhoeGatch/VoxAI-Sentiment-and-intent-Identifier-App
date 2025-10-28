@echo off
REM Batch script to run VOC Analyzer (Windows)

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH
    exit /b 1
)

REM Change to script directory
cd /d %~dp0

REM Run the main VOC analyzer with provided arguments
python src\voc_main.py %*