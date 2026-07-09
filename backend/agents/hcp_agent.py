from typing import TypedDict

from langgraph.graph import StateGraph
from langgraph.graph import START
from langgraph.graph import END


class AgentState(TypedDict):
    user_input: str
    response: str


def assistant_node(state: AgentState):

    return {
        "response": ""
    }


graph = StateGraph(AgentState)

graph.add_node(
    "assistant",
    assistant_node,
)

graph.add_edge(
    START,
    "assistant",
)

graph.add_edge(
    "assistant",
    END,
)

hcp_agent = graph.compile()