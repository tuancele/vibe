import os
import sys
import streamlit as st
from dotenv import load_dotenv

# --- QUAN TRỌNG: Load API Key từ file .env trước tiên ---
load_dotenv()

# Cấu hình trang
st.set_page_config(page_title="Vibe Coding Pro", page_icon="⚡", layout="wide")

# Thêm thư mục gốc vào đường dẫn hệ thống
sys.path.append(os.getcwd())

# Import các module của dự án
try:
    from src.engine.graph import app as workflow_app
    from src.tools.filesystem import list_files # Dùng hàm list_files thay vì get_project_files cũ
except ImportError as e:
    st.error(f"Lỗi Import: {e}")
    st.stop()

def main():
    st.title("⚡ Vibe Coding Factory")
    st.write("Hệ thống AI tự động viết code và tạo file.")

    # Sidebar: Hiển thị file trong workspace
    with st.sidebar:
        st.header("📂 Project Files")
        if st.button("Refresh Files"):
            pass
        
        try:
            files = list_files()
            if isinstance(files, list):
                for f in files:
                    st.code(f, language="text")
            else:
                st.write(files)
        except Exception as e:
            st.error(f"Không đọc được file: {e}")

    # Main Chat Interface
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    # Hiển thị lịch sử chat
    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Input người dùng
    if prompt := st.chat_input("Nhập yêu cầu (Ví dụ: Tạo game Rắn săn mồi bằng Python)"):
        # Lưu tin nhắn user
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Chạy AI Workflow
        with st.chat_message("assistant"):
            with st.spinner("AI đang suy nghĩ và code..."):
                try:
                    # Gọi Graph
                    initial_state = {"messages": [prompt]}
                    result = workflow_app.invoke(initial_state)
                    
                    # Lấy tin nhắn cuối cùng từ AI trả về
                    # (Lưu ý: Cấu trúc result phụ thuộc vào cách bạn define state)
                    messages = result.get("messages", [])
                    if messages:
                        last_msg = messages[-1]
                        response_content = last_msg.content if hasattr(last_msg, 'content') else str(last_msg)
                        
                        st.markdown(response_content)
                        st.session_state["messages"].append({"role": "assistant", "content": response_content})
                except Exception as e:
                    st.error(f"Lỗi khi chạy AI: {e}")

if __name__ == "__main__":
    main()
