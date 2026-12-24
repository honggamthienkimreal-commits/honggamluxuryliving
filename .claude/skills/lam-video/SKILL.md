---
name: lam-video
description: Làm video ngắn cho Hồng Gấm Luxury Living, từ ý tưởng, kịch bản, lời đọc, phụ đề tới tệp MP4 hoàn chỉnh kèm ảnh bìa và bài đăng. Dùng khi người dùng muốn làm hoặc sửa video, clip, reels, TikTok, Shorts, story, video giới thiệu dự án hay căn hộ, ghép ảnh thành video, chèn chữ, phụ đề, logo, giọng đọc hoặc nhạc vào clip tự quay, hay chỉ cần kịch bản và lời thoại để quay, kể cả khi họ không nhắc tên skill.
---

# Làm video Hồng Gấm Luxury Living

Kết quả là video đăng được ngay: đúng số liệu, đúng nhận diện (nền đen, chữ kem, nhấn vàng), có tên và số liên hệ của Gấm. Người dùng là chuyên viên bất động sản, không phải người dựng phim: hãy tự quyết phần kỹ thuật và chỉ hỏi điều họ mới biết. Xưng hô theo cách họ xưng.

## Quy trình

1. **Chốt đề bài.** Cần biết: dự án hoặc chủ đề, và người xem nên làm gì sau khi xem. Thiếu dự án thì hỏi. Những thứ khác tự chọn rồi nói lại: khung `doc` 9:16, 20–35 giây, có phụ đề, cảnh kết mời nhắn Zalo.
2. **Lấy số liệu và ảnh** từ `du-an-*.html`, `tin-*.html`, `bang-hang.js` trong repo. Mở ảnh ra xem trước khi chọn, vì tên tệp không nói lên nội dung.
3. **Viết kịch bản.** Đọc `references/viet-kich-ban.md` (công thức, giọng văn, điều cần tránh). Chỉ xin kịch bản để tự quay thì dừng ở đây và trả bảng cảnh quay.
4. **Viết JSON** vào `video-xuat/<ten>/kich-ban.json`. Các trường ở `references/cau-truc-json.md`, mẫu ở `assets/kich-ban-mau.json`. Thư mục này nằm trong `.gitignore` vì website chạy từ chính repo; đừng commit video.
5. **Xem trước rồi mới dựng:**
   ```bash
   python3 .claude/skills/lam-video/scripts/dung_video.py video-xuat/<ten>/kich-ban.json --xem-truoc
   ```
   Mở ảnh xem trước và soát: chữ có đè vật quan trọng không, hình có cắt mất chủ thể không (chỉnh `tam`), nhãn ảnh đúng chưa. Xử lý mọi dòng CẢNH BÁO.
6. **Dựng:** chạy lại lệnh trên, bỏ `--xem-truoc`. Mất khoảng một phút cho video 30 giây. Trích vài khung hình từ MP4 để kiểm tra lần cuối, nhất là khi có clip quay.
7. **Giao:** gửi MP4 và ảnh bìa bằng công cụ gửi tệp nếu có, kèm bài đăng trong tin nhắn. Nói rõ video đã có tiếng hay chưa và nguồn của các con số đã dùng.

Sửa video thì sửa đúng cảnh trong JSON rồi dựng lại. Cần thêm khung khác thì chạy với `--khung feed` (4:5, Facebook) hoặc `--khung ngang` (16:9, YouTube) và xem trước lại, vì bố cục thay đổi.

## Đúng sự thật

Khách đặt cọc tiền tỷ dựa trên những gì họ xem, nên một con số sai gây hại hơn một video kém đẹp.

- Con số nào không có trên website hoặc do người dùng đưa thì không dùng. Không tự đoán giá, chiết khấu, ngày bàn giao, số căn còn lại.
- Giá và chính sách đổi thường xuyên: nếu đưa vào, ghi ngày áp dụng trên hình và nhờ người dùng xác nhận trước khi dựng. Mặc định là mời nhắn Gấm để nhận giá.
- Giữ nhãn "Phối cảnh" trên ảnh phối cảnh. Script tự gắn theo chú thích trên website; ảnh chưa rõ thì hỏi, không ghi "Ảnh thực tế" khi chưa chắc.
- Không dùng ảnh, clip, nhạc của người khác khi chưa rõ quyền sử dụng.

## Tiếng

Script không tự tạo giọng đọc hay nhạc. Thứ tự nên dùng:

1. Gấm tự thu giọng bằng điện thoại, mỗi cảnh một tệp, vì giọng thật tạo tin cậy tốt nhất. Đưa lời đọc đánh số theo cảnh; nhận tệp rồi khai báo `giong` ở từng cảnh, độ dài cảnh tự khớp.
2. Dựng video không tiếng, rồi thêm nhạc hoặc giọng đọc có sẵn trong TikTok, Facebook hay CapCut khi đăng. Tài khoản doanh nghiệp chỉ nên dùng thư viện nhạc thương mại của nền tảng.
3. Tệp nhạc người dùng có quyền sử dụng: khai báo `nhac`.

## Khi thiếu công cụ

Cần `ffmpeg`, `ffprobe` và Pillow (`pip install pillow`). Font đã kèm trong `assets/fonts` nên không phải cài.
