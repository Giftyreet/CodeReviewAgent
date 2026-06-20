from langgraph.graph import StateGraph, END

from graph.state import GraphState
from graph.nodes import (
    analyze_node,
    decide_node,
    execute_node,
    combine_node
)

builder = StateGraph(GraphState)

builder.add_node("analyze", analyze_node)
builder.add_node("decide", decide_node)
builder.add_node("execute", execute_node)
builder.add_node("combine", combine_node)

builder.set_entry_point("analyze")

builder.add_edge("analyze", "decide")
builder.add_edge("decide", "execute")
builder.add_edge("execute", "combine")
builder.add_edge("combine", END)

graph = builder.compile()