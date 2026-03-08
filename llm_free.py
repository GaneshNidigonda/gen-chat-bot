import re

def ask_llm_free(prompt):
    """
    Smart rule-based LLM that extracts context and answers based on it
    """
    # Extract context and question
    context_match = re.search(r'Context:\s*(.*?)\s*Question:', prompt, re.DOTALL)
    question_match = re.search(r'Question:\s*(.*)', prompt, re.DOTALL)

    context = context_match.group(1).strip() if context_match else ""
    question = question_match.group(1).strip() if question_match else prompt

    question_lower = question.lower()
    context_lower = context.lower()

    # If we have context, use it to answer
    if context and len(context) > 10:
        # Return the context with a prefix
        return "Based on the documentation: " + context[:300].strip(), 0
    
    # No context available
    return "I don't have enough information to answer that question.", 0