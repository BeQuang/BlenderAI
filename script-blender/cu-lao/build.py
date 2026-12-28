from pathlib import Path
import bpy,json,math,random
from mathutils import Vector,Matrix,Quaternion
from math import sin,cos,pi
R=Path(__file__).resolve().parents[2]
out=next((R/'hinh-2d').glob('*/game/cu-lao'))
D=json.loads((out/'bo-tri.json').read_bytes())
bpy.ops.wm.open_mainfile(filepath=str(out.parent/'Binh-Son.blend'))
sc=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
def col(n):
 c=bpy.data.collections.new(n);sc.collection.children.link(c);return c
poi=col('06 • Cù Lao | Công trình')
houses=col('07 • Cù Lao | Nhà dân')
trees=col('08 • Cù Lao | Cây xanh')
props=col('09 • Cù Lao | Đời sống')
cams=col('10 • Góc kiểm tra')
def rgb(s):return [(int(s[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1]
for k,s in dict(local='b6afa0',land='82965d',water='527a7d',main='828787',trail='bd9f6c',artery='777876').items():
 if k in bpy.data.materials:bpy.data.materials[k].diffuse_color=rgb(s)
def export(path,only=True):
 for m in bpy.data.materials:
  if m.name.startswith('goc') or m.name in [p['name'] for p in D['pins']]:continue
  rgba=tuple(m.diffuse_color)
  m.use_nodes=True
  sh=m.node_tree.nodes.get('Principled BSDF')
  if sh and not sh.inputs['Base Color'].is_linked:
   sh.inputs['Base Color'].default_value=rgba
   sh.inputs['Roughness'].default_value=.85
 path.parent.mkdir(exist_ok=True,parents=True)
 bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=only, use_visible=True,export_animations=False,export_copyright=sc['credit'],export_extras=True)
def obj(n,m,c):
 o=bpy.data.objects.new(n,m);c.objects.link(o);return o
cream='ffebbc';red='bc4930';dark='493536';teal='126663';white='fff6dd';gold='f5ad39';blue='497683'
def B(x,y,z,w,d,h,c,ang=0,roll=0):
 n=len(V)
 for Z in [-h/2,h/2]:
  for X,Y in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]:
   t=Y*cos(roll)-Z*sin(roll)
   V.append((x+X*cos(ang)-t*sin(ang),y+X*sin(ang)+t*cos(ang),z+Y*sin(roll)+Z*cos(roll)))
 for f in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
  F.append(tuple(n+j for j in f));C.append(c)
def roof(x,y,z,w,d,c=red):
 for sign in [-1,1]:
  B(x,y+sign*d/4,z+d*.083,w,d*.53,.16,c,0,-sign*.32)
  for k in range(int(w*2)):
   B(x-w/2+.2+k*.5,y+sign*d/4,z+d*.083+.085,.045,d*.53,.055,'dd7646' if c==red else c,0,-sign*.32)
 B(x,y,z+d*.17,w+.24,.26,.22,dark)
def window(x,y,z,w=1.45):
 B(x,y,z,w+.25,.15,1.8,white);B(x,y-.1,z,w,.1,1.58,blue)
 B(x,y-.18,z,.08,.08,1.62,cream);B(x,y-.18,z+.38,w,.08,.08,cream)
 B(x,y-.18,z-.87,w+.4,.37,.12,white)
def post(x,y,h,c=cream):
 B(x,y,h/2,.32,.32,h,c);B(x,y,.35,.52,.52,.7,dark);B(x,y,h-.21,.54,.54,.28,gold)
def sign(p,x,y,z,w):
 m=bpy.data.meshes.new('Biển '+p['key']);h=w*200/1024
 m.from_pydata([(x+u*w,y,z+v*h) for u,v in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]],[],[(0,1,2,3)])
 uv=m.uv_layers.new()
 for j,v in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[j].uv=v
 mat=bpy.data.materials.new(p['name']);mat.use_nodes=True
 nt=mat.node_tree;tex=nt.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(R/p['sign']));tex.image.pack()
 nt.links.new(tex.outputs[0],nt.nodes.get('Principled BSDF').inputs['Base Color'])
 m.materials.append(mat);B(x,y+.11,z,w+.16,.18,h+.16,cream)
 return obj('Biển • '+p['name'],m,poi)
def move(o,p,x=0,y=0,z=0,a=0):
 t=p['a'];o.location=(p['X']+x*cos(t)-y*sin(t),p['Y']+x*sin(t)+y*cos(t),z);o.rotation_euler.z=t+a
