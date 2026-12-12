# Báo cáo nộp bài

## Người nộp

Nguyễn Văn Hải Quân · 2A202603994 · L3B · Bài cá nhân.

Domain: **Sổ tay Git**, hỏi đáp tiếng Việt về thao tác Git trên dòng lệnh cho sinh viên.

## Video demo

Chưa có video Drive. Phiên ghi âm và quay màn hình cần một `OPENAI_API_KEY` dùng được.
Demo dài 1–2 phút, có tiếng và đủ ba tình huống:

1. Hỏi “Em muốn chép nguyên kho mã về máy để làm bài thì dùng lệnh gì?” và nghe hướng dẫn `git clone`.
2. Hỏi “Thư viện VinUni đóng cửa lúc mấy giờ?” và nghe agent từ chối.
3. Hỏi “Đang gộp hai nhánh mà báo xung đột trong cùng một file, em xử lý tiếp sao?”. Khi bot
   đang nói, chen vào “Quay về nhánh main kiểu gì?” để kiểm tra bot dừng và xử lý lượt mới.

Video nộp trên Google Drive với quyền **Bất kỳ ai có đường liên kết đều xem được**.

## Khai báo sử dụng AI

| Công cụ | Phần đã dùng |
| --- | --- |
| OpenAI Codex | Đọc và rà soát lab, biên soạn FAQ từ tài liệu Git, viết bộ câu hỏi, chỉnh prompt, thêm observer và lệnh tổng hợp độ trễ, viết kiểm thử và cập nhật báo cáo. |

Điểm retrieval lấy từ `voice-agent eval`. Kết quả thoại và độ trễ thực tế sẽ lấy từ phiên
chạy với micro. Xem [đánh giá](../docs/EVALUATION.md) và [kiến trúc](../ARCHITECTURE.md).
