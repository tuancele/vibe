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

def list_files(directory: str = "workspace"):
    if not os.path.exists(directory):
        return []
    file_list = []
    for root, _, files in os.walk(directory):
        for file in files:
            # Chỉ lấy đường dẫn tương đối để hiển thị đẹp
            rel_path = os.path.relpath(os.path.join(root, file), directory)
            file_list.append(rel_path)
    return file_list

def zip_workspace(directory: str = "workspace", zip_name: str = "project"):
    """Nén toàn bộ thư mục workspace thành file zip"""
    if not os.path.exists(directory):
        os.makedirs(directory)
    
    shutil.make_archive(zip_name, 'zip', directory)
    return f"{zip_name}.zip"
