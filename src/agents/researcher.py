from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from src.core.llm import get_llm

# Import an toàn
try:
    from duckduckgo_search import DDGS
except ImportError:
    DDGS = None

llm = get_llm()

def search_google(query: str):
    if not DDGS:
        return "Lỗi: Chưa cài thư viện duckduckgo-search."
    
    try:
        results = []
        with DDGS() as ddgs:
            # Tìm kiếm chung chung, không ép buộc từ khóa Python
            raw_results = list(ddgs.text(query, max_results=3))
            for res in raw_results:
                results.append(f"- {res['title']}: {res['body']} (Link: {res['href']})")
        
        if not results:
            return "Không tìm thấy kết quả nào."
        return "\n".join(results)
    except Exception as e:
        return f"Lỗi khi tìm kiếm: {str(e)}"

def run_researcher(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- 🕵️ RESEARCHER AGENT SEARCHING ---")
    messages = state.get("messages", [])
    if messages:
        last_msg = messages[-1]
        user_request = last_msg.content if hasattr(last_msg, 'content') else str(last_msg)
    else:
        return {"messages": ["Không có yêu cầu."]}

    # 1. AI check xem có cần search không
    check_prompt = f"""
    User Request: "{user_request}"
    Có cần tìm kiếm Google để lấy tài liệu kỹ thuật không? (Ví dụ: library mới, lỗi lạ).
    Trả lời YES hoặc NO.
    """
    decision = llm.invoke([
        SystemMessage(content="Bạn là phân loại viên."), 
        HumanMessage(content=check_prompt)
    ]).content.strip().upper()

    search_result = "Không cần tìm kiếm thêm."
    
    if "YES" in decision:
        print(f"   👉 Đang tìm kiếm: {user_request}")
        # FIX: Truyền trực tiếp yêu cầu của user, không thêm chữ 'python'
        search_result = search_google(user_request)
    
    summary_msg = f"""
    [THÔNG TIN TỪ RESEARCHER]
    User Request: "{user_request}"
    Kết quả tìm kiếm:
    {search_result}
    """
    
    return {"messages": [summary_msg]}
