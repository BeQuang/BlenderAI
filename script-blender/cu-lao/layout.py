from pathlib import Path
import json,math,random
from shapely import Polygon,Point,LineString,box,union_all,prepare
from shapely.affinity import rotate,translate
import resvg_py
R=Path(__file__).resolve().parents[2]
out=next((R/'hinh-2d').glob('*/game/binh-son.json')).parent/'cu-lao'
out.mkdir(exist_ok=True)
d=json.loads((out.parent/'binh-son.json').read_bytes())
pins=[p for p in d['pins'] if p['id'].startswith('1.')]
names='truong cho san lang gio-long mai-ngoi gio-coi ben-chu san-gach xuong-con'.split()
signs=[
('864121','<path d="M20 80h120M30 68h100L80 27zM45 88v42m35-42v42m35-42v42M20 134h120"/>'),
('a63826','<path d="M18 75l18-40h88l18 40zM28 85v44h104V85M60 130V95h40v35"/>'),
('12694c','<circle cx="80" cy="80" r="58"/><path d="M80 47l32 23-12 37H60L48 70z"/>'),
('812d21','<path d="M16 83Q80 68 80 29Q80 68 144 83M30 90h100M47 95v36m66-36v36M25 136h110"/>'),
('09686e','<path d="M20 66h72c44 0 36-53 6-34M30 88h94q30 0 12 24M45 109h38q30 0 7 24"/>'),
('87304b','<path d="M18 72L80 26l62 46M45 55l63 56m7-56l-63 56"/><circle cx="43" cy="120" r="15"/><circle cx="117" cy="120" r="15"/>'),
('a84d10','<path d="M18 63h124l-22 66H40zM45 60q35-80 70 0M62 76l7 40m29-40l-7 40M36 95h87"/>'),
('274b79','<path d="M80 128Q50 101 18 105V39q40 0 62 24 22-24 62-24v66q-32-4-62 23V63M24 127q25 0 38 10"/>'),
('ae3624','<path d="M21 83h118q-11 49-59 49T21 83M50 63q-16-16 0-32m30 32q-16-16 0-38m30 38q-16-16 0-32M55 140h50"/>'),
('095781','<path d="M15 78q65 21 130 0l-30 36H45zM80 75V20l39 45H80M20 135q15-12 30 0t30 0 30 0 30 0"/>')]
for i,(p,(color,icon)) in enumerate(zip(pins,signs)):
 folder=R/'thuong-hieu/cu-lao'/names[i] if i>=4 else out/'bien-cong-cong'
 folder.mkdir(parents=True,exist_ok=True)
 title='L\u0102NG V\u1ea0N M\u1ef8 T\u00c2N' if i==3 else p['name'].upper()
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="200" viewBox="0 0 1024 200">
 <rect width="1024" height="200" fill="#{color}"/><rect x="7" y="7" width="1010" height="186" fill="none" stroke="#ffd98d" stroke-width="4"/>
 <g transform="translate(25 18)" stroke="#ffe09a" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" fill="none">{icon}</g>
 <text x="597" y="127" font-family="Arial" font-weight="bold" font-size="{min(88,1120//len(title))}" text-anchor="middle" fill="#fff8e5">{title}</text></svg>'''
 (folder/(names[i]+'.svg')).write_text(svg,encoding='utf8')
 img=folder/(names[i]+'.png')
 img.write_bytes(resvg_py.svg_to_bytes(svg_string=svg))
 p.update(sign=img.relative_to(R).as_posix(),key=names[i])
area=box(-660,-620,530,420)
def layer(k):return union_all([Polygon(a,b).intersection(area) for a,*b in d[k] if Polygon(a).intersects(area)])
land=layer('land').difference(layer('water'))
roads=[(LineString(r['p']),r['w']) for r in d['roads'] if LineString(r['p']).intersects(area)]
street=union_all([l.buffer(w/2+.45) for l,w in roads])
free=land.difference(street)
prepare(free)
lots=[];instances=[];random.seed(41)
def lot(x,y,a,w,h):
 g=translate(rotate(box(-w/2,-h/2,w/2,h/2),a,origin=(0,0),use_radians=True),x,y)
 if not free.contains(g) or any(g.intersects(t) for t in lots):return False
 lots.append(g);return True
def along(l,t):
 p=l.interpolate(t);u=l.interpolate(max(0,t-1));v=l.interpolate(t+1)
 return p.x,p.y,math.atan2(v.y-u.y,v.x-u.x)
for i,p in enumerate(pins):
 w,h=[(52,38),(32,26),(54,87),(21,22) ][i] if i<4 else (10,14)
 pt=Point(p['x'],p['y']);opts=[]
 for l,rw in roads:
  if l.distance(pt)>140:continue
  for step in range(-80,81,4):
   t=l.project(pt)+step
   if not 0<=t<l.length:continue
   x,y,a=along(l,t)
   for side in [0,math.pi]:
    b=a+side
    for ex in [2,6,14,26]:
     f=h/2+rw/2+ex;X=x-f*math.sin(b);Y=y+f*math.cos(b)
     opts.append((math.hypot(X-pt.x,Y-pt.y)+ex*.6,X,Y,b))
 for _,x,y,a in sorted(opts):
  if lot(x,y,a,w,h):break
 else:raise ValueError(p)
 p.update(X=x,Y=y,a=a,w=w,h=h)
 print(p['key'],round(x),round(y),round(math.degrees(a)),round(math.hypot(x-pt.x,y-pt.y)),flush=True)
for l,rw in roads:
 if rw<3:continue
 for side in [0,math.pi]:
  t=6
  while t<l.length:
   x,y,a=along(l,t);t+=random.uniform(11,18);a+=side
   if not area.contains(Point(x,y)):continue
   f=rw/2+random.uniform(8,11);X=x-f*math.sin(a);Y=y+f*math.cos(a)
   if random.random()<.74 and lot(X,Y,a,10,14):
    instances.append([random.choice(['nha-cap-bon-ngoi','nha-ong-mai','nha-ong-tret','nha-ong-lau','nha-ba-gian','nha-cap-bon']),X,Y,a])
   if random.random()<.48:
    X=x-(rw/2+1.2)*math.sin(a);Y=y+(rw/2+1.2)*math.cos(a)
    if lot(X,Y,a,1,1):instances.append(['cot-dien' if random.random()<.22 else 'dua-nhe',X,Y,a])
fields=[]
rng=random.Random(44)
for j in range(420):
 x=rng.uniform(-580,450);y=rng.uniform(-540,350);a=rng.choice([-.28,.12,.35])
 w,h=rng.choice([(56,44),(65,80),(38,40)])
 if lot(x,y,a,w,h):fields.append([x,y,a,w,h])
for j in range(1350):
 x=random.uniform(-640,510);y=random.uniform(-610,400)
 if lot(x,y,0,4,4):instances.append([random.choice(['cay-nhe-1','cay-nhe-2','dua-nhe','tre-nhe','cay-2']),x,y,random.random()*6.28])
print(len(instances))
(out/'bo-tri.json').write_text(json.dumps(dict(pins=pins,assets=instances,fields=fields),ensure_ascii=False,indent=1),encoding='utf8')

