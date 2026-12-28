# Kho thương hiệu Việt · 28 nhóm

Mở [trang tra cứu](index.html) sau khi giải nén toàn bộ. Giữ cấu trúc thư mục để các đường dẫn tương đối hoạt động. Tìm tên không dấu, lọc ngành và chọn nguồn “Dự trữ” để chỉ xem 445 bộ mới. Mỗi nhóm có bảng mẫu riêng. [Danh mục máy đọc](danh-muc.json) và [bảng CSV](danh-muc.csv) dùng đường dẫn tính từ thư mục thuong-hieu.

- 100 tên trong kho chính, 12 tên ở bộ bổ sung 01 và 3 tên riêng của Cù Lao. Biển Cù Lao của Giỏ Cói, Sân Gạch và Xuồng Con là biến thể và vẫn nằm trong cu-lao. Ba tên này chỉ tính một lần.
- 445 bộ dự trữ dùng chung một số họa tiết theo ngành, phối cùng chữ, khung và màu khác nhau. Chưa tra cứu nhãn hiệu hoặc gắn các bộ mới lên mô hình. Giữ nguyên biển di tích và địa danh.
- 103 tên có liên kết GLB trong dự án. [Kiểm tra mẫu](kiem-tra-mau.csv) thống kê 100 mẫu gần, 100 mẫu xa và 10 công trình Cù Lao theo cấu trúc GLB. Ô vật liệu trống nghĩa là không khớp từ khóa. Chưa kiểm tra ngoại hình từng mô hình. ZIP chỉ chứa đồ họa và danh mục.
- Mỗi bộ mới có SVG dạng đường cong và PNG. Biển ngang và tem dán 1024 × 256, biển vuông 512 × 512, huy hiệu và logo 256 × 256. Thay đúng tỷ lệ và thử độ tương phản trước khi xuất. Logo một màu và tem dán dùng nền trong suốt.
- Để dựng lại bộ mới trên Windows, dùng Python với fonttools, resvg-py, pillow và các phông Windows liệt kê trong tao.py. Chạy tao.py trên bản sao để tránh ghi đè chỉnh sửa. Kho gốc và bộ script gắn thương hiệu cũ giữ nguyên.
