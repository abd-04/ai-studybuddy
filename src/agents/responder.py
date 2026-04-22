from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from langchain.memory import ConversationBufferMemory



load_dotenv()


llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0.3
)
memory = ConversationBufferMemory()

def generate_response(state):

    prompt = f"""
You are an AI Study Assistant powered by Groq (LLaMA 3.3 70B).

RULES:
- If relevant context is provided, use it to answer.
- If context is NOT relevant or empty, you MAY use your general knowledge.
- Prefer context when available.

Conversation:
{memory.buffer}

Context:
{state["context"]}

Question:
{state["query"]}

Answer clearly:
"""

    response = llm.invoke(prompt)
    memory.save_context(
        {"input": state["query"]},
        {"output": response.content}
    )

    
    if state["route"] == "rag":
        prefix = "(From Notes )\n"
    elif state["route"] == "api":
        prefix = "(From API )\n"
    else:
        prefix = "(General LLM )\n"

    return prefix + response.content