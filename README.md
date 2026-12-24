# BlenderAI: xem mô hình Blender trên trình duyệt

## Xem mô hình

Mở `mo-trang-xem.bat`. Trình duyệt tự mở `http://localhost:5180`. Cần có Node.js, không phải cài gói nào khác.
Trang chỉ chạy trên máy này, người khác không truy cập được.

## Gắn nút xuất vào Blender (làm một lần)

1. Blender: **Edit > Preferences > Add-ons**.
2. Bấm mũi tên góc trên bên phải, chọn **Install from Disk**.
3. Chọn `script-blender/xuat_sang_trang_xem.py`, rồi đánh dấu bật add-on nếu nó chưa bật.
4. Trong khung 3D nhấn **N**, mở thẻ **BlenderAI**.

Từ đó, mỗi lần nhấn **Ctrl+S** hoặc bấm **Xuất sang trang xem** là trang web tự đổi theo, giữ nguyên góc nhìn và động tác.

## Dựng mô hình bằng script

Mở `chay-script.bat` để dựng lại nghê con, hoặc kéo một script khác thả vào file đó. Không cần mở Blender.
Đổi màu trong bảng `MAU` ở đầu `script-blender/tao_nghe_con.py` rồi chạy lại là ra màu mới.
Muốn dựng dân làng quê (3 người, 4 con vật) thì kéo `script-blender/tao_dan_lang_que.py` thả vào `chay-script.bat`. Bảng màu từng nhân vật cũng nằm ở đầu file đó.
**Chú ý:** script ghi đè file cùng tên trong `file-blender/` và `mo-hinh/`. Nếu bạn đã sửa tay trong Blender, hãy lưu bằng tên khác trước.

## Các nhân vật có sẵn

| File | Nhân vật | Động tác |
|---|---|---|
| `nghe-con` | Nghê con | Đứng thở, chạy, ăn mừng |
| `bac-nong-dan` | Bác nông dân vác cuốc, quấn khăn rằn | Đứng thở, đi bộ, cuốc đất |
| `co-gai-ganh-hang` | Cô gái áo bà ba, quang gánh | Đứng thở, gánh hàng, vẫy tay |
| `cau-be-chan-trau` | Cậu bé tóc trái đào, sáo trúc | Đứng thở, đi bộ, thổi sáo, cưỡi trâu thổi sáo |
| `trau` | Con trâu | Đứng thở, đi, gặm cỏ |
| `ga-trong` | Gà trống | Đứng thở, đi, gáy |
| `vit` | Con vịt | Đứng thở, đi lạch bạch, vẫy cánh |
| `cho-co` | Chó cỏ | Đứng thở, chạy, sủa mừng |

## Các folder

| Folder | Nội dung |
|---|---|
| `mo-hinh/` | File `.glb` mà trang web hiển thị |
| `file-blender/` | File gốc `.blend` để sửa |
| `script-blender/` | Script dựng mô hình và add-on xuất |
| `anh-chup/` | Ảnh chụp từ nút "Chụp ảnh" |
| `trang-xem/` | Mã của trang web; `thu-vien/` là Three.js 0.188.0 (giấy phép MIT) |
