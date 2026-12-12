# Sổ tay Git cho sinh viên

Tài liệu hỏi đáp về Git trên dòng lệnh, biên soạn từ [Git Reference](https://git-scm.com/docs)
và [Pro Git](https://git-scm.com/book/en/v2). Các lệnh dùng nhánh và tệp ví dụ.

## Chép kho mã về máy với git clone
Dùng `git clone URL` để tải kho Git vào một thư mục mới, ví dụ `git clone https://github.com/octocat/Hello-World.git`. Git tải lịch sử và tạo bản làm việc cục bộ.

## Kiểm tra trạng thái tệp với git status
Chạy `git status` để biết đang ở nhánh nào, tệp nào mới, tệp nào đã sửa và thay đổi nào đã được đưa vào vùng chuẩn bị. Dùng `git status --short` nếu muốn xem danh sách gọn hơn.

## Chọn tệp cần chuẩn bị cho commit với git add
Chạy `git add README.md` để đưa nội dung hiện tại của tệp đó vào vùng chuẩn bị cho commit tiếp theo. Nếu sửa tệp thêm sau đó, chạy lại lệnh để lấy phiên bản mới.

## Xem các dòng đã sửa nhưng chưa stage với git diff
Chạy `git diff` để xem chênh lệch giữa tệp làm việc và vùng chuẩn bị. Ví dụ, `git diff -- README.md` chỉ hiện các dòng đã sửa nhưng chưa stage của tệp đó.

## Xem các dòng đã stage trước khi commit với git diff --staged
Chạy `git diff --staged` để xem những dòng thay đổi đang được chuẩn bị cho commit tiếp theo. Có thể thêm `-- README.md` để chỉ xem một tệp.

## Ghi phần đã chuẩn bị kèm lời nhắn với git commit
Sau khi dùng `git add`, chạy `git commit -m "Cap nhat huong dan"` để ghi nội dung đã stage vào lịch sử cục bộ. Nội dung sửa ngoài vùng chuẩn bị sẽ chờ commit khác.

## Xem danh sách lịch sử commit với git log
Chạy `git log --oneline -5` để xem năm commit gần đây trong lịch sử nhánh hiện tại. Mỗi dòng cho biết mã rút gọn và dòng đầu thông điệp commit.

## Xem chi tiết một commit theo mã với git show
Dùng `git show abc1234`, thay `abc1234` bằng mã commit thật, để xem thông tin và bản thay đổi của commit đó. Dùng `git show HEAD` để xem commit hiện tại.

## Mở nhánh mới cho tính năng với git switch -c
Chạy `git switch -c feature-faq` để tạo nhánh `feature-faq` từ vị trí hiện tại rồi chuyển sang nhánh đó. Commit sau sẽ được ghi trên nhánh mới.

## Chuyển sang nhánh đã tồn tại với git switch
Chạy `git switch main` để chuyển sang nhánh `main` đã có ở máy. Git sẽ chặn việc chuyển nếu thao tác sắp ghi đè thay đổi cục bộ chưa được lưu.

## Tạm cất thay đổi đang làm dở với git stash
Dùng `git stash push` để cất tạm các thay đổi trong tệp Git đang theo dõi. Thêm `-u` nếu muốn cất cả tệp chưa được theo dõi. Dùng `git stash pop` để áp dụng lại thay đổi đã cất gần nhất.

## Bỏ tệp khỏi staging nhưng giữ nội dung đã sửa với git restore --staged
Chạy `git restore --staged README.md` để bỏ thay đổi của tệp khỏi vùng chuẩn bị và giữ nội dung đã sửa trong thư mục làm việc. Kiểm tra lại bằng `git status` trước khi commit.

## Bỏ qua tệp chưa được theo dõi bằng .gitignore
Thêm mẫu tương ứng vào `.gitignore`, ví dụ `.env` để bỏ qua tệp cấu hình đó. Quy tắc này chỉ áp dụng cho tệp Git chưa theo dõi. Tệp đã được theo dõi vẫn xuất hiện khi thay đổi.

## Xem tên và địa chỉ máy chủ từ xa với git remote -v
Chạy `git remote -v` để xem tên và địa chỉ dùng để tải về và đẩy lên. `origin` thường là tên Git đặt cho kho nguồn khi clone.

## Tải cập nhật từ máy chủ mà chưa nhập vào nhánh với git fetch
Chạy `git fetch origin` để tải commit mới và cập nhật các nhánh theo dõi từ xa như `origin/main`. Nhánh đang làm việc giữ nguyên, nên bạn có thể xem lịch sử tải về trước khi tích hợp.

## Lấy cập nhật rồi tích hợp ngay vào nhánh với git pull
`git pull` tải thay đổi từ kho từ xa rồi tích hợp vào nhánh hiện tại. Có thể dùng `git pull --ff-only` để lệnh dừng nếu lịch sử đã rẽ nhánh và cần một cách tích hợp khác.

## Đẩy nhánh lên máy chủ lần đầu với git push -u
Dùng `git push -u origin feature-faq` để đẩy nhánh `feature-faq` và thiết lập nhánh theo dõi. Những lần sau, khi đang ở nhánh đó, thường có thể chạy `git push`.

## Xử lý xung đột khi hợp nhất nhánh với git merge
Sau khi `git merge` báo xung đột, chạy `git status` để tìm tệp cần xử lý. Mở tệp, chọn nội dung cần giữ và bỏ dấu xung đột, rồi chạy `git add` cho tệp đã sửa và `git merge --continue`.
