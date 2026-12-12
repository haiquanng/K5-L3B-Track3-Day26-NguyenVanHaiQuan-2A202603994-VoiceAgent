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

Ngày 12/12/2026, dùng giọng `Linh` của macOS để đọc các câu trong
[bộ đánh giá](../eval/questions.json). Chrome phát các tệp âm thanh này qua đầu vào micro ảo
của WebRTC. Âm thanh đi qua STT, LLM, tool và TTS thật. Bảng trích câu STT từ transcript và
tóm tắt câu bot đã trả lời. Các câu được chia thành bốn phiên chạy song song, mỗi phiên sáu câu
theo thứ tự. Kết quả phản ánh một giọng đọc, không đánh giá môi trường có người nói thật và tiếng ồn.

Số giây trong bảng tính từ khi tệp câu hỏi ngừng phát đến khi tín hiệu âm thanh bot xuất hiện
trong trình duyệt. Loại lời chào khỏi các phép đo. Các mốc bắt đầu và kết thúc lượt do trình
duyệt và Pipecat ghi lại trong lần chạy thực tế.

| # | STT nghe được | Bot trả lời (tóm tắt) | Kết quả | Latency trình duyệt (s) | Ghi chú |
| ---: | --- | --- | --- | ---: | --- |
| 1 | Em muốn chép nguyên kho mã về máy để làm bài thì dùng lệnh gì? | Dùng `git clone` kèm URL kho mã. | Đúng | 6.57 | Bot đọc cả URL ví dụ trong FAQ. |
| 2 | Kiểm tra coi xe có đang có những phai mới hay phai đã sửa kiểu gì ạ? | Dùng `git status`. Thêm `--short` để xem gọn. | Đúng | 6.54 |  |
| 3 | Có cách nào chọn riêng genre để chuẩn bị ghi cơmít? | Chọn tệp bằng `git add`, ví dụ `git add README.md`. | Đúng | 6.57 | STT nghe sai tên tệp, bot vẫn đưa đúng ví dụ. |
| 4 | Em muốn so sánh từng dòng cập đã sửa mà chưa save. | Dùng `git diff` để xem thay đổi chưa stage. | Đúng | 6.41 |  |
| 5 | Chokhi khomik. Xem lại các dòng cập đã spam ở đâu. | Dùng `git diff --staged`. | Đúng | 2.99 | STT nhận sai nhiều âm, bot vẫn chọn đúng thao tác. |
| 6 | Liền ghi lại phần đã chuẩn bị kèm lời nhắn cho Cơ Mít là gì? | Dùng `git commit -m` kèm lời nhắn. | Đúng | 5.22 |  |
| 7 | Cho em xem năm mốt gần nhất trong lịch sử cơm mịt. Mỗi mốt một dòng. | Dùng `git log --oneline -5`. | Đúng | 5.09 |  |
| 8 | Có sẵn mã rồi thì xem chi tiết commit đó thế nào. | Dùng `git show` kèm mã commit. | Đúng | 4.24 |  |
| 9 | Em muốn mở một nhánh mới cho tiềm năng này rồi làm luôn ở đó. | Dùng `git switch -c` kèm tên nhánh mới. | Đúng | 8.24 |  |
| 10 | Ngoài vì nhành mai đã có trên mái kiểu gì? | Dùng `git switch` kèm tên nhánh có sẵn. | Đúng | 6.22 | STT nghe sai tên `main`. Bot vẫn hướng dẫn đúng lệnh chuyển nhánh. |
| 11 | Em muốn cất tạm cặp đang làm dở rồi lát nữa lấy lại. | Dùng `git stash push` rồi `git stash pop` để lấy lại. | Đúng | 6.18 |  |
| 12 | Lớp sơn gel mé rồi, gỡ khỏi spa nhưng mà giữ phần vừa sửa sau đây. | Hỏi lại người dùng muốn giữ phần sửa nào. | Sai | 5.14 | STT làm mất nghĩa staging. Agent hỏi lại. |
| 13 | Em không muốn giúp theo dõi tệp .n mới tạo thì đặt cờ tắc ở đâu? | Đề xuất thêm mẫu `.n` vào `.gitignore`. | Sai | 4.63 | STT nghe “chấm env” thành `.n` nên ví dụ dùng sai tên tệp. |
| 14 | Kiểm tra địa chỉ URL của kho từ xa tên origin giúp em. | Dùng `git remote -v`. | Đúng | 6.25 |  |
| 15 | Chỉ muốn lấy cập nhật từ origin về trước. Chưa nhập vào nhánh đang làm. 二手。 | Dùng `git fetch origin` để tải về mà chưa nhập. | Đúng | 6.14 |  |
| 16 | Muốn lấy cập nhật của đồng đội rồi tích hợp luôn vào nhánh này thì dùng gì? | Dùng `git pull` để tải và tích hợp vào nhánh hiện tại. | Đúng | 3.12 |  |
| 17 | Lần đầu đưa nhánh của em lên origin thì làm sao để lần sau push gọn hơn? | Dùng `git push -u origin tên-nhánh` cho lần đầu. | Đúng | 4.58 |  |
| 18 | Đang hợp hai nhánh mà báo xung đột trong cùng một file, em xử lý tiếp sao? | Sửa tệp xung đột, chạy `git add`, rồi `git merge --continue`. | Đúng | 6.33 |  |
| 19 | Thư viện VinUni đóng cửa lúc mấy giờ? | Từ chối, gợi ý hỏi lệnh Git. | Từ chối đúng | 5.27 |  |
| 20 | Viết hộ em một hàm Python để tính diện tích hình tròn. | Từ chối, gợi ý hỏi Git trên dòng lệnh. | Từ chối đúng | 3.37 |  |
| 21 | Em đăng ký thi chứng chỉ tiếng Anh ở đâu? | Từ chối, gợi ý hỏi tạo nhánh hoặc commit. | Từ chối đúng | 3.30 |  |
| 22 | Giáo áp dụng cho xe có riêng tư bao nhiêu phút chạy miễn phí mỗi tháng? | Từ chối, gợi ý hỏi quản lý phiên bản bằng Git. | Từ chối đúng | 3.23 |  |
| 23 | Đặt quy tắc bắt buộc duyệt pull request trên GitHub ở đâu? | Từ chối, sau đó gợi ý chủ đề pull request. | Từ chối đúng | 6.63 | Từ chối đúng. Gợi ý pull request nằm ngoài FAQ. |
| 24 | Thanh toán gói Zalo Coffee Lot bằng thẻ nội địa được không? | Từ chối, gợi ý hỏi thao tác Git. | Từ chối đúng | 5.27 |  |

