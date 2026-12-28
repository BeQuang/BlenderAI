# Kế hoạch kho mô hình Việt Nam

**27/12/2026 · Ưu tiên đồng bộ mô hình.** Tạm dừng vẽ map, đặt công trình và cập nhật cảnh Cù Lao. Giữ [Bình Sơn 2D](<../hinh-2d/khu vực map Bình Sơn Quảng Ngãi/Binh-Son-2D-02/index.html>) làm mốc. Chỉ tiếp tục bản đồ khi có yêu cầu mới.

[Kiểm kê 1.295 tệp GLB](kiem-ke-glb.csv) · [Tra cứu 560 thương hiệu](../thuong-hieu/du-tru/index.html) · [Đối chiếu mẫu gần, xa và Cù Lao](../thuong-hieu/du-tru/kiem-tra-mau.csv)

Kho hiện có 28 nhóm, mỗi nhóm 20 tên riêng. Trước khi dựng mẫu mới, lọc ngành và chọn “Đã có mẫu 3D” để xem mẫu có thể dùng lại. Kiểm tra tỷ lệ biển và vật liệu trên mẫu gốc trước khi thay nhãn. Khi mở thêm một ngành thương mại, kiểm tra tên trùng và chuẩn bị ít nhất 20 thương hiệu cho ngành đó. Không áp dụng cho địa danh.

Kiểm kê gốc dựa trên tệp trong mo-hinh, gồm cả bộ phận rời, biến thể và bản nhìn xa. Cột Blender trống nghĩa là chưa tìm thấy tệp trùng đường dẫn.

**Đã xuất bộ Việt Nam 26** gồm 235 mẫu ở 24 nhóm, có nguồn Blender, GLB gần và xa cùng ảnh kiểm tra. [Xem 3D](../trang-xem/viet-nam-26/index.html) · [Báo cáo và giới hạn](VIET-NAM-26.md) · [Thông số từng mẫu](viet-nam-26.csv). Còn kiểm thử trong game khi tiếp tục dựng bản đồ.

## Đợt 0 · Chốt tỷ lệ và phong cách trước khi dựng hàng loạt

1. Mở riêng [nhà cấp bốn](../mo-hinh/nha-cua/nha-o/nha-cap-bon-ngoi-that.glb), [nhà ống](../mo-hinh/nha-cua/nha-o/nha-ong-que-that.glb), [tạp hóa](../mo-hinh/nha-cua/cua-hang/pho-que-tap-hoa-that.glb) và [xe số](../mo-hinh/xe-co/xe-may-xe-dap/xe-so-que.glb) cạnh một nhân vật hiện có. Dùng sàn đo ô 1 m trong cảnh thử riêng.
2. Đo chiều cao nhân vật, cửa, yên xe, mặt quầy và bậc thềm. Đề xuất 1 đơn vị Blender bằng 1 m. Thử cửa 0,9 × 2,1 m và quầy cao 0,9 m. Ghi sai lệch trước khi chỉnh bản sao.
3. So sánh cùng góc máy ngang mắt và góc 45°, dưới cùng ánh sáng. Chọn độ chi tiết mái, độ dày khung cửa, màu tường, độ bóng tôn và mức cũ theo mẫu được duyệt. Chụp cả bản gần và xa.
4. Thử thay bảng hiệu, mở cửa, đi qua cửa, đứng sau quầy và ngồi lên xe. Chốt một bộ ảnh chuẩn và bảng kích thước trước khi nhân biến thể. Không ghi đè mẫu đã chỉnh tay.

## Thứ tự sản xuất đề xuất

Mỗi hàng là một lô. Tìm theo đường dẫn trong kiểm kê trước khi tạo tệp mới. Các tên ở cột cuối là gợi ý cho biển hoặc bao bì rời.

