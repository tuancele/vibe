import re
from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from src.tools.filesystem import save_code_to_file
from src.core.llm import get_llm

llm = get_llm()

def clean_code_content(code_text: str) -> str:
    """Hàm phụ trợ: Làm sạch markdown code fence (```python ... ```)"""
    cleaned = code_text.strip()
    # Loại bỏ dòng ```python ở đầu nếu có
    if cleaned.startswith("```python"):
        cleaned = cleaned.replace("```python", "", 1)
    elif cleaned.startswith("```"):
        cleaned = cleaned.replace("```", "", 1)
    
    # Loại bỏ dòng ``` ở cuối nếu có
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]
        
    return cleaned.strip()

def parse_and_save_files(ai_response: str) -> str:
    """
    Dùng Regex để tìm các block code. Hỗ trợ tự động làm sạch markdown.
    """
    # Regex tìm pattern ### FILENAME: ... ###
    pattern = r"### FILENAME: (.*?)\n(.*?)###"
    matches = re.findall(pattern, ai_response, re.DOTALL)
    
    saved_files = []
    
    if matches:
        for filename, code in matches:
            clean_filename = filename.strip()
            final_code = clean_code_content(code)
            
            # Lưu file
            save_code_to_file(clean_filename, final_code)
            saved_files.append(clean_filename)
        return f"Đã tạo {len(saved_files)} files: {', '.join(saved_files)}"
    else:
        # Fallback: Nếu AI quên format ###, thử tìm block code markdown thông thường
        # Regex tìm ```python ... ```
        markdown_pattern = r"\`\`\`python\n(.*?)\n\`\`\`"
        markdown_match = re.search(markdown_pattern, ai_response, re.DOTALL)
        
        if markdown_match:
            code_content = markdown_match.group(1).strip()
            save_code_to_file("main.py", code_content)
            return "Đã lưu code vào main.py (Trích xuất từ Markdown block)."
        
        # Fallback cuối cùng: Lưu nguyên văn (nhưng cố làm sạch)
        if "def " in ai_response or "import " in ai_response:
             final_code = clean_code_content(ai_response)
             save_code_to_file("main.py", final_code)
             return "Đã lưu nội dung vào main.py (Fallback mode)."
             
        return "Không tìm thấy code hợp lệ để lưu."

def run_developer(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- DEVELOPER AGENT CODING (MULTI-FILE) ---")
    messages = state.get("messages", [])
    
    # Lấy thông tin từ User + Architect + Debugger (nếu có)
    context = "\n".join([m.content if hasattr(m, 'content') else str(m) for m in messages])

    system_prompt = """Bạn là Senior Full-stack Developer.
    Nhiệm vụ: Viết code hoàn chỉnh cho dự án.
    
    QUAN TRỌNG:
    1. Trả về định dạng multi-file như sau:
    ### FILENAME: main.py
    import os
    ...
    ###
    
    2. TUYỆT ĐỐI KHÔNG được đưa markdown (```python) vào bên trong block ### ... ###.
    Chỉ viết code thuần túy.
    
    3. Nếu sửa lỗi (từ Debugger), hãy chỉ viết lại file bị lỗi.
    """

    ai_response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=context)
    ])

    result_msg = parse_and_save_files(ai_response.content)
    
    return {"messages": [result_msg]}
