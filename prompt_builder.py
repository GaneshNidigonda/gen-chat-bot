def build_prompt(context, user_question, conversation_history=""):
    prompt = f"""You are an AI assistant that answers questions based on the provided documentation.

CONVERSATION HISTORY:
{conversation_history}

DOCUMENTATION CONTEXT:
{context}

INSTRUCTIONS:
- Answer ONLY using the provided documentation context
- If the answer is not in the context, say "I don't have enough information about that."
- Be helpful and direct
- Keep responses concise but complete

QUESTION: {user_question}

ANSWER:"""
    return prompt