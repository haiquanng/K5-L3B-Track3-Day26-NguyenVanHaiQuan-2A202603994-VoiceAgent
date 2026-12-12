# Báo cáo nộp bài

## Người nộp

Nguyễn Văn Hải Quân · 2A202603994 · L3B · Bài cá nhân.

**Sổ tay Git** hỏi đáp tiếng Việt về thao tác Git trên dòng lệnh cho sinh viên.

## Video demo

[Video demo Sổ tay Git](https://drive.google.com/file/d/1QOf8XtebVgZNgh1zDayAOV23Fuw5Uq-5/view)
dài 1 phút 26 giây, có âm thanh. Google Drive cho phép bất kỳ ai có liên kết xem video.
Đầu vào là giọng đọc `Linh` của macOS đi qua micro ảo của Chrome và WebRTC.

1. Agent hướng dẫn dùng `git clone` để chép kho mã về máy.
2. Agent từ chối câu hỏi về giờ đóng cửa của thư viện.
3. Agent đang hướng dẫn xử lý xung đột thì người dùng chen vào hỏi cách quay về nhánh `main`.
   Bot ngừng lượt cũ và hỏi lại khi STT nghe sai tên nhánh.

## Khai báo sử dụng AI

| Công cụ | Phần đã dùng |
| --- | --- |
| OpenAI Codex | Đọc và rà soát lab, biên soạn FAQ từ tài liệu Git, viết bộ câu hỏi, chỉnh prompt, thêm observer và lệnh tổng hợp độ trễ, viết kiểm thử và cập nhật báo cáo. |
| macOS `say`, giọng `Linh` | Đọc bộ câu hỏi tiếng Việt cho kiểm thử và demo. |
| OpenAI API | STT, LLM và TTS của Sổ tay Git trong lúc chạy lab. |

Điểm retrieval lấy từ `voice-agent eval`. Kết quả thoại và độ trễ lấy từ các phiên WebRTC thật.
Xem [đánh giá](../docs/EVALUATION.md) và [kiến trúc](../ARCHITECTURE.md).
