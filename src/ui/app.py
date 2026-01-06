import os
import sys
import shutil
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
    st.title("⚡ Vibe Coding Factory v2.0 (Docker Edition)")
    
    # --- SIDEBAR ---
    with st.sidebar:
        st.header("⚙️ Control Panel")
        
        # Nút 1: Xóa bộ nhớ Chat
        if st.button("🧠 Clear Memory (Chat)", type="primary"):
            st.session_state["messages"] = []
            st.rerun()
        
        # Nút 2: Xóa sạch File rác (MỚI)
        if st.button("🗑️ Delete All Files (Disk)", type="secondary"):
            folder = "workspace"
            for filename in os.listdir(folder):
                file_path = os.path.join(folder, filename)
                try:
                    if os.path.isfile(file_path) or os.path.islink(file_path):
                        os.unlink(file_path)
                    elif os.path.isdir(file_path):
                        shutil.rmtree(file_path)
                except Exception as e:
                    st.error(f"Failed to delete {file_path}. Reason: {e}")
            st.success("Workspace cleaned!")
            st.rerun()
            
        st.divider()
        
        st.header("📂 Workspace Files")
        if st.button("🔄 Refresh Files"):
            pass
        try:
            files = list_files()
            if files:
                for f in files:
                    st.text(f"📄 {f}")
                st.divider()
                if st.button("📦 Download Zip"):
                    zip_path = zip_workspace()
                    with open(zip_path, "rb") as fp:
                        st.download_button("⬇️ Download Project", fp, "project.zip", "application/zip")
            else:
                st.info("Empty workspace.")
        except Exception:
            pass

    # --- CHAT HISTORY ---
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # --- INPUT ---
    if prompt := st.chat_input("Nhập yêu cầu (VD: Node.js Express Server)"):
        st.session_state["messages"].append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            final_response = ""
            try:
                # Gửi kèm hướng dẫn Architect ưu tiên file
                initial_state = {
                    "messages": st.session_state["messages"],
                    "retry_count": 0,
                    "status": "start",
                    "review_status": "pending"
                }
                config = {"recursion_limit": 50}

                with st.spinner("AI Team đang làm việc..."):
                    for event in workflow_app.stream(initial_state, config=config):
                        for agent_name, state_data in event.items():
                            emoji_map = {
                                "researcher": "🕵️ Researcher",
                                "architect": "🏗️ Architect",
                                "developer": "👨‍💻 Developer",
                                "reviewer": "🧐 Reviewer",
                                "debugger": "🐞 Debugger"
                            }
                            agent_label = emoji_map.get(agent_name, agent_name)
                            messages = state_data.get("messages", [])
                            if messages:
                                last_msg = messages[-1]
                                content = last_msg.content if hasattr(last_msg, 'content') else str(last_msg)
                                with st.expander(f"{agent_label} vừa hoạt động", expanded=True):
                                    st.markdown(content)
                                if agent_name in ["developer", "debugger"]:
                                    final_response = content

                st.success("✅ Quy trình hoàn tất!")
                if final_response:
                    st.session_state["messages"].append({"role": "assistant", "content": final_response})

            except Exception as e:
                st.error(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
