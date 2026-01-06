import os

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
        return "Thu muc chua ton tai."
    file_list = []
    for root, _, files in os.walk(directory):
        for file in files:
            file_list.append(os.path.join(root, file))
    return file_list
