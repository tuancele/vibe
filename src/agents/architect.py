from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from src.core.llm import get_llm

# Tự động lấy model từ .env
llm = get_llm()

def run_architect(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- ARCHITECT AGENT PLANNING ---")
    messages = state.get("messages", [])
    
    # --- FIX LỖI Ở ĐÂY ---
    # Kiểm tra xem tin nhắn là String hay Object để lấy nội dung đúng cách
    if messages:
        last_msg = messages[-1]
        user_request = last_msg.content if hasattr(last_msg, 'content') else str(last_msg)
    else:
        user_request = ""
    # ---------------------

    system_prompt = """Bạn là Software Architect.
    Liệt kê các file cần tạo cho dự án dựa trên yêu cầu.
    Chỉ liệt kê danh sách file, không viết code.
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_request)
    ])
    
    return {"messages": [response.content]}
