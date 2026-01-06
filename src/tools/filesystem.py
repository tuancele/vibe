import os
import shutil

def save_code_to_file(filepath: str, content: str):
    try:
        base_dir = "workspace"
        full_path = os.path.join(base_dir, filepath)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Da luu file thanh cong tai: {full_path}"
    except Exception as e:
        return f"Loi khi luu file: {str(e)}"

def read_file(filepath: str):
    """Đọc nội dung file để Reviewer kiểm tra"""
    try:
        base_dir = "workspace"
        full_path = os.path.join(base_dir, filepath)
        if not os.path.exists(full_path):
            return "File không tồn tại."
        
        with open(full_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Lỗi đọc file: {str(e)}"

def list_files(directory: str = "workspace"):
    if not os.path.exists(directory):
        return []
    file_list = []
    for root, _, files in os.walk(directory):
        for file in files:
            rel_path = os.path.relpath(os.path.join(root, file), directory)
            file_list.append(rel_path)
    return file_list

def zip_workspace(directory: str = "workspace", zip_name: str = "project"):
    if not os.path.exists(directory):
        os.makedirs(directory)
    shutil.make_archive(zip_name, 'zip', directory)
    return f"{zip_name}.zip"