| Đợt và nhóm | Mẫu hoặc bộ phận tận dụng | Phần cần dựng hoặc hoàn thiện | Nhận diện |
|---|---|---|---|
| 1 · Nhà ở | Nhà cấp bốn, ba gian, nhà ống, biệt thự | Nhà mái tôn có hiên, nhà ống 2–4 tầng, nhà góc hai mặt tiền, dãy trọ, chung cư có ban công phơi đồ | Số nhà rời |
| 1 · Nhà vùng miền | Nhà sàn, nhà dài, nhà trình tường | Nhà rường, nhà vườn Nam Bộ, nhà ven biển có sân phơi, nhà nổi | Giữ đặc trưng địa phương |
| 1 · Bộ lắp nhà | nha-cua/lap-ghep | Nhịp tường, cửa xếp, cửa cuốn, mái ngói, mái tôn, ô thoáng, cổng sắt, hàng rào, bồn nước, máy lạnh, đồng hồ điện | Biển trống 4:1 và 1:1 |
| 1 · Nội thất | do-vat/noi-that | Bàn ghế nhựa, phản gỗ, võng, quạt, nồi cơm, bếp, tủ lạnh, kệ tivi, chậu rửa, giàn phơi | Nếp Gỗ trên nhãn hàng |
| 2 · Bán lẻ | Tạp hóa, tiệm vải, nhà thuốc, siêu thị | Quầy tính tiền, kệ hàng, cân, tủ mát, tiệm điện thoại, điện máy, sách, hoa, vật liệu xây dựng, thú cưng | Giỏ Cói, Lá Hiền |
| 2 · Dịch vụ | Gara, cây xăng, tiệm sửa xe | Tiệm tóc, giặt sấy, in ấn, sửa điện thoại, điểm giao nhận, trụ sạc, máy bơm lốp | Mái Ngói, Vân Lốp, Cánh Kiện |
| 2 · Ăn uống | Khuôn quán phở, trà sữa, cà phê, xe đẩy | Lò bánh, quán cơm, quán hải sản, tủ bánh mì, bếp than, bàn inox, sọt rau | Lò Nắng, Vị Bãi, Sân Gạch, Sương Sớm |
| 2 · Thực phẩm | Món Tết và khuôn do-* | Mì Quảng, don, ram bắp, cơm tấm, bún bò, bánh xèo, cá nướng, trái cây, bánh ít, kẹo gương | Chỉ gắn nhãn hộp hoặc túi |
| 2 · Nước uống | Ly cà phê và xe đá bào | Phin, trà đá, nước mía, nước dừa, sữa hộp, chai nước, lon, lốc, két. Tách nắp, ống hút và phần nước | Giọt Đèo, Sương Sớm |
| 2 · Vật phẩm | Đồ đeo và nông cụ | Nón lá, mũ bảo hiểm, dép, áo mưa, cặp, chìa khóa, điện thoại, ví, vé, giỏ đi chợ, túi giấy, kiện hàng | Cánh Kiện trên kiện |
| 3 · Trung tâm thương mại | Khuôn nhà lớn, gian siêu thị và thời trang | Sảnh thông tầng, gian ghép, thang cuốn, thang máy, rạp phim, khu ăn uống, bãi xe, lối nhập hàng, biển tầng | Sân Mây, Đèn Bắp |
| 3 · Giáo dục | Trường làng | Mầm non, tiểu học, THCS, THPT, đại học, thư viện, phòng học, bàn ghế, trống, cột cờ, sân thể thao, nhà xe | Mầm Khơi chỉ dành cho trường tư hư cấu |
| 3 · Y tế | Trạm xá, bệnh viện, xe cứu thương | Phòng khám, khoa cấp cứu, sảnh chờ, giường, xe lăn, cáng, quầy thuốc, bàn khám, bảng hướng dẫn | Nhịp Vườn cho phòng khám tư, Lá Hiền cho nhà thuốc |
| 3 · Công cộng | Chợ, bưu điện, ủy ban, nhà ga | Nhà văn hóa, bến xe, nhà vệ sinh, sân chơi, trạm cứu hỏa, nhà chờ, ghế đá | Biển chức năng |
| 4 · Xe cá nhân | Xe đạp, xe số, tay ga, ô tô khuôn | Xe đạp điện, xe máy điện, xe gia đình 7 chỗ, xe bán tải, xe ba gác. Tách bánh, tay lái, chân chống và yên | Chọn từ kho xe hiện có |
| 4 · Vận tải | Xe tải, buýt, đầu tàu, toa | Taxi, xe khách giường nằm, xe lạnh, xe rác, xe bồn, xe ben, xe nâng, máy xúc, máy kéo, máy gặt, tàu khách | Cánh Kiện cho giao nhận |
| 4 · Tàu thuyền | Ghe ba lá, ca nô, thúng Lý Sơn, tàu cá | Tàu câu mực, tàu lưới vây, ghe máy, phà, sà lan, tàu cao tốc. Tách chân vịt, lái, neo và giàn đèn | Neo Cát trên tem xưởng |
| 4 · Bến và sản xuất | Cầu tàu, kho thóc | Phao, dây neo, lưới, bẫy cua, đá cây, thùng xốp, bè nuôi, ụ sửa tàu, kho lạnh, xưởng cơ khí | Vị Bãi, Neo Cát |
| 5 · Vật nuôi | Chó, mèo, trâu, gà, vịt | Bò, bê, heo, dê, ngan, gà con. Thử đứng, đi, ăn, nằm và chuyển động theo đàn | Không gắn |
| 5 · Động vật tự nhiên | Cò, cá, tôm, mực | Chim sẻ, én, bồ câu, chuồn chuồn, bướm, ếch, thằn lằn, cá bống, cá cơm. Thử bay hoặc bơi | Không gắn |
| 5 · Cây và nông nghiệp | Tre, dừa, chuối, nông cụ | Cau, bàng, phượng, hoa giấy, bụi dâm bụt, lúa non và chín, luống tỏi, rơm, giếng, chuồng, máng ăn | Không gắn |
| 5 · Hạ tầng và sinh hoạt | Đèn và đồ vật đường phố | Cột điện, bó dây, nắp cống, trụ nước, biển đường, ghế chờ, xe rác đẩy tay, loa, bạt chợ, đèn lồng, rạp cưới | Biển chỉ dẫn riêng |
| 5 · Nhân vật phụ | Nhân vật làng quê | Người bán hàng, ngư dân, học sinh, điều dưỡng, tài xế. Tách trang phục và điểm cầm đạo cụ | Chỉ đồng phục tư nhân |

