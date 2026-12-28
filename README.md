# BlenderAI: xem mô hình Blender trên trình duyệt

[Tra cứu 560 thương hiệu theo 28 ngành](thuong-hieu/du-tru/index.html) · [Hướng dẫn dùng biển hiệu và tem](thuong-hieu/du-tru/README.md)

**27/12/2026 · Tạm dừng dựng map.** [Kế hoạch kho mô hình 3D](ke-hoach/KHO-3D.md) · [Bản lưu Bình Sơn 2D](<hinh-2d/khu vực map Bình Sơn Quảng Ngãi/Binh-Son-2D-02/index.html>) · [12 bộ logo mới](thuong-hieu/bo-sung-01/README.md)

## Xem mô hình

Mở `mo-trang-xem.bat`. Trình duyệt tự mở `http://localhost:5180`. Cần có Node.js, không phải cài gói nào khác.
Trang chỉ chạy trên máy này, người khác không truy cập được.

## Gắn nút xuất vào Blender (làm một lần)

1. Blender: **Edit > Preferences > Add-ons**.
2. Bấm mũi tên góc trên bên phải, chọn **Install from Disk**.
3. Chọn `script-blender/xuat_sang_trang_xem.py`, rồi đánh dấu bật add-on nếu nó chưa bật.
4. Trong khung 3D nhấn **N**, mở thẻ **BlenderAI**.

Nếu đã cài add-on từ trước thì cài lại một lần, vì bản cũ chỉ hiểu một cấp folder.

Từ đó, mỗi lần nhấn **Ctrl+S** hoặc bấm **Xuất sang trang xem** là trang web tự đổi theo, giữ nguyên góc nhìn và động tác.

## Dựng mô hình bằng script

Mở `chay-script.bat` để dựng lại nghê con, hoặc kéo một script khác thả vào file đó. Không cần mở Blender.
Đổi màu trong bảng `MAU` ở đầu `script-blender/tao_nghe_con.py` rồi chạy lại là ra màu mới.
Muốn dựng dân làng quê (3 người, 4 con vật) thì kéo `script-blender/tao_dan_lang_que.py` thả vào `chay-script.bat`. Bảng màu từng nhân vật cũng nằm ở đầu file đó.
Muốn dựng các tướng cờ thì thả `script-blender/tao_tuong_co.py`. Đặt `CO_DE = False` ở đầu file nếu không cần đế lục giác.
**Chú ý:** script ghi đè file cùng tên trong `file-blender/` và `mo-hinh/`. Nếu bạn đã sửa tay trong Blender, hãy lưu bằng tên khác trước.

## Kho mô hình xếp theo loại

Mỗi mô hình là một file riêng, nằm ở `<loại>/<kiểu>/<tên>`. Hai folder `file-blender/` và `mo-hinh/` có cùng cây thư mục: `file-blender/xe-co/xe-dich-vu/xe-cong-an.blend` xuất ra `mo-hinh/xe-co/xe-dich-vu/xe-cong-an.glb`.

