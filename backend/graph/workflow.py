from langgraph.graph import StateGraph, END

from graph.state import InteractionState

from graph.nodes import (
    extract_interaction_node,
    validate_node,
    followup_node,
    finalize_node,
)

workflow = StateGraph(InteractionState)

# Nodes
workflow.add_node(
    "extract",
    extract_interaction_node,
)

workflow.add_node(
    "validate",
    validate_node,
)

workflow.add_node(
    "followup",
    followup_node,
)

workflow.add_node(
    "finalize",
    finalize_node,
)

# Entry Point
workflow.set_entry_point("extract")

# Flow
workflow.add_edge("extract", "validate")
workflow.add_edge("validate", "followup")
workflow.add_edge("followup", "finalize")
workflow.add_edge("finalize", END)

graph = workflow.compile()