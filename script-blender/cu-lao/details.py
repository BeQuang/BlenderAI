# Executed inside build.py to share mesh and material helpers.
from mathutils.geometry import tessellate_polygon
river=col('12 • Bến cá và đầm nước')
def reset():
 global V,F,C
 V=[];F=[];C=[]
def finish(name,group):
 m=bpy.data.meshes.new(name);m.from_pydata(V,[],F)
 palette=list(dict.fromkeys(C))
 for c in palette:
  mat=bpy.data.materials.get(c) or bpy.data.materials.new(c)
  mat.diffuse_color=rgb(c);m.materials.append(mat)
 m.polygons.foreach_set('material_index',[palette.index(c) for c in C]);m.update()
 return obj(name,m,group)
def span(u,v,r,c):
 x,y,z=u;X,Y,Z=v;l=math.hypot(X-x,Y-y)
 B((x+X)/2,(y+Y)/2,(z+Z)/2,r,math.hypot(l,Z-z),r,c,math.atan2(y-Y,x-X)+pi/2,math.atan2(Z-z,l))
def ring(x,y,z,r,c):
 for j in range(14):
  t=pi*j/7
  B(x+r*cos(t),y+r*sin(t),z,.11,r*.46,.14,c,t)
def basket(x,y,z):
 for j in range(7):
  ring(x,y,z+.054+j*.094,.55+.38*(j/6)**.61,'86502d' if j in (0,5) else 'bc884c')
 B(x,y,z+.06,.92,.92,.105,'87552e')
 B(x,y,z+.48,.16,1.84,.07,'704427',.45)
random.seed(74)
reset()
for poly in D['ponds']:
 pts=[Vector((x,y,-.068)) for x,y in poly[:-1]]
 if sum(a.x*b.y-b.x*a.y for a,b in zip(pts,pts[1:]+pts[:1]))<0:pts.reverse()
 n=len(V);V.extend(pts);c=random.choice(['426b63','486e6a','3a625e','54756a'])
 for f in tessellate_polygon([pts]):F.append(tuple(n+i for i in f));C.append(c)
 for a,b in zip(pts,pts[1:]+pts[:1]):span(a,b,.39,'9d965e')
finish('Đầm • bờ nuôi thủy sản',river)
reset()
for (x,y),(X,Y) in D['wires']:
 for side in [-.24,.24]:
  def cable(t):return x+(X-x)*t+side,y+(Y-y)*t,6.56-3.2*t*(1-t)
  for j in range(6):span(cable(j/6),cable((j+1)/6),.034,'343337')
finish('Dây điện',props)
# Fishing vessels, tapered sheer, two-tone wheelhouse, drying racks, coracles.
for variant,tint in enumerate(['236c92','337f88','31547b','388497']):
 reset()
 for j in range(16):
  x=j-7.5;w=2.64-max(x-3,0)**1.5*.235-max(-x-5,0)*.21
  z=.92+max(x-3,0)**2*.038
  B(x,0,.18,1.01,1.78*w,1,'8e372b')
  B(x,0,z*.5+.35,1.015,2*w,z,tint)
  B(x,0,z+.38,1.02,2*w,.11,'e4ccb0')
  for s in [-1,1]:
   B(x,s*w,z+.29,1.03,.16,.25,'263741')
   B(x,s*w,z+.57,1.03,.15,.19,'cb4931')
 B(-3,0,2.48,4,4.3,2.27,'eadbc3')
 for s in [-1,1]:
  for x in [-4.35,-3,-1.65]:B(x,2.17*s,2.96,1.04,.08,.93,'244557')
  B(-3,2.23*s,2.19,4.1,.13,.33,tint)
  for x in [-6,-4,-2,0,2,4]:B(x,2.74*s,1.04,.66,.41,1.1,'273339')
 for y in [-1.4,0,1.4]:B(-.98,y,2.97,.1,1.22,.89,'294d5c')
 for y in [-1.35,0,1.35]:B(-5.03,y,2.96,.09,1.14,.86,'244557')
 for j in range(4):
  for s in [-1,1]:B(-6.6+j*.28,.84*s,1.83,.26,1.52,.89,'238589' if j%2 else '368893')
 B(-3,0,3.75,4.55,4.85,.24,tint)
 B(-3,0,5.6,.15,.15,4.3,'674230');B(-3,0,7.27,.09,1.55,.08,white)
 B(-3.58,0,7.38,1.07,.06,.62,'ce3329')
 for side in [-1,1]:
  span((-3,0,7.2),(5,side*1.95,2),.039,'57452c')
  span((-3,0,7.2),(-7,side*2,1.6),.043,'685531')
  for u in range(7):
   B(-7.3,.5*side+side*u*.26,1.06,.28,.22,1.02,'25485c' if u%2 else '142f42')
 if variant!=1:
  for x in [-6,-1,4]:
   for s in [-1,1]:
    B(x,2*s,2.65,.12,.12,2.84,'9f774e')
    span((x,s*2,1.6),(x,s*4.58,4.12),.095,'ad8659')
   B(x,0,4.1,.11,9.35,.14,'926444')
  for j in range(24):B(-6+j*.44,0,4.2+j%2*.035,.08+j%3*.013,9.3,.07,'c1a170')
  for y in [-4.5,-3.3,-1.4,1.4,3.3,4.5]:B(-1,y,4.28,10.6,.085,.09,'936640')
 else:
  for x in [0,2.3,4.6]:
   B(x,0,1.84,2.1,3.75,.8,'25776d')
   for y in [-1.6,-.5,.5,1.6]:B(x,y,2.28,2.08,.08,.09,'c0ae76')
 basket(-7,-3.95,.08)
 boat=finish('Tàu câu mực',river)
 for j,(x,y,a) in enumerate(D['boats'][variant::4]):
  o=obj('Tàu câu mực',boat.data,river) if j else boat
  o.location=(x,y,-.26);o.rotation_euler.z=a+(pi if j%3==1 else 0)
  scale=random.choice([.7,.85,1,1.04]);o.scale=(scale,scale*.88,scale)
  if scale<.8:o.location.z=-.17
