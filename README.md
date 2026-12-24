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
**Chú ý:** script ghi đè `file-blender/nghe-con.blend` và `mo-hinh/nghe-con.glb`. Nếu bạn đã sửa tay trong Blender, hãy lưu bằng tên khác trước.

## Các folder

| Folder | Nội dung |
|---|---|
| `mo-hinh/` | File `.glb` mà trang web hiển thị |
| `file-blender/` | File gốc `.blend` để sửa |
| `script-blender/` | Script dựng mô hình và add-on xuất |
| `anh-chup/` | Ảnh chụp từ nút "Chụp ảnh" |
| `trang-xem/` | Mã của trang web; `thu-vien/` là Three.js 0.188.0 (giấy phép MIT) |
