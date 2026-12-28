from pathlib import Path
import json,zipfile,collections,io,sys
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[2]
out=root/'anh-chup/viet-nam-26'
web=root/'trang-xem/viet-nam-26'
data=json.loads((web/'catalog.js').read_text(encoding='utf8').split('=',1)[1])
rows=data['rows']
assert len(rows)==235
count=collections.Counter(r['group'] for r in rows)
read=lambda p:json.loads(p.read_text(encoding='utf8'))
# Calibrate doorway against the original character's bounds.
size=read(out/'chuan/0.json')['metrics'][1]['size']
for k in ['nha-o/nha-ton-hien','nha-vung-mien/nha-ruong','nha-vung-mien/nha-vuon-nam-bo']:
 r=next(x for x in rows if x['key']==k)
 for step in range(21):
  x,y,z=0,-4.15+step*.1,next(iter(r['pivots'].values()))[2]+size[1]*.5
  for center,dim in r['colliders']:
   assert any(abs(a-b)>=(c+d)/2 for a,b,c,d in zip((x,y,z),center,dim,(size[0],size[2],size[1]))), (k,step)
table=[]
for p in sorted(out.glob('*/*bench.json')):
 if p.stem.endswith('-xabench'):continue
 k=p.parent.name+'/'+p.stem[:-5]
 name=next(r['title'] for r in rows if r['key']==k)
 vals=[]
 for mode in ['bench','batch','-xabench','-xabatch']:
  m=read(out/(k+mode+'.json'))['test']
  vals.append(("%.1f / %.1f"%(m['median'],m['p95'])).replace('.',','))
 table.append('| '+name+' | '+' | '.join(vals)+' |')
