import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load API Key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ LỖI: Không tìm thấy GOOGLE_API_KEY trong file .env")
    exit()

print(f"🔑 Đang kiểm tra với Key: {api_key[:10]}...")

try:
    genai.configure(api_key=api_key)
    print("✅ Kết nối thành công! Đang lấy danh sách model...")
    
    # Lấy danh sách model hỗ trợ tạo nội dung (generateContent)
    models = [m for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    
    print("\n📋 DANH SÁCH MODEL BẠN ĐƯỢC DÙNG:")
    print("="*40)
    if not models:
        print("⚠️ Không tìm thấy model nào! (Có thể Key chưa được kích hoạt API)")
    
    found_valid = False
    for m in models:
        # In ra tên model sạch (bỏ chữ models/ ở đầu nếu cần)
        clean_name = m.name.replace("models/", "")
        print(f"🔹 {clean_name}")
        found_valid = True
        
    print("="*40)
    
    if found_valid:
        print("💡 GỢI Ý: Hãy copy một trong các tên trên vào dòng DEFAULT_MODEL trong file .env")
    
except Exception as e:
    print(f"\n❌ LỖI KẾT NỐI: {str(e)}")
