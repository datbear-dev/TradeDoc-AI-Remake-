# TradeDoc-AI

**Trợ lý rà soát chứng từ ngoại thương và hỗ trợ nghiệp vụ xuất nhập khẩu.**

TradeDoc-AI giúp người dùng đối chiếu thông tin giữa các chứng từ, nhận diện điểm cần lưu ý trong hợp đồng, kiểm tra COA và tra cứu thuật ngữ thương mại. Ứng dụng có giao diện tiếng Việt, hỗ trợ nội dung Việt–Anh–Trung và có thể kết nối mô hình ngôn ngữ Ollama chạy cục bộ.

## Tính năng

- **Đối chiếu chứng từ:** kiểm tra thông tin giữa Hợp đồng, Commercial Invoice, Packing List và Bill of Lading; xuất kết quả thành CSV.
- **Rà soát hợp đồng:** nhận diện một số điều khoản và rủi ro cần xem xét thêm.
- **Kiểm tra COA:** trích xuất và đánh giá các chỉ tiêu chất lượng theo quy tắc hiện có trong ứng dụng.
- **Tra cứu và dịch thuật:** tìm thuật ngữ ngoại thương, hỗ trợ soạn và dịch tin nhắn thương mại Trung–Việt.
- **Trợ lý AI:** hỏi đáp theo nội dung chứng từ đang nhập, thông qua Ollama.
- **Nhập tài liệu:** tải tệp `.txt`, `.md`, `.log` hoặc PDF có lớp văn bản.
- **Tài khoản:** đăng ký, đăng nhập và đăng xuất; dữ liệu tài khoản được lưu trong SQLite.

## Yêu cầu

- Python 3.10 trở lên.
- Các thư viện Python trong `requirements.txt`.
- Ollama và một mô hình tương thích nếu muốn sử dụng hội thoại AI.

## Cài đặt và chạy

Mở Terminal tại thư mục dự án:

```powershell
python -m pip install -r requirements.txt
python app.py
```

Truy cập [http://localhost:8501](http://localhost:8501). Ở lần đầu, chọn **Tạo tài khoản** để đăng ký.

Để bật chatbot, khởi động Ollama và tải mô hình, ví dụ:

```powershell
ollama pull qwen2.5:14b
```

Mặc định ứng dụng kết nối Ollama tại `http://localhost:11434` và chọn mô hình `qwen2.5:14b`. Có thể cấu hình `OLLAMA_HOST` và `OLLAMA_MODEL` bằng biến môi trường. Nếu Ollama chưa kết nối, các công cụ rà soát vẫn sử dụng được; chatbot sẽ thông báo đang ở chế độ ngoại tuyến.

## Chạy bằng Docker Compose

```powershell
docker compose build
docker compose up -d
```

Sau khi khởi động, mở [http://localhost:8501](http://localhost:8501). Cơ sở dữ liệu được lưu trong `data/tradedoc.sqlite3` và gắn vào container để giữ lại khi khởi tạo lại ứng dụng. Có thể cấu hình `OLLAMA_HOST` và `OLLAMA_MODEL` qua biến môi trường trước khi chạy Compose.

## Dữ liệu và giới hạn

- Mật khẩu được lưu dưới dạng PBKDF2 hash có salt; ứng dụng không lưu mật khẩu gốc.
- Đường dẫn SQLite có thể thay đổi bằng biến `TRADEDOC_DB_PATH`.
- PDF scan dạng ảnh cần được OCR trước khi tải lên; ứng dụng trích xuất lớp văn bản có sẵn trong PDF.
- Chatbot gửi nội dung câu hỏi và chứng từ đang chọn tới máy chủ Ollama đã cấu hình. Kiểm tra lại phản hồi AI trước khi sử dụng cho quyết định nghiệp vụ.
- Các kết quả rà soát là công cụ hỗ trợ tham khảo, không thay thế việc kiểm tra hồ sơ đầy đủ bởi chuyên gia nghiệp vụ, ngân hàng, giám định hoặc tư vấn pháp lý.
- Nếu triển khai qua HTTPS, đặt `TRADEDOC_COOKIE_SECURE=true` để bật cờ Secure cho cookie phiên. Không đưa máy chủ HTTP trực tiếp ra Internet công cộng.

## Cấu trúc dự án

```text
TradeDoc-AI/
├── app.py                 # Web application và REST API
├── cli.py                 # Công cụ dòng lệnh
├── core/                  # Bộ phân tích và xử lý nghiệp vụ
├── sample_data/           # Bộ chứng từ minh họa
├── requirements.txt       # Thư viện phụ trợ
├── Dockerfile
├── docker-compose.yml
├── LICENSE                # Giấy phép MIT
└── README.md
```

## Tác giả

**Dat Bear** · [datbear-dev](https://github.com/datbear-dev)

## Giấy phép

TradeDoc-AI là phần mềm mã nguồn mở, phát hành theo giấy phép **MIT License**. Xem nội dung đầy đủ trong tệp [LICENSE](LICENSE).