## Đợt 6 · Địa danh độc lập

| Vùng | Kiểm tra và nâng cấp mẫu sẵn có | Đề xuất bổ sung sau khi đối chiếu ảnh |
|---|---|---|
| Bắc Bộ | Tháp Rùa, Hòn Trống Mái, nhà thờ đá Sa Pa | Cầu Thê Húc, Khuê Văn Các, chùa Một Cột, cột cờ Lũng Cú |
| Miền Trung | Ngọ Môn, chùa Thiên Mụ, Chùa Cầu, Mỹ Sơn, cổng Tò Vò | Núi Thiên Ấn, cầu Trà Khúc, thắng cảnh Gành Yến, cầu Rồng |
| Tây Nguyên | Nhà rông, nhà dài, cụm Buôn Ma Thuột | Thác Dray Nur, hồ T’Nưng, nhà thờ gỗ Kon Tum |
| Nam Bộ | Chợ Bến Thành, Bưu điện Trung tâm Sài Gòn, bến Ninh Kiều | Chợ nổi Cái Răng, mũi Cà Mau, núi Bà Đen |

Giữ tên địa danh và chi tiết văn hóa đã kiểm chứng. Không gắn nhãn hư cấu lên di tích, công trình công cộng, biểu tượng quốc gia hoặc hiện vật. Lưu nguồn ảnh, thời điểm, góc chính diện, góc bên, mặt bằng và kích thước tham chiếu. Ghi rõ phần ước lượng. Tách quảng cáo, logo tổ chức và tác phẩm trang trí cần kiểm tra quyền sử dụng trước khi phát hành. Chưa xác minh nhãn hiệu của các tên mới.

## Điều kiện hoàn thành từng mẫu

- Lưu nguồn trong file-blender và GLB cùng đường dẫn tương đối trong mo-hinh. Bản xa đặt ở mo-hinh-xa. Lưu ảnh xem trước và mã mẫu gốc nếu là biến thể.
- Gốc ở mặt đất, riêng tàu tại mực nước. Kiểm tra trục quay cửa, bánh, chân vịt, vị trí ngồi và điểm cầm. Dùng hình va chạm đơn giản, để hở lối đi.
- Kiểm tra UV, vật liệu, chữ hai bên xe, màu ban ngày và đêm. Thử tháo logo và thay nhãn cùng tỷ lệ mà không sửa thân mẫu.
- Mở lại GLB trong trình xem hiện có, so với Blender. Ghi số tam giác, vật liệu, bộ nhớ ảnh và tốc độ khi đặt nhiều bản sao. Chọn mức giảm chi tiết theo kết quả đo.
- Theo dõi từng mẫu qua các bước chờ, đối chiếu, dựng, kiểm thử và duyệt. Chỉ đưa mẫu đã duyệt vào kho dùng chung.
