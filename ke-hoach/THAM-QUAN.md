# Tham quan nội thất VN26

Mở trang-xem/tham-quan/index.html trong Edge sau khi giải nén. Chọn công trình, giữ W đến gần cửa, nhấn E để mở rồi đi tiếp hoặc bấm Vào nhanh. Dùng WASD, kéo chuột, Shift để đi nhanh, R để về cửa. Chọn tầng và căn trong danh sách. Sơ đồ nhìn từ trên xuống biểu diễn vật cản, mũi tên vàng chỉ hướng nhìn. Mặt sàn ngoài cửa được đơn giản hóa khi đi qua bậc.

38 công trình, 62 tầng, 84 vị trí theo tầng và căn. Nội thất bố trí theo nhóm chức năng. Một số tầng lặp lại, các trường học và khu thương mại dùng mặt bằng mở. 46 bộ cửa chính mở ra ngoài. Đứng cách cửa khoảng 1,5–2 m để thao tác. Vào nhà ống, rẽ trái, đi thẳng lên thang màu cam trên sơ đồ. 13 công trình nhiều tầng có tổng cộng 38 vế thang. Đi dọc hành lang bên cạnh để tới chân thang kế tiếp. Camera di chuyển trên mặt dốc theo bậc thang. Chưa có NPC. Chỉ trình xem đi kèm xử lý tương tác, dữ liệu cửa và thang nằm trong trang-xem/tham-quan/list.js. Khi tích hợp game, dùng vùng thang riêng cùng va chạm tĩnh. Va chạm dùng hình chữ nhật bao đồ vật ở từng tầng, có thể rộng hơn vật thật. Trình xem chỉ nạp một GLB chi tiết tại một thời điểm. Không dùng bản xa cũ cho các mặt bằng đã đổi kích thước.

## Tỷ lệ

Một đơn vị bằng một mét. Nhà ống có bước tầng 3,30 m, sàn dày 0,22 m, khoảng trống khoảng 3,08 m trước khi tính lớp lát. Tham khảo mục 2.2.10 của [QCVN 04:2021/BXD](https://media.angiang.gov.vn/SOXD-PORTAL/VBPQ/2021/QCVN%2004%202021%20BXD.pdf) với mốc phòng ở chung cư 2,60 m. Đây là mô hình game. Các kích thước khác do người dựng chọn. Bàn ăn 0,75 m, mặt ghế khoảng 0,46 m, bếp 0,885 m, giường đôi 1,55 × 2 m. Camera mặc định cao 1,60 m, bán kính di chuyển 0,235 m.

Chiều cao bao lưới ở khung đầu của các tệp -moi.glb trong Blender, gồm tóc và phụ kiện. Nếu muốn đưa về cùng mốc giả định 1,72 m, nhân tỷ lệ đều ba trục tại gốc nhân vật, gồm bộ xương. Quang 2,740 × 0,628. Phú Bảo 2,737 × 0,628. Thanh Lý 2,592 × 0,664. Tấn Phước 2,699 × 0,637. Đây không phải chiều cao ngoài đời. Nếu ứng dụng đã chuẩn hóa chiều cao thì bỏ qua bước này.

## Chỉnh kích thước trong dự án gốc

Sao lưu bản đã chỉnh tay trước khi xuất. Sửa script-blender/vn26/kich-thuoc.json rồi chạy script-blender/vn26/xuat-tham-quan.cmd trong dự án BlenderAI đầy đủ. Lệnh ghi lại toàn bộ 38 mẫu tham quan và dữ liệu xem ngoại tuyến. Bản ZIP chỉ để xem và chỉnh trực tiếp bằng Blender.

- them_sau cộng từ 0 đến 4 mét vào chiều sâu gốc của 33 mẫu có trong cấu hình.
- them_ngang_moi_nhip cộng từ 0 đến 1,5 mét cho từng nhịp ở sáu mẫu nhà đô thị. Nhà ống hai tầng đang cộng 0,4 m ngang và 1 m sâu vào 4,8 × 10 m. Giảm về 0 để trở lại kích thước gốc.
- Năm mẫu nhà vùng miền và mái tôn giữ nguyên khung vì hiên, vì kèo và mái gắn với vị trí cột. Chỉnh trực tiếp trong Blender. Mỗi tầng có đối tượng Nội thất riêng, vào Edit Mode, trỏ vào phần cần sửa và nhấn L để chọn khối liên thông.
- Nếu chỉnh tay trong Blender, cần tự xuất lại GLB và cập nhật dữ liệu va chạm cùng trình xem. Tệp HTML dùng bản nhúng đã nén.
