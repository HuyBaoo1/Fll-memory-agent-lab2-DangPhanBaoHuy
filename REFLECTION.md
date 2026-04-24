# Reflection: Privacy & Limitations

## 1. Rủi ro PII (Personally Identifiable Information) và Privacy
* **Nhận diện rủi ro:** Hệ thống lưu trữ Long-term profile (tên, dị ứng, địa chỉ) là **nhạy cảm nhất**. Nếu vector/semantic DB bị inject prompt độc hại, agent có thể vô tình rò rỉ profile của User này sang phiên làm việc của User khác.
* **Consent & Deletion:** Hiện tại hệ thống chưa có cơ chế Time-To-Live (TTL) hay chức năng `forget()`. Nếu user yêu cầu xóa dữ liệu (Quyền được lãng quên), hệ thống cần phải xóa đồng thời ở `profile.json` (Long-term) và quét cả `episodes.json` (Episodic) để purge triệt để.
* **Hậu quả của Retrieval sai:** Nếu retrieve sai thông tin (ví dụ: lấy nhầm thông tin dị ứng đậu nành thành không dị ứng gì), agent có thể đưa ra lời khuyên ăn uống gây nguy hiểm tới sức khỏe người dùng.

## 2. Hạn chế kỹ thuật (Technical Limitations)
* **Scale-out Limitation:** Việc dùng file JSON cục bộ (`profile.json`, `episodes.json`) sẽ gây ra tình trạng khóa tệp (file lock/race condition) nếu có nhiều request đồng thời. Khi scale, bắt buộc phải đổi backend sang Redis/PostgreSQL.
* **Xung đột logic phức tạp:** Hệ thống hiện xử lý conflict update bằng cách overwrite key đơn giản. Nếu câu văn phức tạp (VD: "Tôi dị ứng đậu nành nhưng dạo này ăn được một chút"), LLM/Regex hiện tại có thể phân tách sai fact.
* **Context Budget:** Việc đánh giá token budget đang dùng Word Count có độ lệch lớn so với Token thật của LLM (Tiktoken). Nếu xử lý ngôn ngữ tiếng Việt (thường tốn nhiều tokens hơn tiếng Anh), rủi ro tràn Context Window (Max Token Limit) vẫn có thể xảy ra.