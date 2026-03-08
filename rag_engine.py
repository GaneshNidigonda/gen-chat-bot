import json
from embedding import create_embedding
from vector_store import store_embedding, retrieve_chunks
from prompt_builder import build_prompt
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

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

def ask_llm(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content, response.usage.total_tokens

def process_query(user_question, conversation_history=None):
    query_embedding = create_embedding(user_question)
    chunks = retrieve_chunks(query_embedding)
    if not chunks:
        return "I don't have enough information.", 0, []
    context = "\n".join([chunk[1] for chunk in chunks])

    # Build conversation context
    conversation_text = ""
    if conversation_history:
        recent_messages = [msg for msg in conversation_history if msg["role"] in ["user", "assistant"]]
        for msg in recent_messages[-4:]:  # Last 2 exchanges
            role = "Human" if msg["role"] == "user" else "Assistant"
            conversation_text += f"{role}: {msg['content']}\n"

    prompt = build_prompt(context, user_question, conversation_text)

    reply, tokens = ask_llm(prompt)
    scores = [chunk[0] for chunk in chunks]
    return reply, tokens, scores