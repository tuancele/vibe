from typing import Dict, Any
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def run_architect(state: Dict[str, Any]) -> Dict[str, Any]:
    print("--- ARCHITECT AGENT PLANNING ---")
    messages = state.get("messages", [])
    user_request = messages[-1].content if messages else ""

    system_prompt = """Ban la Software Architect.
    Liet ke cac file can tao cho du an dua tren yeu cau.
    Chi liet ke danh sach file, khong viet code.
    """

    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_request)
    ])
    
    return {"messages": [response.content]}
