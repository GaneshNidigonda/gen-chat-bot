# GenAI RAG Assistant - FREE Version Setup
Write-Host "============================================" -ForegroundColor Green
Write-Host "GenAI RAG Assistant - FREE Version Setup" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "This version uses COMPLETELY FREE services:" -ForegroundColor Yellow
Write-Host "- Hugging Face embeddings (no API key)" -ForegroundColor Cyan
Write-Host "- Hugging Face free inference API (no API key)" -ForegroundColor Cyan
Write-Host ""
Write-Host "Installing free requirements..." -ForegroundColor Green
pip install -r requirements_free.txt
Write-Host ""
Write-Host "Starting FREE RAG system..." -ForegroundColor Green
Write-Host "(No API key needed!)" -ForegroundColor Yellow
Write-Host ""
python app_free.py