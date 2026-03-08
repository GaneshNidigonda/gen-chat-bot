import numpy as np

vector_store = []

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def store_embedding(text, embedding):
    vector_store.append({
        "text": text,
        "embedding": embedding
    })

def retrieve_chunks(query_embedding, top_k=3, threshold=0.0):
    """Retrieve chunks with lowered threshold for free embeddings"""
    scores = []
    for item in vector_store:
        score = cosine_similarity(query_embedding, item["embedding"])
        scores.append((score, item["text"]))
    
    scores.sort(reverse=True)
    # Return top chunks regardless of threshold for demo
    return scores[:top_k]