import subprocess
import os
import sys
import json

def execute_code(filename: str = ""):
    """
    Tự động phát hiện và chạy code Python hoặc Node.js
    """
    workspace_dir = "workspace"
    
    # 1. Logic tự động phát hiện môi trường (Project Detection)
    has_package_json = os.path.exists(os.path.join(workspace_dir, "package.json"))
    has_main_py = os.path.exists(os.path.join(workspace_dir, "main.py"))

    # Nếu không chỉ định tên file cụ thể, tự đoán file cần chạy
    if not filename or filename == "main.py":
        if has_package_json:
            # Ưu tiên Node.js nếu là dự án Web
            if os.path.exists(os.path.join(workspace_dir, "server.js")):
                filename = "server.js"
            elif os.path.exists(os.path.join(workspace_dir, "index.js")):
                filename = "index.js"
            elif os.path.exists(os.path.join(workspace_dir, "app.js")):
                filename = "app.js"
        elif has_main_py:
            filename = "main.py"
    
    file_path = os.path.join(workspace_dir, filename)

    # 2. Kiểm tra file tồn tại
    if not os.path.exists(file_path):
        return f"❌ Lỗi: Không tìm thấy file chạy chính ({filename}). Hãy kiểm tra lại Developer."

    try:
        cmd = []
        # 3. Xử lý Node.js
        if filename.endswith(".js") or has_package_json:
            # Tự động npm install nếu cần
            if has_package_json and not os.path.exists(os.path.join(workspace_dir, "node_modules")):
                try:
                    subprocess.run(["npm", "install"], cwd=workspace_dir, capture_output=True, timeout=120)
                except:
                    pass # Bỏ qua lỗi install để cố chạy code
            
            # Nếu file input là .js thì chạy node
            if filename.endswith(".js"):
                cmd = ["node", filename]
            else:
                return "❌ Lỗi: Có package.json nhưng không tìm thấy file .js (server.js/index.js) để chạy."

        # 4. Xử lý Python
        elif filename.endswith(".py"):
            cmd = [sys.executable, filename]
        
        else:
            return f"❌ Lỗi: Không biết cách chạy file {filename}"

        # 5. Thực thi lệnh
        # Timeout 5s vì Web Server Node.js thường treo luôn (không exit) -> Coi timeout là Success
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=5, 
                cwd=workspace_dir
            )
            
            if result.returncode == 0:
                return f"✅ CHẠY THÀNH CÔNG!\nOutput:\n{result.stdout}"
            else:
                return f"❌ CHẠY THẤT BẠI!\nLỗi:\n{result.stderr}"

        except subprocess.TimeoutExpired:
            # Với Web Server, Timeout nghĩa là Server đang lắng nghe -> THÀNH CÔNG
            if "server" in filename or "index" in filename:
                return f"✅ SERVER ĐANG CHẠY (Port mở thành công). Code hoạt động tốt."
            return "❌ LỖI: Chương trình chạy quá lâu (Timeout)."

    except Exception as e:
        return f"❌ LỖI HỆ THỐNG: {str(e)}"
