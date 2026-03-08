from flask import Flask, request, jsonify, render_template
from rag_engine_free import initialize_vector_store, process_query_free

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    message = data["message"]

    reply, tokens, scores = process_query_free(message)

    return jsonify({
        "reply": reply,
        "retrievedChunks": len(scores),
        "similarityScores": scores,
        "tokensUsed": tokens
    })

if __name__ == "__main__":
    print("🚀 Initializing FREE RAG vector store...")
    initialize_vector_store()
    print("✅ Vector store ready! Starting Flask app...")
    app.run(debug=True)