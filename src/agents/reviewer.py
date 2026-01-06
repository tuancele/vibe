import os
from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from src.core.llm import get_llm
from src.tools.filesystem import read_file

llm = get_llm()

def get_main_file_content() -> tuple[str, str]:
    """Tìm file chính của dự án để review (ưu tiên server.js, index.js, main.py)"""
    workspace = "workspace"
    priority_files = ["server.js", "index.js", "app.js", "main.py", "package.json"]
    
    for filename in priority_files:
        if os.path.exists(os.path.join(workspace, filename)):
            content = read_file(filename)
            return filename, content
            
    return None, None

def run_reviewer(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- 🧐 REVIEWER AGENT CHECKING ---")
    messages = state.get("messages", [])
    retry_count = state.get("retry_count", 0)
    
    # 1. Tự động tìm file code để đọc
    filename, code_content = get_main_file_content()
    
    # Nếu không tìm thấy file nào
    if not filename:
        return {
            "messages": [HumanMessage(content="❌ Review Rejected: Không tìm thấy file source code nào (main.py, server.js, index.js...) để review.")],
            "review_status": "rejected",
            "retry_count": retry_count + 1
        }

    # 2. Prompt Review
    system_prompt = f"""Bạn là Senior QA Engineer.
    Nhiệm vụ: Review code trong file '{filename}'.
    
    Code Content:
    --------------------
    {code_content}
    --------------------
    
    Yêu cầu:
    1. Nếu là Node.js (package.json/server.js): Kiểm tra xem có dependencies lạ hay lệnh nguy hiểm không.
    2. Nếu là Python: Kiểm tra infinite loop.
    3. STATUS: APPROVED nếu code ổn. REJECTED nếu lỗi nặng.
    """

    review_response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content="Hãy review đoạn code trên.")
    ]).content

    print(f"   👉 Kết quả Review ({filename}): {review_response.splitlines()[0]}")

    if "APPROVED" in review_response:
        return {
            "messages": ["✅ Code Approved."],
            "review_status": "approved",
            "retry_count": retry_count
        }
    else:
        return {
            "messages": [HumanMessage(content=f"❌ Review Rejected:\n{review_response}")],
            "review_status": "rejected",
            "retry_count": retry_count + 1
        }
