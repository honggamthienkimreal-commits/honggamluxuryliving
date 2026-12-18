# Hồng Gấm Luxury Living

Website: https://honggamluxuryliving.vn — căn hộ nghỉ dưỡng cao cấp tại Đà Nẵng.

*Chọn chuẩn không gian sống, tận hưởng giá trị xứng tầm.*

## Cấu trúc trang

| Menu | Trang |
|---|---|
| Bất động sản (theo chủ đầu tư → dự án) | `bat-dong-san.html`, `du-an-*.html`, `bang-hang.html` |
| BĐS nghỉ dưỡng | `bds-nghi-duong.html` |
| BĐS cho thuê | `bds-cho-thue.html` |
| Tư vấn đầu tư | `tu-van-dau-tu.html` |
| Tin tức / Điểm tin | `tin-tuc.html`, `tin-*.html` |
| Liên hệ | `lien-he.html`, `gioi-thieu.html` |

## Sửa nội dung

- Menu, chân trang, thông tin dự án, bài viết: sửa `tools/dung_web.py` rồi chạy `python3 tools/dung_web.py` (dựng lại toàn bộ trang).
- Giao diện chung: `site.css`. Chức năng chung (menu điện thoại, form, chat, xem ảnh): `site.js`.
- Song ngữ Việt / Anh: `i18n.js` + `i18n-trang.js` (sinh tự động).
- Bảng hàng: `python3 -I tools/cap_nhat_bang_hang.py` cập nhật `bang-hang.js` từ hệ thống link Drive.

## Logo

- `logo-mark.svg` – biểu tượng (khung tròn, chữ lồng HG, đường sóng biển)
- `logo-hong-gam-luxury-living.png` – logo vuông 1024 px cho ảnh đại diện Fanpage, TikTok, Zalo
- `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png` – biểu tượng trên tab trình duyệt và màn hình điện thoại
