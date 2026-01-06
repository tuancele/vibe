from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from src.core.llm import get_llm

llm = get_llm()

def run_architect(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- 🏗️ ARCHITECT AGENT PLANNING ---")
    messages = state.get("messages", [])
    
    if messages:
        last_msg = messages[-1]
        user_request = last_msg.content if hasattr(last_msg, 'content') else str(last_msg)
    else:
        user_request = ""

    system_prompt = """Bạn là Senior Software Architect đa năng (Python, Node.js, React).
    Nhiệm vụ: Phân tích yêu cầu và đưa ra cấu trúc thư mục dự án (File list).
    
    Quy tắc:
    1. Nếu User yêu cầu Web/App: Hãy ưu tiên Node.js (Express) hoặc React tùy ngữ cảnh.
    2. Nếu User yêu cầu Script/Data: Ưu tiên Python.
    3. Luôn liệt kê file `package.json` nếu là dự án JS, hoặc `requirements.txt` nếu là Python.
    
    Output chỉ liệt kê danh sách file kèm mô tả ngắn.
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_request)
    ])
    
    return {"messages": [response.content]}
