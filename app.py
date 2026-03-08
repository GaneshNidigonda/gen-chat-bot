from flask import Flask, request, jsonify, render_template
from rag_engine import initialize_vector_store, process_query
import os
from datetime import datetime

app = Flask(__name__)

# In-memory session storage (for demo - use Redis/DB in production)
sessions = {}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.json
        session_id = data.get("sessionId", "default")
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"error": "Message cannot be empty"}), 400

        # Initialize session if it doesn't exist
        if session_id not in sessions:
            sessions[session_id] = {
                "messages": [],
                "created_at": datetime.now().isoformat()
            }

        # Add user message to history
        sessions[session_id]["messages"].append({
            "role": "user",
            "content": message,
            "timestamp": datetime.now().isoformat()
        })

        # Keep only last 5 message pairs (10 messages)
        if len(sessions[session_id]["messages"]) > 10:
            sessions[session_id]["messages"] = sessions[session_id]["messages"][-10:]

        # Get conversation history for context
        conversation_history = sessions[session_id]["messages"][-6:]  # Last 3 exchanges

        # Process query with conversation context
        reply, tokens, scores = process_query(message, conversation_history)

        # Add assistant response to history
        sessions[session_id]["messages"].append({
            "role": "assistant",
            "content": reply,
            "timestamp": datetime.now().isoformat(),
            "metadata": {
                "tokens_used": tokens,
                "chunks_retrieved": len(scores),
                "similarity_scores": scores
            }
        })

        return jsonify({
            "reply": reply,
            "sessionId": session_id,
            "tokensUsed": tokens,
            "retrievedChunks": len(scores),
            "similarityScores": scores,
            "conversationLength": len(sessions[session_id]["messages"])
        })

    except Exception as e:
        return jsonify({
            "error": f"Internal server error: {str(e)}",
            "reply": "Sorry, I encountered an error processing your request."
        }), 500

@app.route("/api/new-chat", methods=["POST"])
def new_chat():
    """Start a new conversation"""
    data = request.json
    session_id = data.get("sessionId", "default")

    # Reset the session
    sessions[session_id] = {
        "messages": [],
        "created_at": datetime.now().isoformat()
    }

    return jsonify({
        "message": "New conversation started",
        "sessionId": session_id
    })

@app.route("/api/session/<session_id>", methods=["GET"])
def get_session(session_id):
    """Get session information"""
    if session_id not in sessions:
        return jsonify({"error": "Session not found"}), 404

    return jsonify({
        "sessionId": session_id,
        "messageCount": len(sessions[session_id]["messages"]),
        "createdAt": sessions[session_id]["created_at"],
        "lastActivity": sessions[session_id]["messages"][-1]["timestamp"] if sessions[session_id]["messages"] else None
    })

if __name__ == "__main__":
    print("🚀 Initializing RAG vector store...")
    initialize_vector_store()
    print("✅ Vector store ready!")
    print("🌐 Starting Flask server...")
    print("📱 Visit: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)