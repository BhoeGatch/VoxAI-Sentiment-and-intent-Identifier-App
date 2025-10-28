@echo off
REM Super Easy VOC Analyzer
echo ========================================
echo         VOC Analyzer - Easy Mode
echo ========================================
echo.

if "%1"=="" goto :help
if "%1"=="help" goto :help
if "%1"=="sample" goto :sample
if "%1"=="single" goto :single
if "%1"=="file" goto :file

:help
echo How to use:
echo.
echo 1. Test with sample data:
echo    easy_voc.bat sample
echo.
echo 2. Analyze one message:
echo    easy_voc.bat single "Your customer message here"
echo.
echo 3. Analyze a file:
echo    easy_voc.bat file "path\to\your\file.csv"
echo.
goto :end

:sample
echo Testing sample data...
echo.
echo [1/2] Testing single message:
call run_voc.bat single "The hotel was terrible and I want a refund!"
echo.
echo [2/2] Testing sample CSV file:
call run_voc.bat bulk sample_data/test_feedback.csv csv_flat message
echo.
echo ✓ Done! Check the output/ folder for results.
goto :end

:single
if "%2"=="" (
    echo Error: Please provide a message to analyze
    echo Example: easy_voc.bat single "The hotel was terrible!"
    goto :end
)
echo Analyzing message: %2
call run_voc.bat single %2
goto :end

:file
if "%2"=="" (
    echo Error: Please provide a file path
    echo Example: easy_voc.bat file "my_feedback.csv"
    goto :end
)
echo Analyzing file: %2
call run_voc.bat bulk %2 csv_flat message
echo.
echo ✓ Done! Check the output/ folder for results.
goto :end

:end