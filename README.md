# 🌤️ AI Weather Agent - LLM Tool Calling Demo

Dự án này là một minh chứng thực tế về cách xây dựng một **AI Agent** có khả năng tương tác với thế giới thực thông qua cơ chế **Function/Tool Calling**. Khác với các Chatbot thông thường, Agent này có thể tự suy luận để gọi các API lấy dữ liệu thời tiết theo thời gian thực trước khi trả lời người dùng.

## ✨ Tính năng nổi bật

* **Tự động nhận diện ý định:** Phân tích câu hỏi của người dùng để quyết định có cần gọi công cụ hay không.
* **Trích xuất tham số (Entity Extraction):** Tự động bóc tách tên thành phố/địa điểm từ ngôn ngữ tự nhiên thành định dạng JSON chuẩn.
* **Tích hợp Tool Calling:** Demo quy trình 5 bước chuẩn mực của OpenAI API để khớp nối LLM với mã nguồn Python nội bộ.

## 🛠️ Công nghệ sử dụng

* **Ngôn ngữ:** Python 3.9+
* **LLM Provider:** OpenAI API (Sử dụng model `gpt-3.5-turbo` hoặc `gpt-4o`)
* **Thư viện lõi:** `openai`, `json`

## 🚀 Hướng dẫn cài đặt và chạy thử nghiệm

### Bước 1: Clone kho lưu trữ
\`\`\`bash
git clone https://github.com/your-username/ai-weather-agent.git
cd ai-weather-agent
\`\`\`

### Bước 2: Thiết lập môi trường ảo
Khuyến nghị sử dụng môi trường ảo (Virtual Environment) để tránh xung đột thư viện:
\`\`\`bash
python -m venv venv
# Active trên Windows:
venv\Scripts\activate
# Active trên Mac/Linux:
source venv/bin/activate
\`\`\`

### Bước 3: Cài đặt thư viện yêu cầu
\`\`\`bash
pip install -r requirements.txt
# (Hoặc nếu chưa có file requirements thì chạy: pip install openai)
\`\`\`

### Bước 4: Thiết lập API Key
Tạo một file `.env` ở thư mục gốc và thêm OpenAI API Key của bạn vào:
\`\`\`env
OPENAI_API_KEY=sk-your-api-key-here...
\`\`\`
*(Lưu ý: File `.env` đã được bỏ qua trong `.gitignore` để đảm bảo an toàn).*

### Bước 5: Chạy dự án
\`\`\`bash
python main.py
\`\`\`

## 🧠 Cách hệ thống hoạt động (Luồng xử lý)

1.  **Input:** Người dùng hỏi "Thời tiết ở Hà Nội hôm nay thế nào?"
2.  **Reasoning:** LLM nhận biết mình thiếu dữ liệu thời gian thực.
3.  **Action:** LLM trả về JSON lệnh gọi hàm: `{"name": "get_current_weather", "arguments": {"location": "Hà Nội"}}`.
4.  **Execution:** Code Python của chúng ta bắt được lệnh, thực thi lấy dữ liệu và trả kết quả thô về lại cho LLM.
5.  **Output:** LLM tổng hợp dữ liệu thô và trả lời tự nhiên cho người dùng.

---
*Được phát triển trong quá trình nghiên cứu từ Transformer đến AI Agent.*
