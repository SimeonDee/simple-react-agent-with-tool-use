from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from nodes import llm_node, tool_node, if_tool_call
from schemas import GraphStateSchema

# Memory for conversation persistence
memory = InMemorySaver()

# Build the Graph
builder = StateGraph(GraphStateSchema)

# adding nodes
builder.add_node("llm_node", llm_node)
builder.add_node("tool_node", tool_node)

# adding edges
builder.add_edge(START, "llm_node")
builder.add_conditional_edges(
    "llm_node", if_tool_call, {"tool_call": "tool_node", "end": END}
)
builder.add_edge("tool_node", "llm_node")
builder.add_edge("llm_node", END)

# Compiling the graph
graph = builder.compile(checkpointer=memory)
