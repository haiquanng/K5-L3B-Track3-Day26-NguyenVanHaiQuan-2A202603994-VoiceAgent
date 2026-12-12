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
có thể trả lời trực tiếp. Agent dùng tối đa ba câu ngắn theo mặc định để TTS đọc tự nhiên.

`logs/transcript-*.jsonl` được bỏ qua bởi Git. Báo cáo chỉ trích nội dung cần thiết sau khi
loại thông tin cá nhân. Transcript ghi câu STT, câu bot và mẫu độ trễ, còn cấu hình API key
ở `.env` cục bộ. Pipeline không lưu tệp âm thanh.

## 4. Tuning và đo độ trễ

Đã chạy cùng bộ 24 câu ở năm ngưỡng `KB_MIN_SCORE`. Mốc `0.20` cho kết quả 24/24. Ở `0.10`,
một câu ngoài phạm vi bị nhận nhầm là câu hỏi về `git push -u`. Ở `0.25`, bốn câu đúng phạm vi
bị bỏ sót. Bảng chi tiết nằm trong [đánh giá offline](docs/EVALUATION.md#1-retrieval-offline).

Phép thử giọng nói dùng cùng năm câu ở vị trí 1, 4, 11, 16 và 22 trong `eval/questions.json`.
Mỗi cấu hình chạy một phiên, chờ câu trả lời xong rồi mới hỏi câu tiếp theo. Dùng tay bấm giờ
hoặc dấu thời gian trên bản ghi để đo từ lúc ngừng nói đến khi nghe tiếng đầu tiên, đồng thời
lấy số đo phía máy chủ từ `voice-agent latency logs/transcript-<session>.jsonl`. So sánh
độ trễ, số lần bot bắt đầu trả lời giữa câu và số câu đúng. Phép thử ngắt lời chủ động chạy
riêng để tránh lẫn với việc bot cắt câu của người dùng.

| Cấu hình | Thay đổi so với mặc định | Latency TB | Bị cắt lời | Đúng / tổng |
| --- | --- | --- | --- | --- |
| Đối chứng | `.env.example` | Chưa đo | Chưa đo | Chưa chấm |
| A | `VAD_STOP_SECS=0.6` | Chưa đo | Chưa đo | Chưa chấm |
| B | `VAD_STOP_SECS=1.0` | Chưa đo | Chưa đo | Chưa chấm |
| C | `LLM_MAX_TOKENS=150` | Chưa đo | Chưa đo | Chưa chấm |

Giữ mặc định `VAD_STOP_SECS=0.2` trong cấu hình hiện tại. Các phép thử thoại và lựa chọn dựa
trên số đo thoại đang chờ một `OPENAI_API_KEY` dùng được cho ba dịch vụ OpenAI.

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
| Câu hỏi ngoài FAQ | Báo chưa có thông tin, gợi ý hỏi chủ đề có trong FAQ | Retrieval trả rỗng cho 6/6 câu ngoài phạm vi |
| Câu hỏi mơ hồ hoặc STT nghe sai | Prompt yêu cầu hỏi lại ngắn | Cần chạy thoại để kiểm tra |
| Người dùng ngắt lời | Pipeline cho phép ngắt âm đang phát và nhận lượt mới | Cần chạy thoại để kiểm tra |
| Key thiếu, 401/403, 429 hoặc lỗi kết nối | `voice-agent check --online` báo lỗi cấu hình hoặc trạng thái API | Đã kiểm tra thiếu key cục bộ |
| Người dùng im lặng | Agent chờ lượt mới sau lời chào | Cần chạy thoại để kiểm tra |

## 6. Tái lập kiểm thử

- Đã kiểm thử trên macOS 15.5, Apple M4, Python 3.13.18, Pipecat 1.18.0.
  CI cấu hình Python 3.12 trên Ubuntu. Các model STT, LLM và TTS chạy qua API nên máy cục bộ
  không cần GPU thuê.
- Chạy offline với `ruff check .`, `pytest -q` và `voice-agent eval`.
- Để đo qua WebRTC, tạo `.env` từ `.env.example`, điền OpenAI API key rồi chạy
  `voice-agent check --online` và `voice-agent run`. Mở `http://localhost:7860/client`.
