@echo off
echo ============================================
echo GenAI RAG Assistant - FREE Version Setup
echo ============================================
echo.
echo This version uses COMPLETELY FREE services:
echo - Hugging Face embeddings (no API key)
echo - Hugging Face free inference API (no API key)
echo.
echo Installing free requirements...
pip install -r requirements_free.txt
echo.
echo Starting FREE RAG system...
echo (No API key needed!)
echo.
python app_free.py