exec(Path(__file__).with_name("landmarks.py").read_text("utf-8-sig"))
random.seed(14)
extras=[]
for i,p in enumerate(D['pins']):
 V=[];F=[];C=[];w=p['w'];h=p['h']
 B(0,0,-.045,w-.1,h-.1,.15,'cfb48f' if i!=2 else '529451')
 if i==0:
  B(0,9,4,46,14,8,'edbc65');roof(0,9,8.2,48,16,'874737')
  B(19,-6,1.82,9,12,3.6,'e1be79')
  for side in [-1,1]:B(19+side*2.5,-6,4.25,13,5.15,.16,'608c7b',pi/2,side*.25)
  for yy in [-10,-7,-4,-1]:
   B(14.45,yy,1.85,.17,1.8,1.85,teal)
   B(14.32,yy,1.85,.15,.09,1.85,cream)
  for level in [0,4]:
   B(0,1,level+.1,46,3,.2,cream)
   for x in range(-21,22,3):
    if x%9==0:
     B(x,1.9,level+1.55,1.95,.22,2.9,teal);B(x,1.75,level+1.55,.065,.1,2.9,gold)
    else:window(x,2,level+1.99,1.9)
    if level==0:post(x,0,8)
   if level:B(0,0,4.7,46,.2,1.25,white)
  for x in [-24,24]:B(x,0,.65,.3,37,1.3,cream)
  for s in [-1,1]:
   post(5.5*s,-17,4.6,red);B(15*s,-17,.6,18,.35,1.2,cream)
  roof(0,-17,4.65,13,3);board=sign(p,0,-18.55,3.82,10.4)
  extras.append(('cot-co-truong',p,0,-6,0,7))
  for x in [-20,10]:
   for y in [-5,-12]:extras.append(('cay-phuong-que',p,x,y,0,7))
 elif i==1:
  board=market(p)
 elif i==2:
  B(0,0,.037,53.95,86.95,.016,'79834c')
  rng=random.Random(17)
  for j in range(210):
   x=rng.uniform(-21,21);y=rng.uniform(-36,36)
   B(x,y,.046+j*.00004,rng.uniform(.8,5),rng.uniform(.3,2),.002,rng.choice(['85874f','85824a','758046','82894e']),rng.uniform(-1,1))
  for y in [-36,36]:B(0,y,.054,9,5,.004,'a68d60')
  for s in [-1,1]:
   B(s*24,0,.06,.14,78,.03,white);B(0,s*39,.06,48,.14,.03,white)
   for x in [-3.6,3.6]:B(x,s*39,1.25,.12,.12,2.5,white)
   B(0,s*39,2.5,7.32,.12,.12,white)
   for x in [-13,13]:B(x,s*32,.06,.14,14,.03,white)
   B(0,s*25,.06,26,.14,.03,white)
  B(0,0,.06,48,.14,.03,white)
  for j in range(64):
   a=j*pi/32;B(8*cos(a),8*sin(a),.06,.15,.81,.03,white,a)
  for x in [-4,4]:post(x,-42,2)
  board=sign(p,0,-42.2,1.55,8.5)
 elif i==3:
  board=shrine(p)
 else:
  tint=['199891','b74965','dd8031','426da1','d44d25','277b99'][i-4]
  B(0,1,2.35,8.2,9,4.7,cream);roof(0,1,4.82,9.25,10.5)
  B(0,-3.55,1.6,4.2,.2,3.2,dark)
  for x in [-1.02,1.02]:
   B(x,-3.69,1.57,1.97,.09,3,tint)
   B(x,-3.76,1.93,1.78,.08,1.98,blue)
   B(x,-3.82,2.35,1.85,.06,.07,cream)
   B(x*.22,-3.85,1.3,.06,.08,.5,gold)
  for x in [-3,3]:window(x,-3.56,1.85,1.25)
  for j in range(16):
   c=tint if j%2 else white
   B(-3.75+j*.5,-4.67,3.48,.5,2.24,.11,c,0,.25)
   B(-3.75+j*.5,-5.74,3.08,.5,.1,.3,c)
  for x in [-3.9,3.9]:post(x,-5.5,3.3,tint)
  board=sign(p,0,-4.52,4.55,7.45)
  extras.append(('xe-so-que',p,-2.65,-5.98,1.25,1.95))
  if i>=8:extras.append(('ban-ghe-quan-coc',p,1.65,-5,0,2.4))
 m=bpy.data.meshes.new(p['key']);m.from_pydata(V,[],F)
 for c in dict.fromkeys(C):
  mat=bpy.data.materials.get(c) or bpy.data.materials.new(c);mat.diffuse_color=rgb(c);m.materials.append(mat)
 m.polygons.foreach_set('material_index',[m.materials.find(c) for c in C]);m.update()
 o=obj(p['name'],m,poi);board.parent=o
 bpy.ops.object.select_all(action='DESELECT');o.select_set(True);board.select_set(True)
 export(R/'mo-hinh/cu-lao'/(['cong-cong','cho','the-thao','van-hoa'][i] if i<4 else 'cua-hang')/(p['key']+'.glb'))
 move(o,p);o['pin']=p['id']
cache={}
def asset(k):
 if k not in cache:
  path=next((R/'mo-hinh-xa').rglob(k+'.glb'))
  bpy.ops.object.select_all(action='DESELECT')
  bpy.ops.import_scene.gltf(filepath=str(path))
  objs=list(bpy.context.selected_objects);o=next(a for a in objs if a.type=='MESH')
  assert len(objs)==1,k
  m=o.data;m.transform(o.matrix_world)
  lo=[min(v.co[j] for v in m.vertices) for j in range(3)];hi=[max(v.co[j] for v in m.vertices) for j in range(3)]
  m.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])))
  cache[k]=m,[b-a for a,b in zip(lo,hi)]
  bpy.data.objects.remove(o,do_unlink=True)
 return cache[k]
