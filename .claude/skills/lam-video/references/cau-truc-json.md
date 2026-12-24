# Cấu trúc kịch bản JSON

## Toàn video

| Trường | Ý nghĩa |
|---|---|
| `ten` | Tên tệp xuất ra, không dấu |
| `khung` | `doc` 1080×1920 (mặc định), `feed` 1080×1350, `ngang` 1920×1080 |
| `phu_de` | `true` để in `loi` lên hình |
| `giong` | Một tệp giọng đọc cho cả video. Khi đó đặt `giay` từng cảnh cho khớp. Dùng cách này hoặc `giong` từng cảnh, không dùng cả hai |
| `nhac` | Tệp nhạc nền, tự lặp và nhỏ dần ở cuối |
| `muc_nhac` | Âm lượng nhạc. Mặc định 0.15 khi có giọng, 0.8 khi không |
| `canh` | Danh sách cảnh |

Đường dẫn tính từ thư mục chứa JSON, sau đó từ gốc repo (`img/sp5.jpg`).

## Cảnh hình ảnh hoặc clip

| Trường | Ý nghĩa |
|---|---|
| `hinh` hoặc `video` | Tệp nguồn, chọn đúng một |
| `giay` | Độ dài. Bỏ trống thì tính theo tệp `giong`, rồi theo độ dài `loi`, ít nhất 3 giây |
| `nho`, `chu`, `phu` | Dòng nhỏ màu vàng, tiêu đề, dòng bổ sung. `*...*` tô vàng |
| `loi` | Lời đọc và phụ đề. Viết số bằng chữ số (52, 6,5) để phụ đề dễ đọc |
| `giong` | Tệp giọng đọc của riêng cảnh này |
| `nhan` | Nhãn góc trái. Ảnh có chú thích trên website thì tự điền; `""` để bỏ (mặt bằng, chân dung) |
| `bo_cuc` | `tran` phủ kín khung; `khung` ảnh ở trên, chữ dưới nền đen; `vua` thấy trọn ảnh, dùng cho mặt bằng. Mặc định tự chọn. Ở khung ngang, dùng `tran` hoặc `vua` |
| `chuyen_dong` | `vao`, `ra`, `trai`, `phai`. Mặc định tự xen kẽ |
| `tam` | Điểm cần giữ trong khung, `[ngang, dọc]` từ 0 đến 1. Mặc định `[0.5, 0.5]` |
| `tu` | Clip: bắt đầu từ giây thứ mấy |
| `giu_tieng` | Clip: `true` để giữ tiếng gốc |

## Cảnh kết

`{"ket": true}` hiện logo, tên, câu slogan, số Zalo và website. Đổi được bằng `chu`, `phu`, `lien_he`. `loi` của cảnh kết chỉ vào tệp `.srt`, không in lên hình.

## Tệp xuất ra

Nằm cạnh JSON, tên `<ten>-<khung>`: `.mp4`, `-bia.jpg` (ảnh bìa), `.srt` (khi có `loi`), `-xem-truoc.jpg`.

Khung `doc` chừa sẵn mép trên, mép dưới và bên phải cho nút của TikTok và Reels.
