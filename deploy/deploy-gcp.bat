@echo off
REM Deploy to Google Cloud Run (Windows)

REM Configuration - CHANGE THESE VALUES
set PROJECT_ID=your-project-id
set SERVICE_NAME=wns-voxai
set REGION=us-central1

echo 🚀 Deploying WNS VoxAI to Google Cloud Run...
echo.

REM Check if gcloud is installed
gcloud version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Google Cloud SDK is not installed or not in PATH
    echo Please install from: https://cloud.google.com/sdk/docs/install
    pause
    exit /b 1
)

echo 📦 Building Docker image...
gcloud builds submit --tag gcr.io/%PROJECT_ID%/%SERVICE_NAME%

if %errorlevel% neq 0 (
    echo ❌ Failed to build Docker image
    pause
    exit /b 1
)

echo.
echo 🌐 Deploying to Cloud Run...
gcloud run deploy %SERVICE_NAME% ^
    --image gcr.io/%PROJECT_ID%/%SERVICE_NAME% ^
    --platform managed ^
    --region %REGION% ^
    --allow-unauthenticated ^
    --memory 2Gi ^
    --cpu 1 ^
    --timeout 300 ^
    --max-instances 10 ^
    --set-env-vars FLASK_ENV=production

if %errorlevel% neq 0 (
    echo ❌ Failed to deploy to Cloud Run
    pause
    exit /b 1
)

echo.
echo ✅ Deployment complete!
echo.

REM Get service URL
for /f "tokens=*" %%i in ('gcloud run services describe %SERVICE_NAME% --platform managed --region %REGION% --format "value(status.url)"') do set SERVICE_URL=%%i

echo 🌍 Your VOC Analyzer is live at: %SERVICE_URL%
echo.
echo 💰 Estimated monthly cost for low usage (100 analyses/day): $5-15
echo 📊 Monitor usage at: https://console.cloud.google.com/run
echo.
pause