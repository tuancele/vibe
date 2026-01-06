# Sử dụng Python 3.10 slim làm base cho nhẹ
FROM python:3.10-slim

# Thiết lập thư mục làm việc
WORKDIR /app

# 1. Cài đặt các công cụ hệ thống và Node.js
# Curl và Gnupg cần để tải NodeSource
RUN apt-get update && apt-get install -y \
    curl \
    git \
    build-essential \
    && curl -fsSL https://deb.nodesource.com/setup_18.x | bash - \
    && apt-get install -y nodejs \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Kiểm tra version (để log lúc build)
RUN node -v && npm -v && python3 --version

# 2. Cài đặt thư viện Python
COPY requirements.txt .
# Nâng cấp pip và cài requirements
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 3. Copy toàn bộ code vào container
COPY src/ src/
COPY config/ config/
# Copy file .env mẫu (nếu có) hoặc để user mount volume sau
# Ở đây ta copy tất cả trừ những file trong .dockerignore
COPY . .

# Tạo thư mục workspace để chứa code sinh ra
RUN mkdir -p workspace

# 4. Mở cổng 8501 (Streamlit)
EXPOSE 8501

# 5. Lệnh chạy mặc định
CMD ["streamlit", "run", "src/ui/app.py", "--server.address", "0.0.0.0"]
