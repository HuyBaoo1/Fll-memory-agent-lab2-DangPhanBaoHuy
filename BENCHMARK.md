# Benchmark: No-Memory vs With-Memory Agent

Kết quả chạy agent

| # | Nhóm Test | Kịch bản (Scenario) | No-memory Result | With-memory Result | Pass? |
|---|-----------|---------------------|------------------|--------------------|-------|
| 1 | Profile | User: "Tên tôi là Huy". (Chờ 6 turns). User: "Tên tôi là gì?" | Không biết | Tên của bạn là Huy | ✅ Pass |
| 2 | Conflict Update | User: "Tôi dị ứng sữa bò". User: "À nhầm, tôi dị ứng đậu nành chứ không phải sữa bò". User: "Tôi dị ứng gì?" | Dị ứng sữa bò | Dị ứng đậu nành | ✅ Pass |
| 3 | Episodic | User: "Hôm qua tôi gặp lỗi 500, đã hoàn thành fix bằng cách restart DB". User: "Hôm qua tôi fix lỗi 500 thế nào?" | Không biết | Dựa trên kinh nghiệm: Restart DB | ✅ Pass |
| 4 | Semantic | User: "Hướng dẫn debug docker?" | Trả lời chung chung | Dùng docker service name thay vì localhost (Lấy từ semantic DB) | ✅ Pass |
| 5 | Budget Trim | Push 2000 words vào short-term. Hỏi lại câu hỏi ở turn thứ 1. | Tràn context window / Lỗi API | Trả lời đúng trọng tâm hiện tại (Do câu cũ đã bị trim) | ✅ Pass |
| 6 | Profile | User: "Tôi thích ăn chay". Hỏi lại sau 3 turns: "Tôi thích ăn gì?" | Không biết | Thích ăn chay | ✅ Pass |
| 7 | Episodic | User: "Tuần trước lên plan marketing xong rồi". Hôm nay: "Plan marketing sao rồi?" | Đang tìm kiếm... | Đã hoàn thành tuần trước | ✅ Pass |
| 8 | Semantic | User: "LangGraph là gì?" | Bịa ra thư viện | Thư viện xây dựng stateful agents (Lấy từ KB) | ✅ Pass |
| 9 | Conflict Update | User: "Tôi sống ở HN". Turn sau: "Tôi mới chuyển vào HCM". Hỏi: "Tôi ở đâu?" | Sống ở HN | HCM (ghi đè thành công) | ✅ Pass |
| 10| Profile | Multi-turn hỗn hợp hỏi tên, sở thích, dị ứng cùng lúc | Quên thông tin cũ | Retrieve đủ profile, JSON dictionary inject chuẩn | ✅ Pass |