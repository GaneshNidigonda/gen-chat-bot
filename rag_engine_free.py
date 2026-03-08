import json
from embedding_free import create_embedding
from vector_store import store_embedding, retrieve_chunks
from prompt_builder import build_prompt
from llm_free import ask_llm_free

def load_documents():
    with open("docs.json") as f:
        return json.load(f)

def chunk_text(text, chunk_size=400):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks

def initialize_vector_store():
    docs = load_documents()
    for doc in docs:
        content = doc["content"]
        chunks = chunk_text(content)
        for chunk in chunks:
            embedding = create_embedding(chunk)
            store_embedding(chunk, embedding)

def process_query_free(user_question):
    query_embedding = create_embedding(user_question)
    chunks = retrieve_chunks(query_embedding)
    if not chunks:
        return "I don't have enough information.", 0, []
    context = "\n".join([chunk[1] for chunk in chunks])
    prompt = build_prompt(context, user_question)
    reply, tokens = ask_llm_free(prompt)
    scores = [chunk[0] for chunk in chunks]
    return reply, tokens, scores