| Loại | Tên | Các kiểu |
|---|---|---|
| `xe-co/` | Xe cộ | `o-to`, `xe-may-xe-dap`, `xe-dich-vu`, `xe-ban-hang`, `xe-dac-biet`, `duong-ray`, `phu-tung` |
| `tau-thuyen/` | Tàu thuyền | `ghe-thuyen`, `tau-lon`, `ca-no-cuu-ho` |
| `may-bay/` | Bay lượn | `may-bay`, `luon-va-khi-cau`, `vu-tru` |
| `nhan-vat/` | Nhân vật | `lang-que`, `tuong-co`, `nguoi-ghep`, `nhan-vat-la` |
| `dong-vat/` | Động vật | `lang-que`, `vat-nuoi`, `hoang-da`, `duoi-nuoc`, `khung-long`, `thu-cung`, `linh-vat` |
| `nha-cua/` | Nhà cửa | `nha-o`, `nha-vung-mien`, `cao-oc`, `cua-hang`, `cong-cong`, `dinh-chua`, `cung-dinh`, `nha-may-ben-cang`, `khoa-hoc-vu-tru`, `cong-chao`, `choi-leu`, `lap-ghep` |
| `cay-coi/` | Cây cối | `cay-lon`, `tre-dua-chuoi`, `hoa-canh`, `bui-co`, `nong-san` |
| `thien-nhien/` | Thiên nhiên | `nui-da`, `hang-dong`, `day-bien`, `may`, `go-roi` |
| `do-vat/` | Đồ vật | `noi-that`, `den`, `duong-pho`, `cho-que`, `nong-cu`, `mon-an-tet`, `qua-kho-bau`, `am-nhac-san-khau`, `tuong-trung-bay`, `co`, `phim-truong`, `cong-trinh-do`, `deo-tren-nguoi`, `hieu-ung` |
| `thuong-hieu/` | Xe và cửa hàng đã gắn thương hiệu | `o-to-sang`, `o-to-pho-thong`, `xe-may`, `van-tai`, `ca-phe`, `tra-sua`, `an-nhanh`, `pho-bun`, `thoi-trang`, `sieu-thi` |
| `vui-choi/` | Vui chơi, thể thao | `bong`, `bong-xe`, `truot-van`, `gon-bida-bowling`, `cong-vien`, `te-nuoc`, `nhay-may`, `dan-gian`, `hoi-cho`, `dua-thuyen` |

`danh-muc.json` ghi tên tiếng Việt của loại và kiểu, và mô hình nào do bộ nào dựng.

### Thêm mô hình mới, ví dụ xe bán tải

1. Trong Blender, dựng xe rồi lưu vào đúng kiểu: `file-blender/xe-co/o-to/xe-ban-tai.blend`. Muốn nhanh thì mở một xe có sẵn trong `thuong-hieu/` rồi **Save As**.
2. Nhấn **Ctrl+S**. Add-on tự xuất sang `mo-hinh/xe-co/o-to/`, trang xem hiện ngay trong nhóm **Xe cộ > Ô tô**.

Cần kiểu mới thì tạo thêm folder ở bước 1, rồi thêm tên tiếng Việt vào mục `loai` của `danh-muc.json`.
Mô hình mới dựng bằng script của Làng Mùa Hội sẽ vào `chua-phan-loai/` cho tới khi bạn dời nó.

### Dời mô hình sang kiểu khác

Dùng lệnh này thay vì kéo file bằng tay, để script và game vẫn tìm thấy:

```
python script-blender/kho.py chuyen xe-co/xe-dich-vu/xe-cong-an xe-co/xe-dac-biet
python script-blender/kho.py kiem-tra
```

## Các nhân vật có sẵn

Người ở `nhan-vat/lang-que/`, con vật ở `dong-vat/lang-que/`, nghê con ở `dong-vat/linh-vat/`.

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

## Tướng cờ (trong `nhan-vat/tuong-co/`)

Năm tướng chibi thiết kế gốc. Động tác: Đứng thở, Di chuyển, Đánh thường, Tung chiêu.

| File | Tướng | Vai trò | Chiêu |
|---|---|---|---|
| `dong-co` | Đồng Cổ, lực sĩ khiên trống đồng | Đỡ đòn | Nhảy lên dậm đất, sóng âm lan ra |
| `dang-vy` | Đăng Vy, váy đèn lồng, gậy đèn ông sao | Pháp sư | Bay lên, gọi ngôi sao lớn sau lưng |
| `bong-chanh` | Bồng Chanh, mũ chim bói cá, nỏ lông vũ | Xạ thủ | Nhảy lên bắn ba mũi tên |
| `da-nga` | Dạ Nga, cánh ngài đêm, cặp liềm trăng | Sát thủ | Xoay người chém một vòng |
| `ong-tra` | Ông Trà, cụ rùa mang ấm trà | Hỗ trợ | Rót trà, vòng lá chữa thương |

## Bộ mô hình Làng Mùa Hội

