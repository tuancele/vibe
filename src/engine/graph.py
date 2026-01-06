from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Any
from src.agents.researcher import run_researcher
from src.agents.architect import run_architect
from src.agents.developer import run_developer
from src.agents.debugger import run_debugger
from src.agents.reviewer import run_reviewer

class AgentState(TypedDict):
    messages: List[Any]
    retry_count: int
    status: str
    review_status: str

workflow = StateGraph(AgentState)

workflow.add_node("researcher", run_researcher)
workflow.add_node("architect", run_architect)
workflow.add_node("developer", run_developer)
workflow.add_node("reviewer", run_reviewer)
workflow.add_node("debugger", run_debugger)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "architect")
workflow.add_edge("architect", "developer")
workflow.add_edge("developer", "reviewer")

# --- Logic Reviewer ---
def check_review(state: AgentState):
    review_status = state.get("review_status", "")
    retry_count = state.get("retry_count", 0)
    
    # Nếu bị từ chối
    if review_status == "rejected":
        # Nếu đã sửa quá 3 lần -> Bỏ qua Reviewer luôn để sang Debugger (hoặc kết thúc)
        # Để tránh kẹt mãi ở khâu Review
        if retry_count > 3:
            return "debugger" 
        
        # Nếu chưa quá giới hạn, quay lại sửa
        return "developer"
        
    return "debugger" # Approved -> Sang Debug

workflow.add_conditional_edges(
    "reviewer",
    check_review,
    {
        "debugger": "debugger",
        "developer": "developer"
    }
)

# --- Logic Debugger ---
def check_debug(state: AgentState):
    status = state.get("status", "")
    retry_count = state.get("retry_count", 0)
    
    # Nếu thành công hoặc đã cố quá 3 lần
    if status == "success" or retry_count > 3:
        return END
    
    return "developer"

workflow.add_conditional_edges(
    "debugger",
    check_debug,
    {
        END: END,
        "developer": "developer"
    }
)

app = workflow.compile()
