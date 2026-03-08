# GenAI RAG Assistant - PowerShell Start Script
# ============================================
Write-Host "GenAI RAG Assistant - Quick Start" -ForegroundColor Green
Write-Host "====================================" -ForegroundColor Green
Write-Host ""
Write-Host "Please edit this file and replace YOUR_API_KEY_HERE with your actual OpenAI API key" -ForegroundColor Yellow
Write-Host ""
Write-Host "Get your API key from: https://platform.openai.com/account/api-keys" -ForegroundColor Cyan
Write-Host ""
Read-Host "Press Enter to continue"

# Replace YOUR_API_KEY_HERE with your actual OpenAI API key
$env:OPENAI_API_KEY = "YOUR_API_KEY_HERE"

Write-Host "Starting Flask application..." -ForegroundColor Green
python app.py