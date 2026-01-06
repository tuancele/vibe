from typing import Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from src.tools.filesystem import save_code_to_file

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def run_developer(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- DEVELOPER AGENT CODING ---")
    messages = state.get("messages", [])
    context = "\n".join([m.content if hasattr(m, 'content') else str(m) for m in messages])

    system_prompt = """Ban la Senior Developer.
    Viet code cho file main.py dua tren yeu cau.
    QUAN TRONG: Tra ve dinh dang sau:
    FILENAME: main.py
    CODE:
    <code o day>
    """

    ai_response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=context)
    ])

    content = ai_response.content
    filename = "main.py"
    code_body = content

    if "FILENAME:" in content and "CODE:" in content:
        parts = content.split("CODE:")
        filename_line = parts[0].replace("FILENAME:", "").strip()
        code_body = parts[1].strip()
        if filename_line: filename = filename_line

    save_result = save_code_to_file(filename, code_body)
    
    return {"messages": [f"Da viet code cho {filename}. {save_result}"]}