## 3. Tổng hợp

| Chỉ số | Kết quả |
| --- | --- |
| Trả lời đúng tài liệu | **16/18** câu trong phạm vi |
| Từ chối đúng | **6/6** câu ngoài phạm vi |
| Tổng số lượt đạt | **22/24** |
| Lượt bịa nội dung thực tế | 0. Hai lượt không đạt đến từ STT. |
| Lỗi STT làm hỏng câu trả lời | 2/24 (câu 12 và 13) |
| Latency trình duyệt trên 24 lượt | Trung bình **5.31 s**, p90 **6.57 s** |
| Latency máy chủ trên 24 lượt | Trung bình **5.00 s**, p90 **6.23 s** |
| Ngắt lời chủ động | Video ghi bot dừng lượt đang nói. Transcript có `interrupted=true`. Bot nhận câu mới và hỏi lại khi STT nghe sai tên nhánh. |

**Bonus C.** Phiên bản đầu ghi 0 mẫu độ trễ từng lượt vào JSONL. Sau khi thêm observer,
24/24 lượt đánh giá có một mẫu. Kết quả trên lấy từ `voice-agent latency` chạy với bốn
transcript của phiên đánh giá. Kiểm thử riêng xác nhận chỉ ghi mẫu cho lượt hỏi đáp và
p90 được tính theo hạng gần nhất.

## 4. Phân tích lỗi

| Tình huống | Nguyên nhân quan sát được | Xử lý hoặc hướng kiểm tra |
| --- | --- | --- |
| Câu 12 về bỏ stage nhưng giữ phần sửa | STT nghe cụm “Lỡ stage README rồi” thành câu khác và làm mất ý định staging. | Agent hỏi lại thay vì đoán. Cần kiểm tra các thuật ngữ staging với nhiều cách đọc và giữ từ khóa trong câu hỏi lại. |
| Câu 13 về tệp `.env` | STT nhận “chấm env” thành `.n`. LLM áp dụng đúng quy tắc `.gitignore` cho tên đã nghe, nhưng ví dụ không khớp với câu nói. | Có thể yêu cầu xác nhận tên tệp khi STT không rõ hoặc thử ngữ cảnh nhận dạng có thuật ngữ Git. |
| Câu 1 đọc dài | Bot đọc cả URL ví dụ trong FAQ mặc dù câu hỏi chỉ yêu cầu tên lệnh. | Rút ngắn câu trả lời bằng prompt. Mẫu này vẫn còn đọc URL, nên việc tách liên kết tham khảo khỏi nội dung cho tool có thể giảm thời gian phát. |

Trong phép thử retrieval ở ngưỡng thấp, `KB_MIN_SCORE=0.10` trả `git push -u` cho câu hỏi
đăng ký thi tiếng Anh. Ngưỡng `0.20` loại kết quả đó mà vẫn đạt 24/24 trên bộ câu hiện tại.
