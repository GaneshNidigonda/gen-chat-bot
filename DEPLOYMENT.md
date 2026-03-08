# Deployment Guide

## Local Development

1. Install dependencies: `pip install -r requirements.txt`
2. Set environment variable: `export OPENAI_API_KEY=your_openai_api_key`
3. Run the app: `python app.py`
4. Open http://localhost:5000

## Production Deployment

### Option 1: Render (Recommended)

1. Create a Render account
2. Connect your GitHub repository
3. Create a new Web Service
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `python app.py`
6. Add environment variable: `OPENAI_API_KEY`
7. Deploy

### Option 2: Railway

1. Create a Railway account
2. Connect GitHub repo
3. Add service
4. Set build command and start command as above
5. Add OPENAI_API_KEY environment variable
6. Deploy

### Option 3: Fly.io

1. Install flyctl
2. `fly launch` in project directory
3. Configure the app as a web service
4. Set secrets: `fly secrets set OPENAI_API_KEY=your_key`
5. Deploy

## Environment Variables

Required:
- `OPENAI_API_KEY`: Your OpenAI API key

## Port Configuration

The app runs on port 5000 by default. For production, set `PORT` environment variable if needed.

## Security Notes

- Never commit API keys to version control
- Use environment variables for sensitive data
- Consider rate limiting for production use