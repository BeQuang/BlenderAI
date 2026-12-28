"""Kiểm tra cả hai GLB, đóng gói dữ liệu ngoại tuyến và đăng ký danh mục."""
import gzip,json,base64,struct,csv,shutil,sys
from pathlib import Path
from io import BytesIO
from PIL import Image
root=Path(__file__).resolve().parents[2]
src=root/'mo-hinh/viet-nam-26'
web=root/'trang-xem/viet-nam-26'
qa=root/'anh-chup/viet-nam-26'
def read(p):return json.loads(p.read_text(encoding='utf8'))
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False)
groups=dict(x.split('=',1) for x in """nha-o=Nhà ở
nha-vung-mien=Nhà vùng miền
lap-ghep=Lắp ghép
noi-that=Nội thất
ban-le=Bán lẻ
dich-vu=Dịch vụ
an-uong=Quán ăn
mon-an=Món ăn
do-uong=Đồ uống
vat-pham=Vật phẩm
thuong-mai=Thương mại
giao-duc=Giáo dục
y-te=Y tế
cong-cong=Công cộng
xe-co=Xe cộ
tau-thuyen=Tàu thuyền
ben-cang=Bến cảng và xưởng
dong-vat=Động vật
nong-nghiep=Cây và nông nghiệp
ha-tang=Hạ tầng
tien-ich=Tiện ích
nhan-vat=Nhân vật
dia-danh=Địa danh
di-san=Di sản""".splitlines())
def audit(path,record):
 raw=path.read_bytes()
 magic,v,size,n,kind=struct.unpack_from('<4sIII4s',raw)
 assert magic==b'glTF' and size==len(raw) and v==2 and kind==b'JSON',path
 j=json.loads(raw[20:20+n]);assert all('uri' not in b for b in j['buffers'])
 tri=calls=mem=0
 for m in j['meshes']:
  for p in m['primitives']:
   calls+=1
   tri+=j['accessors'][p['indices']]['count']//3
 for im in j.get('images',[]):
  b=j['bufferViews'][im['bufferView']];start=28+n+b.get('byteOffset',0)
  img=Image.open(BytesIO(raw[start:start+b['byteLength']]))
  mem+=img.width*img.height*4
  img.verify()
 record['tri'].append(tri);record['bytes'].append(size);record['draw'].append(calls);record['texture'].append(mem)
 return raw,[m['name'][1:] for m in j.get('materials',[]) if m.get('name','').startswith('@')]
rows=[]
for p in sorted(src.glob('*/*.json')):
 x=read(p);key=x['key'];group=key.split('/')[0]
 assert group in groups,group
 rec=dict(group=group,tri=[],bytes=[],draw=[],texture=[],**x)
 assert (root/'file-blender/viet-nam-26'/(key+'.blend')).is_file()
 for i,base in enumerate(('mo-hinh','mo-hinh-xa')):
  name=key+('-xa' if i else '')
  f=root/base/'viet-nam-26'/(key+'.glb')
  raw,brands=audit(f,rec)
  test=read(qa/(name+'.json'))['metrics'][0]
  assert not rec['motion'] or test['clips']==1,key
  if not i:rec.update(brands=brands,dimensions=test['size'],min=test['min'])
  assert (qa/(name+'.png')).stat().st_size>1000
  file=web/'data'/(name+'.js');file.parent.mkdir(parents=True,exist_ok=True)
  if not file.exists() or file.stat().st_mtime<f.stat().st_mtime:
   file.write_bytes(b'window.packed="'+base64.b64encode(gzip.compress(raw,compresslevel=5,mtime=0))+b'";')
 if rec['tri'][1]>=rec['tri'][0]:print('LOD',key,rec['tri'])
 rows.append(rec)
groups={k:v for k,v in groups.items() if any(r['group']==k for r in rows)}
rows.sort(key=lambda r:(list(groups).index(r['group']),r['key']))
(web/'catalog.js').write_text('window.catalog='+dump(dict(rows=rows,groups=groups)),encoding='utf8')
shutil.copy(Path(__file__).with_name('gallery.html'),web/'index.html')
with (root/'ke-hoach/viet-nam-26.csv').open('w',encoding='utf-8-sig',newline='') as f:
 c=csv.writer(f);c.writerow(['Tên','Nhóm','Đường dẫn','Tam giác gần','Tam giác xa','Byte gần','Byte xa','Primitive gần','Primitive xa','RGBA gần (byte)','RGBA xa (byte)','Ngang m','Sâu m','Cao m','Nhãn','Số điểm xoay','Số phần động','Va chạm'])
 for r in rows:
  w,h,d=r['dimensions']
  c.writerow([r['title'],groups[r['group']],r['key'],*r['tri'],*r['bytes'],*r['draw'],*r['texture'],round(w,4),round(d,4),round(h,4),','.join(r['brands']),len(r['pivots']),len(r['motion']),'Hộp bao' if r['automatic'] else 'Từng phần'])
print(len(groups),len(rows),'motion',sum(bool(r['motion']) for r in rows),'colliders',sum(not r['automatic'] for r in rows),'branded',sum(bool(r['brands']) for r in rows))
for k in ['tri','bytes','draw','texture']:print(k,[sum(r[k][i] for r in rows) for i in range(2)])
print('Top',sorted([(r['tri'][0],r['key']) for r in rows],reverse=True)[:6])
if '--publish' in sys.argv:
 path=root/'danh-muc.json'
 j=read(path);j['loai']['viet-nam-26']={'ten':'Việt Nam · Bộ 26','kieu':groups}
 j['bo']['vn26']=['viet-nam-26/'+r['key'] for r in rows]
 path.write_text(json.dumps(j,ensure_ascii=False,indent=1)+'\n',encoding='utf8',newline='\n')
