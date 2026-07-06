from langgraph.graph import StateGraph, START, END

from state import ChatState
from agents.input_agent import input_agent
from agents.chat_agent import chat_agent


# Create Graph
builder = StateGraph(ChatState)

# Add Nodes
builder.add_node("input_agent", input_agent)
builder.add_node("chat_agent", chat_agent)

# Define Flow
builder.add_edge(START, "input_agent")
builder.add_edge("input_agent", "chat_agent")
builder.add_edge("chat_agent", END)

# Compile Graph
graph = builder.compile()