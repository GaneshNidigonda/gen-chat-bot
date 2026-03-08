@echo off
echo GenAI RAG Assistant - Quick Start
echo ================================
echo.
echo Please edit this file and replace YOUR_API_KEY_HERE with your actual OpenAI API key
echo.
echo Get your API key from: https://platform.openai.com/account/api-keys
echo.
pause

REM Replace YOUR_API_KEY_HERE with your actual OpenAI API key
set OPENAI_API_KEY=YOUR_API_KEY_HERE

echo Starting Flask application...
python app.py