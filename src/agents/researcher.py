from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from src.core.llm import get_llm

# --- FIX LỖI IMPORT ---
# Thay vì dùng LangChain Wrapper, ta dùng trực tiếp thư viện gốc
try:
    from duckduckgo_search import DDGS
except ImportError:
    DDGS = None

llm = get_llm()

def search_google(query: str):
    """Hàm tìm kiếm sử dụng trực tiếp DDGS để tránh lỗi import"""
    if not DDGS:
        return "Lỗi: Chưa cài thư viện duckduckgo-search. Hãy chạy: pip install -U duckduckgo-search"
    
    try:
        # Tìm kiếm và lấy 3 kết quả đầu tiên
        results = []
        with DDGS() as ddgs:
            # Lấy 3 kết quả dạng text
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
        return {"messages": ["Không có yêu cầu để nghiên cứu."]}

    # 1. AI xác định xem có CẦN search không?
    check_prompt = f"""
    Người dùng yêu cầu: "{user_request}"
    Có cần tìm kiếm Google để lấy tài liệu kỹ thuật, thư viện mới hoặc cách sửa lỗi không?
    Trả lời YES hoặc NO.
    """
    decision = llm.invoke([
        SystemMessage(content="Bạn là phân loại viên."), 
        HumanMessage(content=check_prompt)
    ]).content.strip().upper()

    search_result = "Không cần tìm kiếm thêm."
    
    if "YES" in decision:
        print(f"   👉 Đang tìm kiếm thông tin cho: {user_request}")
        search_result = search_google(f"python code tutorial {user_request}")
    
    # 2. Đóng gói thông tin gửi cho Architect
    summary_msg = f"""
    [THÔNG TIN TỪ RESEARCHER]
    Dưới đây là thông tin tìm được từ Internet liên quan đến yêu cầu "{user_request}":
    {search_result}
    
    Hãy dùng thông tin này để lên kế hoạch chính xác hơn.
    """
    
    print("--- RESEARCH COMPLETED ---")
    return {"messages": [summary_msg]}
