"""Approximate scenery in local metres. Keep road centrelines and POIs intact."""
from pathlib import Path
import json,math,random
from shapely import Point,Polygon,LineString,box,union_all,get_parts,prepare
from shapely.affinity import rotate,translate
out=next(Path(__file__).resolve().parents[2].glob('hinh-2d/*/game/cu-lao'))
D=json.loads((out/'bo-tri.json').read_bytes())
geo=json.loads((out.parent/'binh-son.json').read_bytes())
area=box(-675,-637,548,435)
def layer(key):
 return union_all([Polygon(a,b).intersection(area) for a,*b in geo[key] if Polygon(a).intersects(area)])
water=layer('water')
land=layer('land')-water
roads=[(LineString(r['p']),r['w']) for r in geo['roads'] if LineString(r['p']).intersects(area)]
street=union_all([l.buffer(w/2+.28) for l,w in roads])
def rect(x,y,a,w,h):
 return translate(rotate(box(-w/2,-h/2,w/2,h/2),a,use_radians=True),x,y)
lots=[rect(p['X'],p['Y'],p['a'],p['w'],p['h']) for p in D['pins']]
bank=water.boundary
def shore(y):
 return min(p.x for p in get_parts(bank.intersection(LineString([(260,y),(550,y)]))) if p.geom_type=='Point')
Y=-151
X=shore(Y)
a=-math.atan2(shore(Y+4)-shore(Y-4),8)-math.pi/2
D['dock']=dict(name='Bến Cù Lao',key='ben',X=X-1,Y=Y,x=X-1,y=Y,a=a,w=24,h=6)
lots.append(rect(X-5,Y,a,20,12))
random.seed(124)
# Fish ponds with narrow shared embankments, plus the tidal inlet.
ponds=[]
inlet=LineString([(175,-215),(221,-228),(289,-265),(337,-279),(433,-283)]).buffer(17)
mask=land-street.buffer(1)-union_all(lots).buffer(2)
def pond(g,minimum):
 for t in get_parts(g.intersection(mask)):
  if t.area>minimum and t.geom_type=='Polygon' and not t.interiors:
   ponds.append(t.simplify(.45))
pond(inlet,250)
belt=Polygon([(-140,-640),(-140,-525),(-8,-473),(140,-253),(396,-325),(345,-640)])-inlet.buffer(5)
for i in range(-6,6):
 for j in range(-5,5):
  x=124+56*i*.95+46*j*.31;y=-468-56*i*.31+46*j*.95
  pond(rect(x,y,-.316,52,42).buffer(-3).buffer(3,quad_segs=2)&belt,450)
for x in range(352,540,44):
 for y in range(253,440,39):pond(rect(x,y,-.19,40,35),440)
D['ponds']=[list(t.exterior.coords) for t in ponds]
free=mask-union_all(ponds).buffer(.6)
prepare(free)
from collections import defaultdict
grid=defaultdict(list)
def take(g):
 if not free.contains(g):return False
 x,y,u,v=g.bounds
 keys=[(i,j) for i in range(math.floor(x/20),math.floor(u/20)+1) for j in range(math.floor(y/20),math.floor(v/20)+1)]
 if any(g.intersects(t) for k in keys for t in grid[k]):return False
 for k in keys:grid[k].append(g)
 return True
assets=[];fields=[];wires=[];boats=[]
for l,w in roads:
 for side in [0,math.pi]:
  prev=None
  for t in range(5,int(l.length),10):
   p=l.interpolate(t);u=l.interpolate(t-1);v=l.interpolate(t+1)
   if not area.contains(p):continue
   a=math.atan2(v.y-u.y,v.x-u.x)+side
   def offset(d):return p.x-math.sin(a)*(w/2+d),p.y+math.cos(a)*(w/2+d)
   x,y=offset(random.uniform(7.9,9.7))
   dense=(-112<x<515 and -240<y<120 or -100<x<125 and -420<y<-155 or 65<x<380 and y>100 or -485<x<-195 and y<-20 or -490<x<0 and -590<y<-395)
   if random.random() < (.96 if dense else .075) and take(rect(x,y,a,9.9,13.9)):
    assets.append([random.choice(['nha-cap-bon','nha-ong-lau','nha-ong-tret','nha-ong-mai','nha-cap-bon-ngoi']),x,y,a])
   x,y=offset(1.8)
   if side==0 and t%30==5 and take(rect(x,y,a,.65,.65)):
    assets.append(['cot-dien',x,y,a])
    if prev and math.dist(prev,(x,y))<35:wires.append([prev,[x,y]])
    prev=[x,y]
   elif random.random()<.32 and take(rect(x,y,a,.85,.85)):assets.append(['dua-nhe',x,y,a])
# Densify the village interior, leaving a setback behind the frontage row.
for _ in range(2400):
 x=random.uniform(-535,475);y=random.uniform(-555,165)
 if not (-85<x<450 and -220<y<100 or -85<x<80 and -385<y<-220 or -480<x<-290 and y<-70):continue
 if not free.contains(Point(x,y)):continue
 l,w=min(roads,key=lambda r:r[0].distance(Point(x,y)))
 t=l.project(Point(x,y));u=l.interpolate(max(0,t-1));v=l.interpolate(t+1)
 a=math.atan2(v.y-u.y,v.x-u.x)
 if (y-u.y)*math.cos(a)-(x-u.x)*math.sin(a)<0:a+=math.pi
 if take(rect(x,y,a,10,14)):assets.append([random.choice(['nha-cap-bon','nha-ong-tret','nha-ong-mai']),x,y,a])
# Trees outside the walkable area break up the far bank skyline.
far=box(550,-600,825,230)
other=union_all([Polygon(a,b)&far for a,*b in geo['land'] if Polygon(a).intersects(far)])-union_all([Polygon(a,b)&far for a,*b in geo['water'] if Polygon(a).intersects(far)])
other=other-union_all([LineString(r['p']).buffer(2+r['w']/2) for r in geo['roads'] if LineString(r['p']).intersects(far)])
for _ in range(530):
 x=random.uniform(551,820);y=random.uniform(-590,210)
 if other.contains(Point(x,y)):assets.append([random.choice(['dua-nhe','cay-nhe-1','cay-nhe-2']),x,y,random.random()*6])
for _ in range(780):
 x=random.uniform(-650,-100);y=random.uniform(-590,404);a=random.choice([-.25,.17])
 w,h=random.choice([(63,51),(43,33),(76,66)])
 if take(rect(x,y,a,w,h)):fields.append([x,y,a,w,h])
for _ in range(1300):
 x=random.uniform(-650,520);y=random.uniform(-610,420)
 for j in range(random.randrange(2,7)):
  X=x+random.uniform(-9,9);Y=y+random.uniform(-9,9)
  if take(box(X-1.55,Y-1.55,X+1.55,Y+1.55)):
   assets.append([random.choice(['cay-nhe-1','cay-nhe-2','dua-nhe','tre-nhe','chuoi','cay-2']),X,Y,random.random()*6.28])
for y in range(-330,-47,11):
 x=shore(y)+random.uniform(13,18)
 if water.contains(rect(x,y,0,22,9)) and not street.intersects(rect(x,y,0,22,9)):
  boats.append([x,y,random.uniform(-.18,.28)])
D.update(assets=assets,fields=fields,wires=wires,boats=boats)
print(D['dock'],len(boats),len(assets),len(fields),len(ponds),len(wires))
(out/'bo-tri.json').write_text(json.dumps(D,ensure_ascii=False,indent=1),'utf8')

