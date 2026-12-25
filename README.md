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
Muốn dựng các tướng cờ thì thả `script-blender/tao_tuong_co.py`. Đặt `CO_DE = False` ở đầu file nếu không cần đế lục giác.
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

## Tướng cờ (phần riêng, trong folder con `tuong-co/`)

Năm tướng chibi thiết kế gốc. Trang xem xếp chúng thành nhóm **Tướng cờ**. Động tác: Đứng thở, Di chuyển, Đánh thường, Tung chiêu.

| File | Tướng | Vai trò | Chiêu |
|---|---|---|---|
| `dong-co` | Đồng Cổ, lực sĩ khiên trống đồng | Đỡ đòn | Nhảy lên dậm đất, sóng âm lan ra |
| `dang-vy` | Đăng Vy, váy đèn lồng, gậy đèn ông sao | Pháp sư | Bay lên, gọi ngôi sao lớn sau lưng |
| `bong-chanh` | Bồng Chanh, mũ chim bói cá, nỏ lông vũ | Xạ thủ | Nhảy lên bắn ba mũi tên |
| `da-nga` | Dạ Nga, cánh ngài đêm, cặp liềm trăng | Sát thủ | Xoay người chém một vòng |
| `ong-tra` | Ông Trà, cụ rùa mang ấm trà | Hỗ trợ | Rót trà, vòng lá chữa thương |

## Bộ mô hình Làng Mùa Hội

Folder `script-blender/lang-mua-hoi/` dựng toàn bộ làng và nhân vật cho [game Làng Mùa Hội](https://github.com/BeQuang/game-mua-le-hoi). Muốn sửa thì kéo script thả vào `chay-script.bat`.

| Script | Dựng gì |
|---|---|
| `nha_cua.py` | Đình, cổng làng, nhà ba gian, nhà sàn, nhà ống, cửa hàng |
| `cay_coi.py` | Đa, dừa, tre, chuối, đào, mai, sen, lúa, cỏ, núi |
| `do_vat.py` | Đồ ngoài phố, đồ Tết, xe, thuyền, con vật, mây |
| `nhan_vat.py` | Thân người có xương, tóc, mũ nón, áo tứ thân, áo dài, ngũ thân, bà ba |
| `le_hoi.py` | Con lân, cá chép, rồng |
| `thu_vien.py` | Hàm dùng chung: khối, ống, lá, mái ngói, tính bóng khe |
| `dong_goi.py` | Gói các file `.glb` thành một file cho game: `python script-blender/lang-mua-hoi/dong_goi.py ../game-mua-le-hoi/src/assets/lang-mua-hoi.bin` |

Vật liệu tên `goc` giữ nguyên màu; các tên khác (`tuong`, `mai`, `ao`, `quan`, `toc`, `da`...) là chỗ game tự tô màu. Đừng đổi tên mô hình và vật liệu, vì game tìm theo tên.

## Các folder

| Folder | Nội dung |
|---|---|
| `mo-hinh/` | File `.glb` mà trang web hiển thị |
| `file-blender/` | File gốc `.blend` để sửa |
| `script-blender/` | Script dựng mô hình và add-on xuất |
| `anh-chup/` | Ảnh chụp từ nút "Chụp ảnh" |
| `trang-xem/` | Mã của trang web; `thu-vien/` là Three.js 0.188.0 (giấy phép MIT) |
