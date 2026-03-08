# Quick Start Guide

## Easiest Method: Use the .env file (Recommended)
1. **Edit the `.env` file** in the project root
2. **Replace** `sk-your-actual-openai-api-key-here` with your real OpenAI API key
3. **Run**: `python app.py`

That's it! The app will automatically load your API key from the `.env` file.

## Alternative Methods

### Method 1: CMD Terminal
```cmd
cd e:\genai-rag-assistant
set OPENAI_API_KEY=sk-your-actual-openai-api-key-here
python app.py
```

### Method 2: PowerShell Terminal
```powershell
cd e:\genai-rag-assistant
$env:OPENAI_API_KEY = "sk-your-actual-openai-api-key-here"
python app.py
```

### Method 3: Windows Environment Variables (Permanent)
1. Search for "Environment Variables" in Windows search
2. Click "Environment Variables"
3. Under "User variables", click "New"
4. Variable name: `OPENAI_API_KEY`
5. Variable value: `sk-your-actual-openai-api-key-here`
6. Click OK, then run `python app.py`

## After starting:
- Open http://localhost:5000 in your browser
- Try asking: "How do I reset my password?"