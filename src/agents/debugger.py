from typing import Dict, Any
from langchain_core.messages import HumanMessage
from src.tools.executor import execute_code

def run_debugger(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- 🐞 DEBUGGER AGENT TESTING ---")
    
    messages = state.get("messages", [])
    retry_count = state.get("retry_count", 0)
    
    if retry_count > 3:
        return {
            "messages": ["Đã thử sửa 3 lần nhưng vẫn còn lỗi. Vui lòng kiểm tra thủ công."],
            "retry_count": retry_count,
            "status": "error"
        }

    # 1. Chạy thử code (Logic Executor đã tự chọn file main.py hoặc server.js)
    execution_result = execute_code() 
    print(f"   👉 Kết quả chạy thử: {execution_result[:100]}...")

    # 2. Kiểm tra kết quả (FIX LOGIC Ở ĐÂY)
    # Chấp nhận cả "CHẠY THÀNH CÔNG" và "SERVER ĐANG CHẠY" là Success
    is_success = "CHẠY THÀNH CÔNG" in execution_result or "SERVER ĐANG CHẠY" in execution_result

    if is_success:
        return {
            "messages": [f"Test Passed:\n{execution_result}"],
            "retry_count": retry_count,
            "status": "success" # Trạng thái này sẽ báo cho Graph dừng lại
        }
    else:
        # 3. Nếu lỗi thật
        error_msg = f"""
        [DEBUGGER REPORT]
        Code bạn vừa viết gặp lỗi khi chạy thử:
        {execution_result}
        
        Hãy phân tích lỗi này và viết lại code (hoặc các file liên quan) để khắc phục.
        Chỉ cần trả về code đã sửa.
        """
        return {
            "messages": [HumanMessage(content=error_msg)],
            "retry_count": retry_count + 1,
            "status": "error"
        }
