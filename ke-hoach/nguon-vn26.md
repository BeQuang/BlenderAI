# Địa danh trong kho Việt Nam 26

Đối chiếu ngày 27/12/2026. Các mẫu dựng theo phong cách game, phục vụ lắp cảnh độc lập. Không dùng ảnh trên mạng làm chất liệu. Tham khảo ảnh và thông tin công khai để chọn đường nét và đặc điểm nhận diện. Chưa có đủ bộ ảnh trực diện, mặt bên, mặt bằng đo đạc hoặc ngày chụp cho từng điểm. Kích thước bên dưới là mốc dùng để dựng. Các tỷ lệ khác, địa hình, cây, chi tiết và màu sắc đều ước lượng. Mô hình núi, thác, hồ và chợ nổi chỉ mô tả một phần cảnh quan.

| Mẫu | Tư liệu và góc tham khảo | Chi tiết dựng |
|---|---|---|
| Cầu Thê Húc | [Thời Đại](https://thoidai.com.vn/cau-the-huc-bieu-tuong-net-dep-van-hoa-cua-nguoi-ha-thanh-va-bi-mat-it-nguoi-biet-den-79462.html), mặt bên | Cầu cong đỏ, 15 nhịp và 32 chân |
| Khuê Văn Các | [Traveloka](https://www.traveloka.com/vi-vn/explore/destination/van-mieu-quoc-tu-giam-ha-noi-acc/158898), mặt ngoài | Bốn trụ, mái hai lớp, cửa tròn có tia. Dùng chữ Việt thay hoành phi |
| Chùa Một Cột | [VietAir](https://vietair.com.vn/du-lich-trong-nuoc/chua-mot-cot.html), phía thang | Gian 3 × 3 m, đỡ bằng trụ giữa, thang 13 bậc |
| Cột cờ Lũng Cú | [Tiếp thị và Gia đình](https://tiepthigiadinh.vn/cot-co-lung-cu-diem-den-du-lich-ha-giang-hap-dan-d7778.html), toàn tháp | Khối tháp đa giác, đài ngắm cảnh, cờ 6 × 9 m |
| Núi Thiên Ấn | [Phật giáo Việt Nam](https://phatgiao.org.vn/ngoi-chua-300-nam-tuoi-noi-tieng-vung-dat-quang-ngai-d40192.html), khu chùa | Cổng ba lối và mái chùa trên đỉnh. Độ nổi 106 m là lựa chọn dựng |
| Cầu Trà Khúc 1 | [Kho dữ liệu Văn hóa số](https://cdt.gov.vn/data/cau-tra-khuc-1), mô tả | Phiên bản cầu cũ 643 m chia 20 nhịp. Không dùng phương án cầu mới |
| Gành Yến | [Người Lao Động](https://nld.com.vn/thoi-su/ngam-tuyet-tac-san-ho-cuc-dep-o-ganh-yen-quang-ngai-20200611114211952.htm), bờ biển | Thềm đá, rạn san hô khi triều xuống |
| Cầu Rồng | [Tourwow](https://tourwow.com/blog/dragon-bridge-danang-vietnam), toàn cầu | Dài 666 m, thân rồng uốn bằng ống, đầu và đuôi giản lược |
| Thác Dray Nur | [Cục Du lịch Quốc gia Việt Nam](https://vietnamtourism.vn/en/index.php/tourism/items/3042), nhìn từ hạ lưu | Dải thác khoảng 250 m, cao gần 30 m, chia dòng bằng khối đá |
| Hồ T’Nưng | [Pu Luong Excursions](https://puluongexcursions.com/dia-diem-du-lich-gia-lai/), trên cao | Đoạn đường rợp thông đến chòi bên hồ. Vành nước tượng trưng |
| Nhà thờ gỗ Kon Tum | [Nhà thờ Công giáo Việt Nam](https://nhathoconggiaovietnam.com/nha-tho/nha-tho-go-chinh-toa-kon-tum), mặt tiền | Vòm, tháp chuông, hệ cột và giằng gỗ |
| Chợ nổi Cái Răng | [VOV2](https://vov2.vov.vn/cho-noi-cai-rang-can-tho-net-van-hoa-miet-vuon-song-nuoc-22694.vov), cảnh sông | Nhóm năm ghe có cây bẹo, trái cây và khoang lái |
| Mũi Cà Mau | [Xã Đất Mũi](https://datmui.camau.gov.vn/thong-tin-du-lich/cac-diem-tham-quan-trong-khu-du-lich-mui-ca-mau-126857), mặt bên | Tiểu cảnh biểu tượng con tàu, tọa độ trên buồm |
| Núi Bà Đen | [Tuổi Trẻ](https://tuoitre.vn/tam-dung-leo-nui-da-ngoai-nui-ba-den-tu-ngay-1-10-vi-thoi-tiet-xau-nhieu-nguy-co-lo-dat-da-lan-20250930122957446.htm), nhìn xa | Đỉnh núi đơn, khối tượng tượng trưng, tuyến cáp ước lệ |

## Mẫu cũ nâng cấp

[heritage.py](../script-blender/vn26/heritage.py) đọc cặp GLB gần và xa trong kho gốc. Giữ gốc tọa độ cũ, kể cả móng dưới nền và phần chìm dưới mặt nước. Trường `mau_goc` trong Blender trỏ đến GLB đầu vào. Mỗi mẫu là một biến thể trang trí để dùng trong game, chưa đối chiếu các chi tiết mới này với hiện trạng ngoài đời.

- Tháp Rùa, Hòn Trống Mái, cổng Tò Vò thêm đường bờ, đá hoặc thực vật.
- Nhà thờ đá Sa Pa thêm trụ chống, đèn và sân. Ngọ Môn có lối dẫn và lan can. Chùa Thiên Mụ thêm tường rào và tay vịn. Chùa Cầu có đèn và gờ vòm đá. Mỹ Sơn có tường gạch đổ.
- Nhà rông và nhà dài thêm lan can đan chéo. Bảo tàng cà phê Buôn Ma Thuột có hiên lối vào.
- Chợ Bến Thành thêm cọc và xích. Bưu điện Trung tâm Sài Gòn thêm hòm thư. Bến Ninh Kiều thêm ghế và bồn cây.

Các mẫu không gắn thương hiệu thương mại. Trước khi phát hành, cần đối chiếu lại biểu tượng và tác phẩm trang trí với tư liệu có quyền sử dụng.

