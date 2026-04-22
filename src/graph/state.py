from typing import TypedDict, List, Tuple

class AgentState(TypedDict):
    query: str
    chat_history: List[Tuple[str, str]]
    context: str
    route: str
    response: str