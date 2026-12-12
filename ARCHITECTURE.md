# Kiến trúc Sổ tay Git

## 1. Luồng xử lý

Sổ tay Git giúp sinh viên mới dùng Git hỏi bằng tiếng Việt về kho mã, staging, commit,
nhánh, đồng bộ và xung đột khi hợp nhất. Các câu hỏi về giao diện, dịch vụ và gói phí
GitHub nằm ngoài phạm vi. Agent hướng dẫn lệnh và người dùng tự thực hiện trong repo của mình.
Nguồn kiến thức là [Git Reference](https://git-scm.com/docs) và [Pro Git](https://git-scm.com/book/en/v2).

```mermaid
flowchart LR
    Mic[Micro trình duyệt] --> Input[SmallWebRTC input]
    Input --> STT[STT tiếng Việt]
    STT --> User[Gom lượt người dùng]
    User <-->|"phát hiện nói và kết thúc lượt"| VAD[Silero VAD và Smart Turn]
    User --> LLM[LLM]
    LLM <-->|search_knowledge| KB[FAQ Git]
    LLM --> TTS[TTS]
    TTS --> Output[SmallWebRTC output]
    Output --> Speaker[Loa hoặc tai nghe]
    Output --> Assistant[Gom lượt trợ lý]
    User -.-> Log[(Transcript JSONL)]
    Assistant -.-> Log
    VAD -.-> Observer[Observer độ trễ]
    Output -.-> Observer
    Observer -.-> Log
```

Trong cấu hình OpenAI, STT nhận âm thanh từ transport và dùng mốc dừng của VAD để hoàn tất
nhận dạng. Bộ gom lượt gửi văn bản và lịch sử hội thoại cho LLM. Bộ gom lượt phía trợ lý
lưu nội dung trả lời cùng trạng thái `interrupted` vào transcript mỗi phiên.

## 2. Cấu hình mặc định

| Thành phần | Provider hoặc model | Tham số | Lý do chọn |
| --- | --- | --- | --- |
| STT | OpenAI `gpt-4o-transcribe` | `AGENT_LANGUAGE=vi` | Câu tiếng Việt có xen tên lệnh Git tiếng Anh |
| LLM | OpenAI `gpt-4.1-mini` | `temperature=0.3`, `max_tokens=300` | Dùng function calling để lấy tài liệu và giữ câu trả lời ngắn |
| TTS | OpenAI Realtime `gpt-realtime-2.1-mini` | `marin`, tốc độ `1.0`, hướng dẫn đọc tiếng Việt | Đọc câu hướng dẫn thành tiếng từ văn bản |
| VAD và turn-taking | Silero VAD, Smart Turn mặc định của Pipecat | Dừng `0.2` giây, ngưỡng `0.7`, cho phép ngắt lời | Dùng mốc mặc định làm đối chứng khi thử khoảng dừng dài hơn |
| Knowledge base | `knowledge/faq.md`, 18 mục | `KB_TOP_K=3`, `KB_MIN_SCORE=0.20` | Giữ đủ 18 mục đúng và loại cả 6 câu ngoài phạm vi trong bộ đánh giá |

## 3. Grounding và log

System prompt yêu cầu LLM gọi `search_knowledge` trước mỗi câu hỏi kiến thức, giữ từ khóa
phân biệt ý định như “đã stage” và “chưa stage”, rồi bám vào mục liên quan của lượt hiện tại.
Tool bỏ dấu tiếng Việt, xếp hạng unigram và bigram theo IDF, ưu tiên tiêu đề và bỏ kết quả dưới
ngưỡng. Nếu `found=false` hoặc tài liệu tìm được không giải đáp câu hỏi, agent báo chưa có thông
tin và gợi ý chủ đề Git trong tài liệu. Câu mơ hồ cần một câu hỏi làm rõ. Câu chào và cảm ơn
có thể trả lời trực tiếp. Prompt yêu cầu tối đa hai câu ngắn và nêu thao tác chính trước.

`logs/transcript-*.jsonl` được bỏ qua bởi Git. Báo cáo chỉ trích nội dung cần thiết sau khi
loại thông tin cá nhân. Transcript ghi câu STT, câu bot và mẫu độ trễ, còn cấu hình API key
ở `.env` cục bộ. Pipeline không lưu tệp âm thanh.

## 4. Tuning và đo độ trễ

Đã chạy cùng bộ 24 câu ở năm ngưỡng `KB_MIN_SCORE`. Mốc `0.20` cho kết quả 24/24. Ở `0.10`,
một câu ngoài phạm vi bị nhận nhầm là câu hỏi về `git push -u`. Ở `0.25`, bốn câu đúng phạm vi
bị bỏ sót. Bảng chi tiết nằm trong [đánh giá offline](docs/EVALUATION.md#1-retrieval-offline).

Phép thử giọng nói dùng cùng năm câu ở vị trí 1, 4, 11, 16 và 22 trong `eval/questions.json`.
Mỗi cấu hình chạy một phiên riêng theo thứ tự trong bảng. Tệp câu hỏi được phát qua micro ảo
và chờ câu trả lời kết thúc trước lượt kế tiếp. Độ trễ trình duyệt tính từ cuối tệp câu hỏi
đến khi nhận được âm thanh đầu tiên của bot. Độ trễ máy chủ lấy từ `voice-agent latency` với
transcript tương ứng. “Bị cắt lời” đếm số lượt bot bắt đầu nói khi tệp câu hỏi còn phát.
Phép thử ngắt lời chủ động chạy trong video riêng.

| Cấu hình | Thay đổi so với mặc định | TB trình duyệt | p90 trình duyệt | TB máy chủ | Bị cắt lời | Đúng / tổng |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| **Đối chứng** | `.env.example` | **5.07 s** | 6.79 s | 4.79 s | 0/5 | 5/5 |
| A | `VAD_STOP_SECS=0.6` | 6.33 s | 7.43 s | 6.08 s | 0/5 | 5/5 |
| B | `VAD_STOP_SECS=1.0` | 6.22 s | 7.25 s | 5.96 s | 0/5 | 5/5 |
| C | `LLM_MAX_TOKENS=150` | 5.47 s | 7.15 s | 5.23 s | 0/5 | 4/5 |

Giữ `VAD_STOP_SECS=0.2` và `LLM_MAX_TOKENS=300`. Đối chứng có trung bình thấp nhất trên
trình duyệt và cả năm câu đều đạt. Tăng khoảng chờ VAD lên `0.6` hay `1.0` giây làm tăng
độ trễ trong phép thử. Bộ câu đọc ít ngập ngừng nên cả ba mức VAD đều có 0 lượt bị cắt.
Ở cấu hình C, STT nhận sai từ “stage” trong câu 4. LLM viết lại thành “chưa commit”, truy
vấn không tìm được mục phù hợp và agent từ chối. Mỗi cấu hình mới có năm lượt, nên độ trễ
còn nhạy với thời gian xử lý của dịch vụ và mạng trong từng phiên.

### Bonus C. Ghi độ trễ từng lượt

`TranscriptLatencyObserver` dùng `UserBotLatencyObserver` của Pipecat để ghi sự kiện
`user_to_bot_latency`. Mốc bắt đầu là thời điểm VAD xác nhận đã ngừng nói trừ khoảng chờ
im lặng. Mốc kết thúc là lúc transport phía máy chủ bắt đầu phát âm thanh bot. Khoảng này
bao gồm phần chờ VAD và thời gian xử lý từ STT đến TTS. Âm thanh còn phải đến và phát được trên
trình duyệt, nên cần số đo trên bản ghi để biết thời gian người dùng thực sự nghe thấy.
Lệnh `voice-agent latency` nhận đường dẫn một hoặc nhiều transcript, bỏ qua lời chào và in
số lượt, trung bình và p90 theo hạng gần nhất.
[Tài liệu observer của Pipecat](https://docs.pipecat.ai/api-reference/server/utilities/observers/user-bot-latency-observer).

## 5. Xử lý tình huống lỗi

| Tình huống | Hành vi | Bằng chứng hiện có |
| --- | --- | --- |
| Câu hỏi ngoài FAQ | Báo chưa có thông tin và gợi ý một chủ đề | Retrieval và phiên thoại từ chối đúng cả 6/6 câu ngoài phạm vi |
| Câu hỏi mơ hồ hoặc STT nghe sai | Prompt yêu cầu hỏi lại ngắn | Câu 12 bị STT nhận sai phần staging nên bot hỏi lại |
| Người dùng ngắt lời | Pipeline cho phép ngắt âm đang phát và nhận lượt mới | Demo ghi nhận `interrupted=true`, theo sau là lượt hỏi mới |
| Key thiếu, 401/403, 429 hoặc lỗi kết nối | `voice-agent check --online` báo lỗi cấu hình hoặc trạng thái API | Đã kiểm tra trường hợp thiếu key và trường hợp key hợp lệ |
| Người dùng im lặng | Agent chờ lượt mới sau lời chào | Các phiên chờ câu đầu khi không có tiếng nói ở đầu vào |

## 6. Tái lập kiểm thử

- Đã kiểm thử trên macOS 15.5, Apple M4, Python 3.13.18, Pipecat 1.18.0.
  CI cấu hình Python 3.12 trên Ubuntu. Các model STT, LLM và TTS chạy qua API nên máy cục bộ
  không cần GPU thuê.
- Phiên thoại dùng Chrome 158 ở chế độ tự động, kết nối WebRTC qua localhost, gọi OpenAI qua
  Internet và đưa tệp âm thanh tiếng Việt từ giọng `Linh` vào micro ảo.
- Chạy offline với `ruff check .`, `pytest -q` và `voice-agent eval`.
- Để đo qua WebRTC, tạo `.env` từ `.env.example`, điền OpenAI API key rồi chạy
  `voice-agent check --online` và `voice-agent run`. Mở `http://localhost:7860/client`.