Folder `script-blender/lang-mua-hoi/` dựng các bộ mô hình cho [game Làng Mùa Hội](https://github.com/BeQuang/game-mua-le-hoi). Mỗi script là một bộ, dựng xong thì từng mô hình tự vào đúng loại. Muốn sửa thì kéo script thả vào `chay-script.bat`. Tìm script dựng một mô hình: mở `danh-muc.json`, tìm tên mô hình, xem nó thuộc bộ nào. Bảng dưới là vài script chính.

| Script | Dựng gì |
|---|---|
| `nha_cua.py` | Đình, cổng làng, nhà ba gian, nhà sàn, nhà ống, cửa hàng |
| `cay_coi.py` | Đa, dừa, tre, chuối, đào, mai, sen, lúa, cỏ, núi |
| `do_vat.py` | Đồ ngoài phố, đồ Tết, xe, thuyền, con vật, mây |
| `nhan_vat.py` | Thân người có xương, tóc, mũ nón, áo tứ thân, áo dài, ngũ thân, bà ba |
| `le_hoi.py` | Con lân, cá chép, rồng |
| `thu_vien.py` | Hàm dùng chung: khối, ống, lá, mái ngói, tính bóng khe |
| `chat.py` | Bảng chất liệu: vôi, gạch, ngói, gỗ, tôn, vải, da... và cách ghi file `.glb` |
| `chat_lieu_them.py` | Vẽ các ảnh chất liệu trong `chat-lieu/` |
| `kien_truc.py`, `con_vat.py`, `cay_that.py`, `xe_that.py`, `pho_that.py` | Bộ phận dùng lại: tường, cửa, lan can; thân thú và chim; cây; vỏ xe; biển hiệu |
| `xe_hang.py` | Rút gọn xe thương hiệu thành xe trong game, thay 13 mẫu xe cũ |
| `nhe_hang.py` | Bản nhẹ cho 100 mẫu thương hiệu và bộ Làng mẫu, chạy lại sau `lam-dep/lam.py` hoặc `lang-mau/dung.py`. Đặt biến `CHI="tên"` để chỉ làm vài mẫu |
| `nhe_xuong.py` | Bản nhẹ cho mẫu có xương (dân và thú làng quê, nghê con, tướng cờ), giữ nguyên xương và động tác. Chạy lại sau khi dựng lại các mẫu đó |
| `dong_goi.py` | Gói mọi mô hình của game thành một file: `python script-blender/lang-mua-hoi/dong_goi.py ../game-mua-le-hoi/src/assets/lang-mua-hoi.bin` |

### Chất liệu và bản nhẹ

- Mọi mô hình của bộ này dùng chung các ảnh trong `chat-lieu/`, nên máy chỉ tải mỗi ảnh một lần. Đừng dời riêng file `.glb` ra khỏi kho, vì nó tìm ảnh theo đường dẫn tương đối.
- Vật liệu đặt tên theo kiểu `<ô màu>.<chất liệu>`, ví dụ `tuong.voi`. Phần trước dấu chấm là chỗ game tô màu, phần sau là ảnh vân.
- `mo-hinh-xa/` có bản nhẹ của từng mô hình, cùng cây thư mục, không dùng ảnh. Game dùng bản này cho vật ở xa. Script tự sinh ra nó mỗi lần dựng.
- 13 mẫu xe đời đầu đã được thay bằng xe thương hiệu. Mục `thay_the` trong `danh-muc.json` ghi tên cũ nào ứng với xe nào. Game vẫn gọi tên cũ.
- Mục `khong_goi` trong `danh-muc.json` là các mẫu còn giữ trong kho nhưng game không gọi, `dong_goi.py` bỏ qua để file gói nhẹ hơn. Muốn dùng lại thì xoá tên khỏi mục này rồi đóng gói lại.
- Đặt biến môi trường `CHI="ten-1 ten-2"` trước khi chạy script để chỉ dựng vài mô hình.

Vật liệu tên `goc` giữ nguyên màu; các tên khác (`tuong`, `mai`, `ao`, `quan`, `toc`, `da`...) là chỗ game tự tô màu. Đừng đổi tên mô hình và vật liệu, vì game tìm theo tên.

## Thương hiệu hư cấu

Folder `thuong-hieu/` có 100 hãng tự nghĩ ra, 4 loại xe và 6 loại quán, mỗi loại 10 hãng. Mỗi hãng một folder `<loại>/<mã>/`:

| File | Dùng cho |
|---|---|
| `bien-ngang` | Biển mặt tiền, tỉ lệ 4:1 |
| `bien-vuong` | Biển vẫy, hộp đèn, thùng hàng |
| `huy-hieu` | Huy hiệu tròn trước mũi xe |
| `dan-ngang`, `logo-mau` | Tem nền trong suốt, dán lên xe đã sơn màu hãng |
| `logo-mot-mau` | Logo một màu, làm mặt nạ hoặc dập nổi (chỉ có `.svg`) |

`danh-sach.json` ghi tên, mã màu và mô hình gốc (`mo_hinh_goc`) của từng hãng. Mô hình gốc quyết định hãng đó dùng kiểu xe, kiểu nhà hay kiểu xe đẩy nào.

### Xem cả 100 hãng

Mở `mo-trang-xem.bat` rồi bấm **Bộ sưu tập 100 thương hiệu**. Đổi được góc nhìn, vào bên trong quán, đổi ngày, chiều, tối.

### Mô hình gắn hãng gồm hai phần

- **Khuôn** ở `thuong-hieu/khuon/`: hình khối và ảnh đã nướng, nhiều hãng dùng chung. Ví dụ `nha-ngoi`, `ruot-ca-phe`, `xe-o`, `do-banh-mi`.
- **File của hãng** ở `thuong-hieu/<loại>/<mã>`: chỉ ghi màu, logo và chỗ đặt khuôn, nên rất nhẹ.

**Chú ý:** chép một hãng sang chỗ khác thì phải chép cả folder `khuon/` và folder ảnh `thuong-hieu/`, giữ nguyên cây thư mục.

| Muốn đổi | Làm thế nào |
|---|---|
| Màu, logo của hãng | Sửa `danh-sach.json` hoặc ảnh logo, rồi kéo `script-blender/lam-dep/lam.py` thả vào `chay-script.bat`. Lệnh này ghép lại cả 100 hãng. |
| Hình dáng một khuôn | Sửa script trong bảng dưới, rồi chạy `lam.py` với `-- khuon:nha-ngoi`. Các hãng dùng khuôn đó tự được ghép lại. Thêm `nhanh` trước tên khuôn để dựng bản nháp trong nửa phút. |
| Hãng nào dùng khuôn nào | `script-blender/lam-dep/bo_mau.py` |

| File trong `script-blender/lam-dep/` | Việc |
|---|---|
| `dang_xe.py`, `o_to.py` | 8 dáng ô tô |
| `van_tai.py`, `hai_banh.py` | Xe buýt, xe tải, taxi, xe máy, xe đạp |
| `nha_lau.py`, `nha_pho.py` | 5 kiểu nhà |
| `ruot.py` | Bên trong 6 loại quán |
| `xe_day.py` | 5 kiểu xe đẩy và 14 bộ món bày bán |
| `do_quan.py`, `khoi_mem.py` | Đồ nghề dựng hình dùng chung |
| `nuong.py`, `khuon.py` | Nướng bóng khe, bụi, ánh đèn vào ảnh; ghép hãng từ khuôn |
| `anh.py` | Vẽ bảng thực đơn, nhãn hàng, tranh, biển số |

Script ghi đè file trong `thuong-hieu/` của `file-blender/` và `mo-hinh/`, nên đừng sửa tay các file đó.

Mỗi xe đẩy nặng từ 10.000 tam giác, một nhà hai gian đầy hàng nặng tới 156.000 tam giác, nên các mẫu này hợp đặt gần người chơi. Muốn rải cả phố thì cần thêm bản nhẹ để nhìn từ xa. `dong_goi.py` của game Làng Mùa Hội chưa đọc được các mô hình có ảnh này.

Tên hãng chưa được tra nhãn hiệu chính thức. Hãy tra lại trước khi phát hành game.

## Làng mẫu: nơi câu chuyện bắt đầu

Mở `mo-trang-xem.bat` rồi bấm **Đi dạo trong Làng mẫu** (hoặc vào `http://localhost:5180/lang-mau.html`).
Đi bằng **WASD**, giữ **Shift** để chạy, **Space** để nhảy, kéo chuột để nhìn, lăn chuột để gần hoặc xa. Điện thoại có cần điều khiển trên màn hình.

| Muốn đổi | Sửa ở đâu |
|---|---|
| Vị trí nhà, chợ, cây, đường, người đi lại | `trang-xem/lang-mau/mat-bang.js` (đơn vị mét, lưu rồi tải lại trang) |
| Hình dáng nhà | `script-blender/lang-mau/nha.py` |
| Hình dáng sạp, cây, xe, người làng | `script-blender/lang-mau/do.py` |
| Bề mặt (vôi, ngói, gạch, gỗ…) | `script-blender/lang-mau/chat_lieu.py`, ảnh ra ở `chat-lieu/` |

Dựng lại bằng Python có `bpy`, `numpy` và `pillow`: `python script-blender/lang-mau/dung.py`, thêm tên mô hình để chỉ dựng cái đó. Script ghi đè file cùng tên trong `file-blender/` và `mo-hinh/`.
Mô hình của Làng mẫu dùng chung ảnh trong `chat-lieu/`, nên khi chép file `.glb` đi nơi khác phải chép cả folder đó.

Nhân vật dựng theo người thật chỉ để trên máy, git bỏ qua folder `nhan-vat/nguoi-that/`. File `mo-hinh/nhan-vat/nguoi-that/cho-dung.json` cho biết ai đứng ở chỗ nào:

```json
{ "ten-file-glb": { "ten": "Tên hiện trên đầu", "vai": "nguoi-choi" } }
```

`vai` là `nguoi-choi`, `ban-1`, `ban-2` hoặc `ban-3`. Chỗ nào không có người thì người làng đứng thay.

## Bộ phương tiện Việt Nam

15 mẫu: xe công an, xe cứu thương, xe cứu hoả, xích lô, xe lam, xe lôi, ba gác máy, xe khách giường nằm, xe 16 chỗ, buýt điện, máy bay cánh cao, trực thăng, ghe chợ nổi, thuyền thúng, tàu cá. Mỗi mẫu có bản đủ trong `mo-hinh/`, bản nhẹ khoảng 6.000 tam giác trong `mo-hinh-xa/` và file `.blend`.

Dựng lại bằng Python có `bpy`, `numpy` và `pillow`: `python script-blender/phuong-tien/dung.py xich-lo` (thêm nhiều tên cũng được). Đặt `XEM=thu-muc NHANH=1` ở trước để chỉ kết xuất ảnh nháp, không ghi đè mô hình.

| File trong `script-blender/phuong-tien/` | Việc |
|---|---|
| `nen.py`, `khung_xe.py` | Màu sơn, chữ, bản nhẹ; khung dùng chung cho xe lớn |
| `xe_uu_tien.py`, `xe_ba_banh.py`, `xe_lon.py` | Xe ưu tiên; xích lô và xe ba bánh; xe khách, xe buýt |
| `may_bay_moi.py`, `tau_thuyen.py` | Máy bay, trực thăng; ghe, thúng, tàu cá |
| `xe_tai_nang.py` | Bản nháp xe ben, xe bồn, container, xe rác, xe trộn bê tông; chưa xuất mô hình |

## Các folder

| Folder | Nội dung |
|---|---|
| `mo-hinh/` | File `.glb` mà trang web hiển thị, xếp theo loại |
| `mo-hinh-xa/` | Bản nhẹ của từng mô hình, để game vẽ vật ở xa |
| `chat-lieu/` | Ảnh chất liệu dùng chung |
| `file-blender/` | File gốc `.blend` để sửa, cùng cây thư mục |
| `thuong-hieu/` | Logo, biển hiệu và danh sách 100 thương hiệu hư cấu |
| `script-blender/` | Script dựng mô hình, add-on xuất, `kho.py` quản lý kho |
| `anh-chup/` | Ảnh chụp từ nút "Chụp ảnh" |
| `trang-xem/` | Mã của trang web; `thu-vien/` là Three.js 0.188.0 (giấy phép MIT) |
