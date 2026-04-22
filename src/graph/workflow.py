from langgraph.graph import StateGraph, END
from graph.state import AgentState

from agents.planner import decide_route
from agents.rag_agent import retrieve_docs
from agents.api_agent import call_api
from agents.responder import generate_response


# 🧠 Nodes

def planner_node(state: AgentState):
    route = decide_route(state["query"])
    print("[ROUTE]:", route)
    return {**state, "route": route}


def rag_node(state: AgentState):
    context = retrieve_docs(state["query"])
    return {**state, "context": context}


def api_node(state: AgentState):
    context = call_api(state["query"])
    return {**state, "context": context}


def chat_node(state: AgentState):
    return {**state, "context": ""}


def responder_node(state: AgentState):
    response = generate_response(state)
    return {**state, "response": response}


# 🧠 Routing Logic

def route_decision(state: AgentState):
    return state["route"]


# 🧠 Build Graph

def build_graph():

    builder = StateGraph(AgentState)

    # Nodes
    builder.add_node("planner", planner_node)
    builder.add_node("rag", rag_node)
    builder.add_node("api", api_node)
    builder.add_node("chat", chat_node)
    builder.add_node("responder", responder_node)

    # Entry
    builder.set_entry_point("planner")

    # Conditional edges
    builder.add_conditional_edges(
        "planner",
        route_decision,
        {
            "rag": "rag",
            "api": "api",
            "chat": "chat"
        }
    )

    # Flow to responder
    builder.add_edge("rag", "responder")
    builder.add_edge("api", "responder")
    builder.add_edge("chat", "responder")

    builder.add_edge("responder", END)

    return builder.compile()


# 🧠 Run function

graph = build_graph()

def run_workflow(query):

    state = {
        "query": query,
        "context": "",
        "route": "",
        "response": ""
    }

    result = graph.invoke(state)

    return result["response"]