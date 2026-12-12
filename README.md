# Phản xạ nói tiếng Anh công sở

Ứng dụng web cá nhân luyện **phản xạ nói** tiếng Anh cho kỹ sư cơ khí thiết kế sản phẩm viễn thông (Mesh Wi-Fi, ONT, smart home).

## Cách học
- **Luyện nói (ôn tập ngắt quãng):** nhìn câu tiếng Việt, nói to câu tiếng Anh, máy chấm từng từ, rồi nghe câu mẫu. Tự chấm Quên / Khó / Được / Dễ để hẹn ngày ôn lại.
- **Hội thoại:** 14 tình huống (review vỏ RF, khuôn T1, drop test DVT, chứng nhận, ECN...). Nghe cả bài hoặc đóng vai kỹ sư.
- **Nói với AI:** AI đóng vai đồng nghiệp, nhà cung cấp, khách hàng; sửa câu sau mỗi lượt và nhận xét cuối buổi.
- **Mẫu câu:** 20 khung câu thông dụng, mỗi khung 4–5 câu.
- **Nghe & nhại:** shadowing theo chủ đề.

## Cấu trúc
- `data/sentences.txt`: `@mã|Tên chủ đề`, sau đó mỗi dòng `câu tiếng Anh|nghĩa tiếng Việt|cụm cần nhớ`.
- `data/patterns.txt`: `#khung|nghĩa|ghi chú`, sau đó `câu|nghĩa`.
- `data/dialogues.json`: hội thoại tình huống.
- `template.html`: giao diện và logic.
- `build.py`: ghép dữ liệu vào `template.html` thành `index.html`.

Thêm câu: sửa file trong `data/`, chạy `python3 build.py`, mở `index.html`.

Micro (nhận giọng nói) và AI chạy khi mở trang trên claude.ai. Mở `index.html` trực tiếp vẫn luyện được bằng cách gõ hoặc tự chấm.
