import numpy as np
import hashlib

def create_embedding(text):
    """
    Create a TF-IDF-style embedding for free
    Works completely offline and creates meaningful vectors
    """
    words = text.lower().split()
    vector_size = 256

    # Create embedding based on word hash positions
    embedding = np.zeros(vector_size)

    # Process each word
    for word in set(words):  # Use set for unique words
        # Calculate hash for this word
        hash_val = int(hashlib.md5(word.encode()).hexdigest(), 16)
        pos = hash_val % vector_size
        
        # Word importance
        freq = words.count(word)
        embedding[pos] = freq / (len(words) + 1)

    # Normalize
    norm = np.linalg.norm(embedding)
    if norm > 0:
        embedding = embedding / norm
    else:
        # If all zeros, create a random embedding
        embedding = np.random.randn(vector_size)
        embedding = embedding / np.linalg.norm(embedding)

    return embedding.tolist()