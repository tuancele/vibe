import subprocess
import os
import sys

def execute_code(filename: str = "main.py"):
    """
    Chạy file Python trong môi trường hiện tại và trả về kết quả hoặc lỗi.
    """
    workspace_dir = "workspace"
    file_path = os.path.join(workspace_dir, filename)
    
    # 1. Kiểm tra tồn tại (Dùng đường dẫn đầy đủ từ root để check)
    if not os.path.exists(file_path):
        return f"Lỗi: Không tìm thấy file {filename} tại {file_path}"

    try:
        # 2. Chạy file
        # FIX QUAN TRỌNG: Vì cwd=workspace_dir, nên command chỉ cần tên file (filename)
        # thay vì đường dẫn đầy đủ (file_path).
        result = subprocess.run(
            [sys.executable, filename], 
            capture_output=True,
            text=True,
            timeout=10,
            cwd=workspace_dir # Đã chuyển ngữ cảnh vào thư mục workspace
        )
        
        # Nếu chạy thành công (return code = 0)
        if result.returncode == 0:
            return f"✅ CHẠY THÀNH CÔNG!\nOutput:\n{result.stdout}"
        else:
            # Nếu có lỗi
            return f"❌ CHẠY THẤT BẠI!\nLỗi:\n{result.stderr}"
            
    except subprocess.TimeoutExpired:
        return "❌ LỖI: Chương trình chạy quá lâu (Timeout > 10s)."
    except Exception as e:
        return f"❌ LỖI HỆ THỐNG: {str(e)}"
