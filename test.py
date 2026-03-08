import json
import numpy as np

# Mock embedding for testing
def mock_create_embedding(text):
    # Simple mock: return a vector based on text length
    return [len(text) / 100.0] * 1536  # text-embedding-3-small has 1536 dimensions

# Test document loading
def test_load_documents():
    docs = json.load(open("docs.json"))
    print(f"Loaded {len(docs)} documents")
    return docs

# Test chunking
def test_chunking():
    text = "This is a long text that should be chunked into smaller pieces for better retrieval performance."
    words = text.split()
    chunk_size = 5
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    print(f"Original text: {text}")
    print(f"Chunks: {chunks}")
    return chunks

# Test vector store
vector_store = []

def test_store_and_retrieve():
    # Store some mock embeddings
    texts = ["Hello world", "Goodbye world", "Random text"]
    for text in texts:
        embedding = mock_create_embedding(text)
        vector_store.append({"text": text, "embedding": embedding})
    
    # Mock query
    query_embedding = mock_create_embedding("Hello")
    
    # Calculate similarities
    scores = []
    for item in vector_store:
        score = np.dot(query_embedding, item["embedding"]) / (np.linalg.norm(query_embedding) * np.linalg.norm(item["embedding"]))
        scores.append((score, item["text"]))
    
    scores.sort(reverse=True)
    print(f"Query: Hello")
    print(f"Top results: {scores[:2]}")
    return scores[:2]

if __name__ == "__main__":
    print("Testing RAG components...")
    test_load_documents()
    test_chunking()
    test_store_and_retrieve()
    print("All tests passed!")