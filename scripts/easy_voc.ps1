# Easy WNS VoxAI Launcher
# This script makes it super simple to use WNS VoxAI

param(
    [string]$Mode = "help",
    [string]$InputData = "",
    [string]$OutputType = "json_array"
)

Write-Host "🚀 WNS VoxAI - Easy Mode" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green

if ($Mode -eq "help" -or $InputData -eq "") {
    Write-Host ""
    Write-Host "How to use this tool:" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "1. Analyze a single message:" -ForegroundColor Cyan
    Write-Host "   .\easy_voc.ps1 -Mode single -InputData 'Your customer message here'"
    Write-Host ""
    Write-Host "2. Analyze a file:" -ForegroundColor Cyan  
    Write-Host "   .\easy_voc.ps1 -Mode file -InputData 'path\to\your\file.csv'"
    Write-Host ""
    Write-Host "3. Try the sample files:" -ForegroundColor Cyan
    Write-Host "   .\easy_voc.ps1 -Mode sample"
    Write-Host ""
    Write-Host "Output types: json_array, json_files, csv_flat" -ForegroundColor Magenta
    Write-Host ""
    exit
}

if ($Mode -eq "single") {
    Write-Host "Analyzing single message..." -ForegroundColor Yellow
    .\run_voc.bat single $InputData
}
elseif ($Mode -eq "file") {
    Write-Host "Analyzing file: $InputData" -ForegroundColor Yellow
    Write-Host "Output type: $OutputType" -ForegroundColor Yellow
    .\run_voc.bat bulk $InputData $OutputType message
}
elseif ($Mode -eq "sample") {
    Write-Host "Running sample analysis..." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "1. Testing single message:" -ForegroundColor Cyan
    .\run_voc.bat single "The hotel was terrible and I want a refund!"
    Write-Host ""
    Write-Host "2. Testing sample CSV file:" -ForegroundColor Cyan
    .\run_voc.bat bulk sample_data/test_feedback.csv csv_flat message
    Write-Host ""
    Write-Host "✅ Check the output/ folder for results!" -ForegroundColor Green
}
else {
    Write-Host "Unknown mode: $Mode" -ForegroundColor Red
    Write-Host "Use .\easy_voc.ps1 to see help" -ForegroundColor Yellow
}