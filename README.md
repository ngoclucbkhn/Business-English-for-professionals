# Phản xạ nói tiếng Anh công sở (phiên bản 1.0)

Ứng dụng web cá nhân luyện **phản xạ nói** tiếng Anh cho kỹ sư cơ khí thiết kế sản phẩm viễn thông (Mesh Wi-Fi, ONT, smart home).

## Cách học
Mở trang, vào **Luyện nói** và làm hết thẻ của ngày (khoảng 15 đến 20 phút). Thanh trên cùng cho biết còn bao nhiêu thẻ. Các bài ngắn khác nằm trong **Luyện thêm**.

- **Luyện nói (ôn tập ngắt quãng):** câu mới được giới thiệu trước (nghe, nói theo 2 lần), vài thẻ sau mới quay lại để tự nhớ và lặp lại một lần nữa trong buổi. Nhìn câu tiếng Việt, nói to câu tiếng Anh, máy chấm từng từ và đo thời gian bắt đầu nói để gợi ý điểm. Gợi ý theo bậc; đã xem đáp án hoặc gõ thì chỉ chấm được Quên/Khó. Câu mới xen kẽ chủ đề, ưu tiên chủ đề dùng nhiều. Có giới hạn thời gian tùy chọn, làm mờ cue với câu đã quen, biến thể do AI tạo cho câu đã thuộc.
- **Luyện thêm:** gồm Luyện cụm, Mẫu câu và Nghe & nhại.
- **Luyện cụm 3 phút:** nói nhanh các cụm cần nhớ.
- **Hội thoại:** 18 tình huống. Nghe cả bài hoặc đóng vai kỹ sư; lượt nói của bạn cũng được đưa vào ôn tập.
- **Nói với AI:** AI đóng vai đồng nghiệp, nhà cung cấp, khách hàng; sửa câu sau mỗi lượt và nhận xét cuối buổi. **Chuẩn bị họp:** gõ chủ đề, AI soạn 10 câu đưa lên đầu phần Luyện nói.
- **Mẫu câu:** 20 khung câu, mỗi khung 9 câu, có chế độ khó; cũng được đưa vào ôn tập.
- **Nghe & nhại:** shadowing theo chủ đề.

## Cấu trúc
- `data/sentences.txt`: `@mã|Tên chủ đề`, sau đó mỗi dòng `câu tiếng Anh|nghĩa tiếng Việt|cụm cần nhớ|cách nói khác 1;cách nói khác 2|nghĩa của cụm`. Nghĩa tiếng Việt có thể mở đầu bằng `[ngữ cảnh]`.
- `data/patterns.txt`: `#khung|nghĩa|ghi chú`, sau đó `câu|nghĩa|[phần thay vào khung]`.
- `data/dialogues.json`: hội thoại tình huống.
- `data/renames.txt`: `câu cũ|câu mới`. Khi sửa câu tiếng Anh, thêm một dòng ở đây để giữ tiến độ học của câu đó.
- `template.html`: giao diện và logic.
- `build.py`: kiểm tra dữ liệu (báo lỗi kèm số dòng), ghép vào `template.html` thành `index.html`.

Thêm câu: sửa file trong `data/`, chạy `python3 build.py`, mở `index.html`.

Phím tắt trên máy tính: phím cách bật micro, Enter chọn mức điểm gợi ý, 1 đến 4 chọn mức điểm.

Micro trực tiếp của trang chưa chạy trên điện thoại (kể cả Chrome Android); trên máy tính thử bằng Chrome hoặc Edge. Khi không có micro trực tiếp: bấm "Nói qua bàn phím" rồi dùng micro của bàn phím điện thoại (hoặc đọc chính tả của máy tính), app vẫn chấm từng từ; hoặc nói to, bấm "Nói xong, xem đáp án" và tự chấm. AI chạy khi mở trang trên claude.ai. Mở `index.html` trực tiếp vẫn luyện được bằng cách gõ hoặc tự chấm.

## Chạy như trang riêng (để dùng micro trên điện thoại)

Trong khung claude.ai trên điện thoại, trang không nghe giọng nói trực tiếp được.
Thư mục `web/` là cùng ứng dụng đó, chạy như một trang web riêng: dùng nhận giọng nói
của trình duyệt (Chrome Android, Chrome hoặc Edge trên máy tính), giọng đọc của máy và
lưu tiến độ trên trình duyệt. Phần nói với AI chỉ chạy trên claude.ai.

- Tạo lại: `python3 build.py && python3 build_web.py`
- Đưa thư mục `web/` lên bất kỳ trang HTTPS nào (ví dụ GitHub Pages), mở bằng Chrome,
  rồi chọn "Thêm vào màn hình chính".
- Chuyển tiến độ: ở bản claude.ai vào Cài đặt, sao chép bản sao lưu; ở trang riêng dán vào
  ô khôi phục. Hai nơi không tự đồng bộ với nhau.
