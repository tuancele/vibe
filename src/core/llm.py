import os
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    """Hàm khởi tạo kết nối với Model AI"""
    model_name = os.getenv("DEFAULT_MODEL", "gpt-4o")
    
    # 1. Cấu hình cho OpenAI
    if "gpt" in model_name:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("❌ Thiếu OPENAI_API_KEY")
        return ChatOpenAI(model=model_name, temperature=0, api_key=api_key)
    
    # 2. Cấu hình cho Claude
    elif "claude" in model_name:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("❌ Thiếu ANTHROPIC_API_KEY")
        return ChatAnthropic(model=model_name, temperature=0, api_key=api_key)
    
    # 3. Cấu hình cho Google Gemini (Mới thêm)
    elif "gemini" in model_name:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("❌ Thiếu GOOGLE_API_KEY")
        return ChatGoogleGenerativeAI(model=model_name, temperature=0, google_api_key=api_key)
    
    else:
        raise ValueError(f"Model {model_name} chưa được hỗ trợ!")
