from pathlib import Path
import json,base64,struct
R=Path(__file__).resolve().parents[2]
out=next((R/'hinh-2d').glob('*/game/cu-lao'))
lib=R/'trang-xem/thu-vien'
modules={}
for name,path in [('three','three.module'),('core','three.core'),('orbit','addons/controls/OrbitControls'),('gltf','addons/loaders/GLTFLoader'),('bufferutils','addons/utils/BufferGeometryUtils'),('skel','addons/utils/SkeletonUtils')]:
 s=(lib/(path+'.js')).read_text(encoding='utf8').replace('./three.core.js','core').replace('../utils/BufferGeometryUtils.js','bufferutils').replace('../utils/SkeletonUtils.js','skel')
 modules[name]=s
layout=json.loads((out/'bo-tri.json').read_bytes())
pins=layout['pins']+[layout['dock']]
glb=(out/'Binh-Son-Cu-Lao.glb').read_bytes()
data=json.loads(glb[20:20+struct.unpack_from('<I',glb,12)[0]])
assert len(data['images'])==10 and sum(n.get('name','').startswith('BS_') for n in data['nodes'])==308
assert all('bufferView' in i for i in data['images'])
assert next(m for m in data['materials'] if m['name']=='bc4930')['pbrMetallicRoughness']['baseColorFactor'][1]<.2
avatars={name:base64.b64encode((R/'mo-hinh/nhan-vat/nguoi-that'/(key+'-moi.glb')).read_bytes()).decode()
         for name,key in zip(['Thành Quang','Thanh Lý','Tấn Phước','Phú Bảo'],['thanh-quang','thanh-ly','tan-phuoc','phu-bao'])}
from shapely import Polygon,LineString,box,union_all,get_parts
geo=json.loads((out.parent/'binh-son.json').read_bytes())
area=box(-680,-640,550,440)
def layer(k):
 return union_all([Polygon(a,b).intersection(area) for a,*b in geo[k] if Polygon(a).intersects(area)])