reset()
for j in range(30):B(j-14.5,1,-.102,1,6,.24,'b7aa94')
for x in [-13,-9,9,13]:
 B(x,-1.65,.45,.32,.32,1.13,'756454')
 for j in range(3):
  B(x,1.6,.22+.46*j,1.32,.82,.44,['266f86','daa23f','457b67'][j])
  B(x,1.6,.438+.46*j,1.38,.88,.07,white)
 basket(x+1.4,-.45,.02)
move(finish('Bến cá • Cù Lao',river),D['dock'])
# Light-toned frontage walls, piers, metal gates and shaded yards.
for idx,c in enumerate(['e5d7b8','afcbc1','dbc297','d6d7cc']):
 reset()
 for s in [-1,1]:
  B(3.24*s,-6.52,.45,2.98,.17,1.08,c)
  for t in [1.85,4.64]:
   B(t*s,-6.52,.86,.29,.29,1.91,c);B(t*s,-6.52,1.83,.4,.4,.14,'776052')
  for j in range(11):B(s*(2.04+.23*j),-6.52,1.25,.044,.055,.66,'466361')
  B(3.25*s,-6.52,1.58,2.8,.08,.07,'466361')
 gate=finish('Tường sân',houses)
 for j,(k,x,y,a) in enumerate([r for r in D['assets'] if r[0].startswith('nha')][idx::4]):
  o=obj('Tường sân',gate.data,houses) if j else gate
  o.location=(x,y,0);o.rotation_euler.z=a


for p in D['pins']:
 reset()
 B(0,-p['h']/2-1,-.045,5.8,2.04,.082,'b6afa0')
 if p['key']=='cho':
  for x,c in [(-13,'b9583b'),(13,'317e8d')]:
   B(x,-7.5,1.4,.09,.09,2.8,'6a5342')
   for j in range(12):
    a=j*pi/6;n=len(V)
    V.extend([(x,-7.5,3.06),(x+1.97*cos(a),-7.5+1.97*sin(a),2.33),(x+1.97*cos(a+pi/6),-7.5+1.97*sin(a+pi/6),2.33)])
    F.append((n,n+1,n+2));C.append(c if j%2 else 'f0ddba')
   for j in [-1,1]:
    B(x+j*.66,-7.5,.32,1.1,1.3,.62,'a87c4b')
    for r in range(5):
     for t in range(6):B(x+j*.66-.4+r*.2,-8+t*.2,.7,.18,.19,.17,random.choice(['c5aa39','789947','d78c3a']),r+t)
 move(finish('Lối vào • '+p['key'],props),p)
