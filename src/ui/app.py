import os
import sys
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="Vibe Coding Pro", page_icon="⚡", layout="wide")
sys.path.append(os.getcwd())

try:
    from src.engine.graph import app as workflow_app
    from src.tools.filesystem import list_files, zip_workspace
except ImportError as e:
    st.error(f"Lỗi Import: {e}")
    st.stop()

def main():
    st.title("⚡ Vibe Coding Factory")
    
    # Sidebar
    with st.sidebar:
        st.header("📂 Project Files")
        
        # Nút làm mới danh sách file
        if st.button("🔄 Refresh List"):
            pass
            
        files = list_files()
        if files:
            for f in files:
                st.text(f"📄 {f}")
            
            # Nút Download Zip
            st.divider()
            if st.button("📦 Prepare Download"):
                zip_path = zip_workspace()
                with open(zip_path, "rb") as fp:
                    st.download_button(
                        label="⬇️ Download Project (.zip)",
                        data=fp,
                        file_name="vibe_project.zip",
                        mime="application/zip"
                    )
        else:
            st.info("Chưa có file nào trong workspace.")

    # Chat Interface
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Nhập yêu cầu (Ví dụ: Tạo Landing Page giới thiệu bản thân bằng HTML/CSS)"):
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("AI đang Architect quy hoạch và Developer đang code..."):
                try:
                    initial_state = {"messages": st.session_state["messages"]}
                    result = workflow_app.invoke(initial_state)
                    
                    messages = result.get("messages", [])
                    if messages:
                        last_msg = messages[-1]
                        response_content = last_msg.content if hasattr(last_msg, 'content') else str(last_msg)
                        st.markdown(response_content)
                        st.session_state["messages"].append({"role": "assistant", "content": response_content})
                        
                        # Tự động refresh lại trang để hiện file mới (Experimental)
                        st.rerun() 
                except Exception as e:
                    st.error(f"Lỗi: {e}")

if __name__ == "__main__":
    main()