paths=[LineString(r['p']).buffer(r['w']/2) for r in geo['roads'] if LineString(r['p']).intersects(area)]
ground=layer('land').difference(layer('water')).union(union_all(paths)).intersection(area)
ground=ground.difference(union_all([Polygon(r) for r in layout["ponds"]]))
streets=[list(line.coords) for r in geo['roads'] for line in get_parts(LineString(r['p']).intersection(area.buffer(-1))) if line.geom_type=='LineString' and line.length>0]
zones=[[list(r.coords) for r in [g.exterior,*g.interiors]] for g in get_parts(ground) if g.geom_type=='Polygon']
html="""<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cù Lao 3D · Bình Sơn</title>
<style>
body{margin:0;font:14px Segoe UI,Arial;color:#17463f;background:#d5e9ee;overflow:hidden}
canvas{display:block;touch-action:none}aside,footer,#loading{position:absolute;padding:16px;background:#fffdf5f2;border-radius:16px;box-shadow:0 5px 30px #143a3926}
aside{left:18px;top:18px;width:min(300px,80vw)}h2{margin:2px 0 10px;font-weight:650}small{letter-spacing:2px;font-weight:700;color:#a54e2e}
select,button{font:inherit;color:inherit;border:1px solid #c8d6ce;border-radius:8px;background:white;padding:8px;cursor:pointer}
select{width:100%;margin-bottom:8px}button:hover,button.active{background:#13655d;color:white}p{margin:9px 0 0;font-size:12px}footer{bottom:12px;right:14px;padding:9px 14px;font-size:12px}a{color:inherit}#loading{top:48%;left:50%;transform:translateX(-50%)}
#play{margin-top:10px;border-top:1px solid #c8d6ce;padding-top:10px}#actor{width:52%;margin:0}#walk{font-weight:bold}#hint{line-height:1.65}#detail{font-weight:600}
#travel{background:#12655c;color:white;width:100%;margin:9px 0}#speed{width:67%;margin:0}
dialog{width:min(78vw,max(490px,76vh),820px);border:0;border-radius:18px;color:inherit;background:#fffdf5;padding:18px;max-height:88vh}
dialog::backdrop{background:#092e38a8}#atlas{width:min(100%,max(260px,calc(100vh - 260px)));margin:auto;cursor:crosshair;border-radius:10px}
#closeTravel{float:right}#destinations{display:grid;grid-template-columns:repeat(2,1fr);gap:4px;margin-top:8px}
#destinations button{text-align:left;font-size:12px;padding:4px}#tip{margin:8px 0}
@media(max-height:550px){aside{max-height:75vh;overflow:auto}}
</style><aside><small>BÌNH SƠN &nbsp; / &nbsp; BẢN DỰNG THỬ</small><h2>Cù Lao 3D</h2>
<select id="pin" aria-label="Địa điểm"></select>
<button id="front" class="active">Mặt tiền</button> <button id="above">Toàn khu</button> <button id="map">Bình Sơn</button>
<div id="play"><button id="walk">Đi bộ</button> <select id="actor" aria-label="Nhân vật"></select></div>
<button id="travel">Dịch chuyển nhanh · M</button>
<label>Tốc độ &nbsp;<select id="speed"><option value="2.05">Đi bộ · 2 m/s</option><option value="8" selected>Nhanh · 8 m/s</option><option value="20">Siêu tốc · 20 m/s</option></select></label>
<p id="detail"></p><p id="hint"></p><p id="orbitHint">Kéo trái để xoay · Kéo phải để di chuyển · Cuộn để thu phóng</p>
<p><a href="../index.html">Bản đồ 2D</a> &nbsp; · &nbsp; <a href="tong-quan.png">Ảnh tổng thể</a> &nbsp; · &nbsp; <a href="cho.png">Ảnh chợ</a> · <a href="lang.png">Ảnh lăng</a></p></aside>
<footer>© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> · ODbL 1.0</footer><div id="loading">Đang nạp khu Cù Lao…</div>
<dialog id="travelBox"><button id="closeTravel">Đóng · Esc</button><h2>Cù Lao</h2>
<p id="tip">Chấm cam là bạn. Nhấp để đến đường gần nhất hoặc chọn một địa điểm.</p>
<canvas id="atlas" width="1230" height="1080"></canvas><div id="destinations"></div></dialog>
<script>
const imports={};
for(const [key,src] of Object.entries(__MODULES__))imports[key]=URL.createObjectURL(new Blob([src],{type:'text/javascript'}));
const im=document.createElement('script');im.type='importmap';im.textContent=JSON.stringify({imports});document.head.append(im);
</script>
<script type="module">
import * as T from 'three';
import {GLTFLoader} from 'gltf';
import {OrbitControls} from 'orbit';
const pins=__PINS__, $=id=>document.getElementById(id), pin=$('pin');
for(const p of pins)pin.add(new Option(p.name,p.key));
pin.value=location.hash==='#lang'?'lang':location.hash==='#cho'?'cho':'ben';
try{
const renderer=new T.WebGLRenderer({antialias:true,logarithmicDepthBuffer:true});
renderer.setPixelRatio(Math.min(devicePixelRatio,1.6));renderer.setSize(innerWidth,innerHeight);document.body.append(renderer.domElement);
const scene=new T.Scene(),cam=new T.PerspectiveCamera(48,innerWidth/innerHeight,.1,95000),ctrl=new OrbitControls(cam,renderer.domElement);
scene.background=new T.Color('#c9e5ed');ctrl.maxPolarAngle=Math.PI*.493;ctrl.minDistance=2;ctrl.maxDistance=60000;ctrl.screenSpacePanning=false;
scene.add(new T.HemisphereLight(0xfff7eb,0xbfc9be,1.85));
const light=new T.DirectionalLight(0xfff3db,2.05);scene.add(light,light.target);
renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap;
light.shadow.mapSize.set(2048,2048);Object.assign(light.shadow.camera,{left:-58,right:58,top:58,bottom:-58,near:1,far:300});light.shadow.camera.updateProjectionMatrix();light.shadow.normalBias=.035;
const bytes=Uint8Array.from(atob('__GLB64__'),c=>c.charCodeAt(0));
const {scene:model}=await new GLTFLoader().parseAsync(bytes.buffer,'');
scene.add(model);model.traverse(o=>{if(o.isMesh){o.receiveShadow=true;o.castShadow=o.geometry.boundingSphere?.radius<100}});
SCENERY
WALKCODE
function view(mode){
 setMode(mode);
 const p=pins[pin.selectedIndex],s=Math.max(p.w,p.h),a=p.a;
 for(let id of ['above','front','map'])$(id).classList.toggle('active',id===mode);
 light.castShadow=mode==='front';
 if(mode==='walk'){spawn(p);return}
 if(mode==='front'){
  ctrl.target.set(p.X,2,-p.Y);cam.position.set(p.X+s*(.24*Math.cos(a)+1.22*Math.sin(a)),s*({lang:.16,cho:.28}[p.key]??.46)+2,-p.Y+s*(1.22*Math.cos(a)-.24*Math.sin(a)));
  $('detail').textContent=p.key==='ben'?'Bến Cù Lao · Vị trí minh họa':({cho:'Chợ Cù Lao · Mái ước theo ảnh vệ tinh, mặt tiền minh họa',lang:'Lăng Vạn Mỹ Tân · Theo mô tả di tích, kích thước ước lượng',san:'Sân Cù Lao · Mặt sân minh họa',truong:'Trường số 2 · Bố cục ước theo ảnh vệ tinh'})[p.key] || p.name+' · Lệch ghim '+Math.round(Math.hypot(p.X-p.x,p.Y-p.y))+' m';
 }else{
  const far=mode==='map';ctrl.target.set(far?-1000:-65,0,far?4750:80);cam.position.copy(ctrl.target).add(far?new T.Vector3(0,35500,1000):new T.Vector3(100,1100,550));
  $('detail').textContent=far?'308 ô nền · Cù Lao có công trình 3D':'Nhà dân và cây xanh bố trí minh họa';
 }
 light.target.position.copy(ctrl.target);light.position.copy(ctrl.target).add(new T.Vector3(45,90,55));ctrl.update();draw()
}
pin.onchange=()=>view(walking?'walk':'front');for(let id of ['front','above','map'])$(id).onclick=()=>view(id);
ctrl.addEventListener('change',draw);window.onresize=()=>{cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight);draw()};
view('walk');$('loading').remove();requestAnimationFrame(frame);
}catch(err){$('loading').textContent='Không nạp được 3D. Mở ảnh tổng thể hoặc tệp Blender. '+err.message;console.error(err)}
</script></html>"""
html=html.replace('SCENERY',Path(__file__).with_name('scenery.js').read_text('utf-8-sig')).replace('WALKCODE',Path(__file__).with_name('walk.js').read_text('utf8')).replace('__STREETS__',json.dumps(streets)).replace('AVATARS',json.dumps(avatars,ensure_ascii=False)).replace('__ZONES__',json.dumps(zones))
html=html.replace('__PINS__',json.dumps(pins,ensure_ascii=False)).replace('__GLB64__',base64.b64encode(glb).decode()).replace('__MODULES__',json.dumps(modules).replace('</','<\\/'))
(out/'index.html').write_text(html+'<!--'+(lib/'LICENSE').read_text()+'-->',encoding='utf8')
f=out.parent/'index.html'
s=f.read_text(encoding='utf8')
if 'cu-lao/index.html' not in s:f.write_text(s.replace('</h1>','</h1><a style="color:#fff;background:#12655c;padding:9px 14px;border-radius:8px;text-decoration:none;margin-bottom:10px" href="cu-lao/index.html">Mở Cù Lao 3D ↗</a>',1),encoding='utf8')
print(len(html))





