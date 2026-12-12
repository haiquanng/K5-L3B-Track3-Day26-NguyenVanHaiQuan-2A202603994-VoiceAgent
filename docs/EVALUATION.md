# Đánh giá Sổ tay Git

## 1. Retrieval offline

Chạy `voice-agent eval` trên 18 mục FAQ với 24 câu hỏi. Điểm đạt khi mục đứng đầu
khớp nhãn mong đợi hoặc khi tool trả rỗng cho câu có `expect: null`.

```text
Retrieval accuracy: 100% (24/24)
```

| `KB_MIN_SCORE` | Đúng mục (trong phạm vi) | Trả rỗng đúng (ngoài phạm vi) | Tổng |
| --- | ---: | ---: | ---: |
| 0.10 | 18/18 | 5/6 | 23/24 |
| 0.15 | 18/18 | 6/6 | 24/24 |
| **0.20** | **18/18** | **6/6** | **24/24** |
| 0.25 | 14/18 | 6/6 | 20/24 |
| 0.30 | 11/18 | 6/6 | 17/24 |

Việc sửa cách diễn đạt của sáu tiêu đề FAQ nâng điểm từ 18/24 lên 24/24 ở ngưỡng `0.20` trên
cùng 24 câu. Bộ câu này được dùng để điều chỉnh tiêu đề và ngưỡng, nên kết quả chỉ phản ánh
hiệu năng trên bộ hiện tại. Ba câu ngoài phạm vi có nhắc đến tính năng GitHub như Actions,
quy tắc duyệt pull request và Copilot.

## 2. Kết quả bằng giọng nói

Phiên thoại cần `OPENAI_API_KEY` có quyền gọi STT, LLM và TTS. Đã kiểm tra ứng dụng khởi động
và `/client` trả HTTP 200. Chưa chạy các câu hỏi bằng micro nên chưa có transcript để chấm.

1. Kết nối phiên mới với cấu hình ở [kiến trúc](../ARCHITECTURE.md#2-cấu-hình-mặc-định).
2. Đọc đủ 24 câu trong [bộ đánh giá](../eval/questions.json), theo thứ tự. Câu JSON không dấu
   vẫn được đọc bằng tiếng Việt tự nhiên. Đợi hết từng câu trả lời rồi mới hỏi câu tiếp.
3. Lấy văn bản người dùng và trợ lý từ `logs/transcript-*.jsonl`. Với mỗi lượt, đối chiếu
   bản STT, lệnh và các cờ bot đọc, rồi ghi kết quả đúng, sai hoặc từ chối đúng cùng nguyên nhân.
4. Chạy `voice-agent latency` với transcript của phiên. Thử tình huống chen ngang trong
   một phiên riêng để kiểm tra bot dừng tiếng và nhận câu hỏi mới.

## 3. Tổng hợp

| Chỉ số bằng giọng nói | Kết quả |
| --- | --- |
| Trả lời đúng tài liệu | Chưa chấm / 18 câu |
| Từ chối đúng | Chưa chấm / 6 câu |
| Lượt có thông tin bịa | Chưa chấm |
| Lỗi STT làm sai câu trả lời | Chưa chấm |
| Latency trung bình và p90 | Chưa có mẫu trên phiên thoại |
| Ngắt lời và trả lời câu mới | Chưa kiểm chứng |

**Kiểm thử bonus C.** Bản gốc ghi 0 sự kiện độ trễ vào transcript. Kiểm thử mới chạy chính
observer Pipecat với một chuỗi frame có đồng hồ cố định, thu một sự kiện cho lượt hỏi và
không ghi mẫu cho lời chào. Kiểm thử CLI đọc hai tệp, bỏ qua bản ghi lời chào và tính trung
bình, p90 từ 10 mẫu kiểm thử. Các giá trị này kiểm chứng cách ghi và tính số liệu, không dùng
làm kết quả tuning qua micro.

## 4. Phân tích lỗi retrieval đã quan sát

| Câu hỏi | Quan sát | Điều chỉnh |
| --- | --- | --- |
| “Em muốn chép nguyên kho mã về máy…” | Tiêu đề ban đầu dùng “tải bản sao”. Điểm không đủ với câu nói “chép kho mã về máy”. | Đổi tiêu đề mục `git clone` để dùng cụm từ người mới thường hỏi. |
| “Muốn lấy cập nhật của đồng đội rồi tích hợp luôn…” | Phiên bản đầu xếp `git fetch` cao hơn `git pull`. | Nêu “lấy cập nhật rồi tích hợp” ngay trong tiêu đề `git pull`. |
| “Em đăng ký thi chứng chỉ tiếng Anh ở đâu?” | Ở ngưỡng `0.10`, `git push -u` khớp yếu và được trả về. | Giữ ngưỡng `0.20` để loại khớp yếu mà vẫn tìm được toàn bộ câu đúng phạm vi. |
