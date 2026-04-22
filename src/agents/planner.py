def decide_route(query: str):

    query = query.lower()

    if any(word in query for word in ["research", "paper", "latest", "news", "current", "happening"]):
        return "api"

    elif any(word in query for word in ["explain", "define", "what is", "difference", "ml", "ai"]):
        return "rag"

    else:
        return "chat"