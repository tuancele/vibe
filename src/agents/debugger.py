from typing import Dict, Any
from langchain_core.messages import HumanMessage
from src.tools.executor import execute_code

def run_debugger(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- 🐞 DEBUGGER AGENT TESTING ---")
    
    # Giới hạn số lần sửa lỗi để tránh lặp vô tận (Max 3 lần)
    messages = state.get("messages", [])
    retry_count = state.get("retry_count", 0)
    
    if retry_count > 3:
        print("   ⚠️ Đã sửa quá 3 lần, dừng lại để tránh tốn tiền.")
        return {
            "messages": ["Đã thử sửa 3 lần nhưng vẫn còn lỗi. Vui lòng kiểm tra thủ công."],
            "retry_count": retry_count
        }

    # 1. Chạy thử code
    # Giả định file chính luôn là main.py (có thể nâng cấp logic tìm file sau)
    execution_result = execute_code("main.py")
    print(f"   👉 Kết quả chạy thử: {execution_result[:100]}...") # In gọn log

    # 2. Kiểm tra kết quả
    if "CHẠY THÀNH CÔNG" in execution_result:
        return {
            "messages": [f"Test Passed:\n{execution_result}"],
            "retry_count": retry_count,
            "status": "success"
        }
    else:
        # 3. Nếu lỗi, tạo thông báo để Developer sửa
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