doc="""# Kho Việt Nam 26 · 27/12/2026

[Mở thư viện ngoại tuyến](../trang-xem/viet-nam-26/index.html) · [Thông số từng mẫu](viet-nam-26.csv) · [Địa danh và nguồn tham khảo](nguon-vn26.md)

Giải nén nguyên cây thư mục rồi mở trang-xem/viet-nam-26/index.html bằng Edge hoặc Chrome. Tìm tên có dấu hoặc không dấu, bấm vào thẻ để xoay, thu phóng, đổi ngày đêm hay xem va chạm. Hai nút GLB và Blender lấy tệp đang chọn. Blender luôn là nguồn chi tiết. Dùng Material Preview để xem ảnh vật liệu và biển hiệu.

## Phạm vi

235 mẫu thuộc 24 nhóm, gồm 221 mẫu bổ sung và 14 biến thể nâng cấp địa danh từ kho cũ. Bản gần và xa được tính là một mẫu. Giữ nguyên mô hình gốc và bản đồ. Bộ này dùng phong cách game cách điệu. Các cảnh quan, công trình văn hóa được mô phỏng theo đặc điểm nhận diện, không có độ chính xác khảo sát. Một số mẫu dùng chung phần khung. Nhiều công trình có sảnh và mặt tiền, chưa có đủ nội thất, cầu thang hay từng phòng.

| Nhóm | Số mẫu |
|---|---:|
"""+'\n'.join('| '+name+' | '+str(count[g])+' |' for g,name in data['groups'].items())+"""

## Cấu trúc và tỷ lệ

- Mỗi tên có cùng đường dẫn con trong file-blender, mo-hinh, mo-hinh-xa và anh-chup, dưới viet-nam-26. Bộ 14 biến thể nằm trong di-san. Tên mẫu gốc lưu trong thuộc tính mau_goc của mesh nhập. 54 mẫu có nhãn thương hiệu từ kho. Tháo hoặc đổi ảnh trên vật thể Logo hoặc Nhan_Giot_Deo ở bản gần. Không gắn thương hiệu hư cấu lên di sản. Chưa xác minh quyền nhãn hiệu.
- Một đơn vị bằng một mét. JSON bên cạnh GLB gần ghi gốc quay, điểm neo, va chạm bằng tọa độ Blender XYZ, Z hướng lên. Chuyển điểm sang Three.js bằng (x,z,−y), kích thước bằng (w,h,d) từ (w,d,h). Tàu lấy mực nước làm mốc. Di sản giữ nền gốc, dây có độ võng và cây có phần rễ. 114 mẫu có hộp riêng theo bộ phận, 121 dùng hộp bao tự động. Tệp JSON phải được game đọc riêng.
- Ảnh chuẩn trong anh-chup/viet-nam-26/chuan lần lượt là nhà cấp bốn, nhà ống, tạp hóa và xe số cũ, cùng Thành Quang nhẹ cao 1,745 m trên lưới 1 m. Ba nhà gốc chưa có bản xa trùng tên nên chỉ xe số có đủ hai mức trong ảnh chuẩn. Cửa nhà mái tôn rộng 2 m, cao 2,23 m trước khi trừ khung, mặt hiên cao 0,32 m. Đã thử hộp bao nhân vật qua 21 vị trí dọc lối chính của nhà mái tôn, nhà rường, nhà vườn ở cao độ sàn. Mặt quầy tính tiền cao 0,926 m, neo ngồi xe máy điện ở 0,766 m. Chưa kiểm thử nhân vật ngồi, leo bậc hoặc đi xuyên các phòng trong game.
- 15 động vật và 5 NPC có chuyển động bằng các phần rời. Bò, bê, heo và dê có các đoạn bước đi, ăn, nằm xuống, đứng lên lần lượt ở khung 1–25, 25–49, 49–73, 73–97 với 24 hình/giây. Chim đang vỗ cánh cần khoảng trống dưới cánh. Chưa có AI, hành vi đàn hoặc mô phỏng giao thông.

## Hiệu năng và kiểm tra

Đã mở lại 235 nguồn Blender 5.3, nạp 470 GLB qua GLTFLoader của dự án và kết xuất từng mức. Các con số hình học lấy trực tiếp từ chỉ mục GLB. Tổng 832.089 tam giác ở gần và 141.720 ở xa, giảm 83,0%. Tổng GLB 60,57 MB và 8,28 MB, giảm 86,3%. Bản xa bỏ ảnh vật liệu, gộp phần tĩnh và giữ các phần chuyển động. Cột RGBA trong CSV ước tính bộ nhớ ảnh giải mã chưa gồm mipmap và chưa trừ ảnh dùng chung.

Thử 100 bản sao của từng mẫu trên Edge, WebGL 2, GTX 1650 Ti, 1280 × 720, tắt bóng đổ. Mỗi ô là thời gian trung vị / phân vị 95 theo mili giây, 30 khung sau 6 khung khởi động, có đọc một điểm ảnh để chờ GPU. Có một mặt nền. Số đo là chi phí kết xuất của cảnh thử, không đại diện cho FPS trong game.

| Mẫu | Gần riêng | Gần dùng chung | Xa riêng | Xa dùng chung |
|---|---:|---:|---:|---:|
"""+'\n'.join(table)+"""

Dùng [staticBatch](../script-blender/vn26/instances.mjs) cho các vật tĩnh lặp lại. Truyền THREE, g.scene vừa nạp và mảng Matrix4 vị trí. Ví dụ 100 chung cư gần giảm từ 4.101 xuống 42 lần vẽ tính cả nền. Tách riêng bản tương tác có cửa hoặc bánh chuyển động. Chia bản sao theo ô không gian để dễ ẩn ngoài tầm nhìn. Nạp GLB xa khi vật thể nhỏ trên màn hình, thay bằng bản gần khi đến sát. Hai mức và bộ gộp chưa tích hợp vào map đang tạm dừng.

Kiểm tra danh mục toàn dự án ghi nhận 247 cảnh báo ngoài bộ này, gồm đường dẫn cũ chưa phân nhóm và bản xa còn thiếu. Không thay đổi những mục đó. Trong bộ mới không có cảnh báo của kho.py. Đã thử tìm kiếm, tải hai mức, đổi ánh sáng và bật va chạm trên sáu mẫu trong thư viện ngoại tuyến. Vẫn cần kiểm thử trong cảnh game thật khi tiếp tục dựng map.

## Tái xuất trong dự án gốc

Bộ ZIP chứa nguồn Blender đã đóng gói chất liệu và trình xem chạy độc lập. Để chạy lại mã dựng cần kho gốc có thuong-hieu, chat-lieu, các GLB địa danh và thư viện Three.js. Chạy materials.py bằng Python có Pillow, dùng Blender nền chạy run.py với tham số sau dấu -- là buildings,goods,shops,transport,boats,nature,village,landmarks,heritage,street. Có thể thêm chuỗi lọc tên sau danh sách. Chạy verify_blend.py bằng Blender để căn khung. Dùng Node với playwright-core và Edge chạy check.cjs, sau đó chạy catalog.py --publish bằng Python. Các bước này ghi lại bộ 26 nên cần lưu riêng bản đã chỉnh tay.
"""
(root/'ke-hoach/VIET-NAM-26.md').write_text(doc,encoding='utf8')
keep=[]
for r in rows:
 key=r['key']
 for i,folder in enumerate(['mo-hinh','mo-hinh-xa']):
  p=root/folder/'viet-nam-26'/(key+'.glb')
  dest=out/(key+('-xa' if i else '')+'.png')
  assert dest.stat().st_mtime>=p.stat().st_mtime,key
  keep.extend([p,dest,dest.with_suffix('.json')])
 keep.extend([root/'file-blender/viet-nam-26'/(key+'.blend'),root/'mo-hinh/viet-nam-26'/(key+'.json')])
for p in [web,root/'script-blender/vn26',out/'chuan']:
 keep.extend(f for f in p.rglob('*') if f.is_file() and '__pycache__' not in f.parts)
keep.extend(root/'ke-hoach'/f for f in ['VIET-NAM-26.md','viet-nam-26.csv','nguon-vn26.md'])
keep.extend(out.glob('*/*bench.json'));keep.extend(out.glob('*/*batch.json'))
dest=root/'Viet-Nam-26.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
 for file in keep:z.write(file,file.relative_to(root).as_posix())
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 print(len(z.namelist()),dest.stat().st_size)

