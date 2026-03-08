# GenAI RAG Assistant

A production-style Retrieval-Augmented Generation (RAG) system built with Flask, OpenAI embeddings, and vector similarity search.

## Architecture

```
User Question
      ↓
Query Embedding (OpenAI text-embedding-3-small)
      ↓
Vector Similarity Search (Cosine Similarity)
      ↓
Retrieve Top Chunks (with threshold filtering)
      ↓
Build Prompt with Context
      ↓
Send to LLM (GPT-4o-mini)
      ↓
Return Answer
```

## Features

- **Modular Architecture**: Separated concerns into embedding, vector store, prompt builder, and RAG engine
- **Document Chunking**: Splits large documents into manageable chunks
- **Similarity Threshold**: Filters out low-relevance results
- **Token Tracking**: Monitors LLM usage
- **Web Interface**: Simple chat interface for interaction
- **Production Ready**: Proper error handling and logging

## Setup

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Set your OpenAI API key: `export OPENAI_API_KEY=your_key_here`
4. Run the application: `python app.py`

## Deployment

### Backend
- Render
- Railway
- Fly.io

### Frontend
- Served by the same Flask server

## Project Structure

```
genai-rag-assistant/
├── app.py                 # Flask application
├── rag_engine.py          # Main RAG logic
├── embedding.py           # OpenAI embedding generation
├── vector_store.py        # In-memory vector storage and retrieval
├── prompt_builder.py      # Prompt construction
├── docs.json              # Document dataset
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # Frontend template
└── static/
    ├── script.js          # Frontend JavaScript
    └── styles.css         # Frontend styles
```

## Usage

1. Start the server
2. Open http://localhost:5000 in your browser
3. Ask questions about the documents in docs.json

## Interview Talking Points

- Modular architecture demonstrates software engineering best practices
- Real embedding-based retrieval vs keyword search
- Similarity thresholding prevents hallucinations
- Token usage tracking for cost monitoring
- Production considerations like error handling and logging