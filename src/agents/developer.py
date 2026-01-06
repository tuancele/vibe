import re
from typing import Dict, Any
from langchain_core.messages import SystemMessage, HumanMessage
from src.tools.filesystem import save_code_to_file
from src.core.llm import get_llm

llm = get_llm()

def clean_code_content(code_text: str) -> str:
    cleaned = code_text.strip()
    if cleaned.startswith("```"):
        first_newline = cleaned.find("\n")
        if first_newline != -1:
            cleaned = cleaned[first_newline+1:]
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]
    return cleaned.strip()

def parse_and_save_files(ai_response: str) -> str:
    pattern = r"### FILENAME: (.*?)\n(.*?)###"
    matches = re.findall(pattern, ai_response, re.DOTALL)
    saved_files = []
    
    if matches:
        for filename, code in matches:
            clean_filename = filename.strip()
            final_code = clean_code_content(code)
            save_code_to_file(clean_filename, final_code)
            saved_files.append(clean_filename)
        return f"Đã tạo {len(saved_files)} files: {', '.join(saved_files)}"
    else:
        return "Không tìm thấy code hợp lệ."

def run_developer(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- 👨‍💻 DEVELOPER AGENT CODING ---")
    messages = state.get("messages", [])
    context = "\n".join([m.content if hasattr(m, 'content') else str(m) for m in messages])

    system_prompt = """Bạn là Senior Full-stack Developer (Python/Node.js).
    Nhiệm vụ: Viết code hoàn chỉnh cho TOÀN BỘ các file mà Architect đã lên kế hoạch.
    
    QUAN TRỌNG:
    1. Đừng lười biếng. Nếu Architect yêu cầu 2 file, hãy viết code cho cả 2 file trong cùng 1 câu trả lời.
    2. Định dạng bắt buộc:
    
    ### FILENAME: package.json
    { ... }
    ###
    
    ### FILENAME: server.js
    const express = ...
    ###
    
    3. Với Node.js: Luôn tạo package.json tối giản và server.js chạy được ngay.
    """

    ai_response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=context)
    ])

    result_msg = parse_and_save_files(ai_response.content)
    return {"messages": [result_msg]}
