from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Any
from src.agents.researcher import run_researcher
from src.agents.architect import run_architect
from src.agents.developer import run_developer
from src.agents.debugger import run_debugger

# Cập nhật State để có thêm biến đếm số lần retry
class AgentState(TypedDict):
    messages: List[Any]
    retry_count: int
    status: str

workflow = StateGraph(AgentState)

# Thêm các node
workflow.add_node("researcher", run_researcher)
workflow.add_node("architect", run_architect)
workflow.add_node("developer", run_developer)
workflow.add_node("debugger", run_debugger)

# Luồng đi chính
workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "architect")
workflow.add_edge("architect", "developer")
workflow.add_edge("developer", "debugger") # Developer làm xong thì Debugger kiểm tra

# Hàm điều kiện để quyết định đi tiếp hay quay lại
def should_continue(state: AgentState):
    status = state.get("status", "")
    retry_count = state.get("retry_count", 0)
    
    # Nếu thành công hoặc đã thử quá 3 lần -> Kết thúc
    if status == "success" or retry_count > 3:
        return END
    
    # Nếu còn lỗi -> Quay lại Developer sửa
    return "developer"

# Thêm cạnh có điều kiện (Conditional Edge)
workflow.add_conditional_edges(
    "debugger",
    should_continue,
    {
        END: END,
        "developer": "developer"
    }
)

app = workflow.compile()
