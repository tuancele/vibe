from typing import TypedDict, List, Dict, Any

class ProjectState(TypedDict):
    """
    Bộ nhớ chung của cả dây chuyền sản xuất.
    """
    # Đầu vào từ người dùng
    user_request: str
    
    # Kết quả từ Architect
    project_name: str
    file_structure: List[str]  # Danh sách file cần tạo: ["main.py", "utils.py", ...]
    
    # Kết quả từ Developer
    generated_code: Dict[str, str] # {"main.py": "import os...", "utils.py": "def..."}
    
    # Trạng thái hệ thống
    logs: List[str]
    status: str
