from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Any
from src.agents.architect import run_architect
from src.agents.developer import run_developer

class AgentState(TypedDict):
    messages: List[Any]

workflow = StateGraph(AgentState)

workflow.add_node("architect", run_architect)
workflow.add_node("developer", run_developer)

workflow.set_entry_point("architect")
workflow.add_edge("architect", "developer")
workflow.add_edge("developer", END)

app = workflow.compile()
