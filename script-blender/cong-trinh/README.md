# Bộ mẫu công trình Việt Nam

Mỗi script dựng một nhóm, dùng chung `bo_phan.py` (mái đao, tường cửa vòm, cột, phào, chữ, cờ). Mẫu ra ở `mo-hinh/nha-cua/cong-trinh-viet/`, bản nhẹ cùng tên ở `mo-hinh-xa/`.

```
python script-blender/cong-trinh/ha_noi.py                                  # dựng cả nhóm
CHI="khue-van-cac" KHONG_BLEND=1 python script-blender/cong-trinh/ha_noi.py  # dựng thử một mẫu
```

Cần Python có `bpy`, `numpy`. Script ghi đè file cùng tên trong `file-blender/`, `mo-hinh/`, `mo-hinh-xa/`.

## Quy ước

- Đơn vị mét, gốc ở giữa chân công trình, mặt tiền nhìn về +z. Giữ kích thước thật khi công trình dưới khoảng 60 m, lớn hơn thì thu nhỏ và ghi tỉ lệ trong chú thích của hàm.
- Dưới 30.000 tam giác (công trình rất lớn dưới 40.000), tối đa 9 vật liệu.
- Bản nhẹ tự rút gọn và bỏ mảnh nhỏ. Phần quyết định dáng mà ghép từ nhiều mảnh nhỏ thì thêm khối trơn trong `with k.chi("xa"):`, chi tiết vụn thì để trong `with k.chi("gan"):`.
- Mẫu mới nằm trong mục `khong_goi` của `danh-muc.json` nên chưa làm nặng gói của game. Muốn dùng trong game thì xoá tên khỏi mục đó.