for k,p,x,y,a,size in extras:
 m,(w,h,z)=asset(k);o=obj(k,m,props);move(o,p,x,y,.04,a);o.scale=(size/max(w,h,z),)*3
for k,x,y,a in D['assets']:
 if not k.startswith('nha') and any(abs((x-p['X'])*cos(p['a'])+(y-p['Y'])*sin(p['a']))<p['w']*.34 and -p['h']/2-8<-(x-p['X'])*sin(p['a'])+(y-p['Y'])*cos(p['a'])<-p['h']/2 for p in D['pins']):continue
 m,(w,h,z)=asset(k);home=k.startswith('nha');pole=k=='cot-dien'
 o=obj(k,m,houses if home else props if pole else trees)
 scale=min(9.3/w,11.9/h,10/z)*random.uniform(.85,1) if home else (7.3 if pole else random.uniform(4,9))/z
 o.scale=(scale,)*3;o.location=(x,y,-.12);o.rotation_euler.z=a
 if home:
  pad=obj('Sân',bpy.data.meshes.get('CL_nen') or bpy.data.meshes.new('CL_nen'),houses)
  if not pad.data.vertices:
   pad.data.from_pydata([(-4.8,-6.8,0),(4.8,-6.8,0),(4.8,6.8,0),(-4.8,6.8,0)],[],[(0,1,2,3)])
   ma=bpy.data.materials.new('Đất sân');ma.diffuse_color=rgb('c6ad84');pad.data.materials.append(ma)
  pad.location=(x,y,-.11);pad.rotation_euler.z=a
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.update()
fields=col('11 • Cù Lao | Ruộng minh họa')
for x,y,a,w,h in D['fields']:
 m=bpy.data.meshes.new('Thửa ruộng');v=[];f=[]
 for j in range(5):
  t=-h/2+j*h/5
  v.extend([(-w/2,t,0),(w/2,t,0),(w/2,t+h/5-.5,0),(-w/2,t+h/5-.5,0)]);f.append(tuple(range(j*4,j*4+4)))
 m.from_pydata(v,[],f)
 for color in ['bcca58','88ae40','cfbe5c','a8c85b','75a55a']:
  mat=bpy.data.materials.get(color) or bpy.data.materials.new(color);mat.diffuse_color=rgb(color);m.materials.append(mat)
 base=random.randrange(5)
 for face in m.polygons:face.material_index=random.choice([base,base,random.randrange(5)])
 o=obj('Ruộng',m,fields);o.location=(x,y,-.095);o.rotation_euler.z=a
bpy.context.view_layer.update()
exec(Path(__file__).with_name("details.py").read_text("utf-8-sig"))
bpy.context.view_layer.update()
print('EXPORT FULL',len(sc.objects),flush=True)
export(out/'Binh-Son-Cu-Lao.glb',False)
sun=bpy.data.lights.new('Nắng','SUN');sun.energy=2.7;sun.angle=.15
obj('Nắng',sun,cams).rotation_euler=(.55,-.5,-.5)
sc.world=bpy.data.worlds.new('Trời');sc.world.color=(.56,.7,.85)
for i,p in enumerate(D['pins']):
 cam=obj('Xem • '+p['name'],bpy.data.cameras.new(p['key']),cams);cam.data.lens=40;cam.data.clip_end=6000
 s=max(p['w'],p['h']);move(cam,p,s*.32,-s*1.23,s*.48+2)
 cam.rotation_euler=(Vector((p['X'],p['Y'],2))-cam.location).to_track_quat('-Z','Y').to_euler()
 if i in [1,3]:
  move(cam,p,s*.09,-s*1.28,10 if i==1 else 4.3)
  cam.rotation_euler=(Vector((p['X'],p['Y'],1.6))-cam.location).to_track_quat('-Z','Y').to_euler()
 if i==1:sc.camera=cam
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   sp=a.spaces.active;sp.clip_end=70000;sp.clip_start=.15;sp.overlay.show_overlays=False
   sp.region_3d.view_location=(0,0,1);sp.region_3d.view_distance=84;sp.region_3d.view_rotation=Quaternion((1,0,0),.94)
   sp.shading.type='SOLID';sp.shading.color_type='TEXTURE'
sc['status']='Cù Lao • Bản dựng thử, công trình minh họa'
sc.render.engine='CYCLES';sc.cycles.samples=7;sc.cycles.max_bounces=2;sc.cycles.use_denoising=True
sc.render.resolution_x=1120;sc.render.resolution_y=680;sc.render.resolution_percentage=100
sc.view_settings.exposure=.55
sc.view_settings.view_transform='AgX'
sc.render.filepath=str(out/'cho.png')
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Binh-Son-Cu-Lao.blend'),compress=True)
bpy.ops.render.render(write_still=True)



sc.camera=next(o for o in cams.objects if o.type=='CAMERA' and o.data.name=='lang')
sc.render.filepath=str(out/'lang.png')
bpy.ops.render.render(write_still=True)
