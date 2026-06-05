import requests
import json

# Địa chỉ mặc định của FastAPI server khi chạy bằng Uvicorn
BASE_URL = "http://127.0.0.1:8000"

def test_api():
    print("="*50)
    print("BẮT ĐẦU TEST API RAG")
    print("="*50)

    # 1. TEST ENDPOINT /upload
    print("\n[1] Đang gọi API POST /upload ...")
    upload_payload = {
        # Bạn có thể tự định nghĩa doc_id hoặc bỏ trống để server tự tạo
        "doc_id": "tailieu_ai_01",
        "text": "họ tên: Đoàn Quang Minh\nMSSV: 20120509\nLớp: D22\n\nRAG (Retrieval-Augmented Generation) là một kỹ thuật kết hợp giữa truy xuất thông tin và sinh ngôn ngữ tự nhiên. RAG giúp cải thiện khả năng trả lời câu hỏi của các mô hình ngôn ngữ lớn (LLM) bằng cách truy xuất thông tin liên quan từ một kho dữ liệu hoặc tài liệu đã được lưu trữ trước đó. Khi nhận được một câu hỏi, RAG sẽ tìm kiếm trong kho dữ liệu để lấy ra các đoạn văn bản có liên quan, sau đó sử dụng những đoạn này để hỗ trợ quá trình sinh câu trả lời chính xác và đầy đủ hơn."
    }
    
    try:
        upload_response = requests.post(f"{BASE_URL}/upload", json=upload_payload)
        upload_response.raise_for_status() # Kiểm tra lỗi HTTP (như 404, 500)
        
        print(f"-> Status Code: {upload_response.status_code}")
        print("-> Response JSON:")
        # In kết quả định dạng JSON cho dễ đọc
        print(json.dumps(upload_response.json(), indent=2, ensure_ascii=False))
        
    except requests.exceptions.RequestException as e:
        print(f"Lỗi khi gọi /upload: {e}")
        return 

    # 2. TEST ENDPOINT /ask
    print("\n[2] Đang gọi API POST /ask ...")
    ask_payload = {
        "question": "tên và mssv của bạn là gì?"
    }
    
    try:
        ask_response = requests.post(f"{BASE_URL}/ask", json=ask_payload)
        ask_response.raise_for_status()
        
        print(f"-> Status Code: {ask_response.status_code}")
        print("-> Response JSON:")
        print(json.dumps(ask_response.json(), indent=2, ensure_ascii=False))
        
    except requests.exceptions.RequestException as e:
        print(f"Lỗi khi gọi /ask: {e}")

if __name__ == "__main__":
    test_api()