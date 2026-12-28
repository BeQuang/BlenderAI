from pathlib import Path as P
import json,unicodedata,re,csv
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from functools import lru_cache
import resvg_py
from PIL import Image
from xml.sax.saxutils import escape
o=P(__file__).resolve().parent
r=o.parent
def slug(s):
 return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',s.lower().replace('đ','d')).encode('ascii','ignore').decode()).strip('-')
def read(p):return json.loads(p.read_text('utf8'))
# Nửa dưới của biểu tượng, theo thứ tự ngành trong ten.txt
bases="""M3 43L44 59V69L12 57ZM97 43L56 59V69L88 57ZM19 67L50 79L81 67L50 94Z
M6 55H94L87 79H74V89H62V79H38V89H26V79H13ZM16 61L20 69H36L32 61ZM84 61H68L64 69H80Z
M22 50A21 21 0 1 0 22 92A21 21 0 1 0 22 50M22 60A11 11 0 1 0 22 82A11 11 0 1 0 22 60M78 50A21 21 0 1 0 78 92A21 21 0 1 0 78 50M78 60A11 11 0 1 0 78 82A11 11 0 1 0 78 60
M4 52H67L56 64H4ZM16 71H48L37 83H16ZM78 51L97 69L78 88H49L68 69L60 69Z
M9 51H71V54H92Q98 79 66 80Q62 86 55 86H26Q9 78 9 51M71 62L69 72Q82 71 83 62ZM8 90H82L72 96H19Z
M15 49H85V58H15ZM22 63H78L71 94H29ZM32 74A5 5 0 1 0 42 74A5 5 0 1 0 32 74M46 84A5 5 0 1 0 56 84A5 5 0 1 0 46 84M59 72A5 5 0 1 0 69 72A5 5 0 1 0 59 72
M9 62Q11 49 26 49H74Q89 49 91 62ZM7 67H42L57 76L70 67H93V75H7ZM10 81H90Q87 93 74 93H26Q13 93 10 81
M5 52H95Q88 83 50 83T5 52M28 87H72V94H28Z
M8 50H92L74 68L67 62V94H33V62L26 68ZM39 55Q50 76 61 55Z
M7 50H93L81 87H19ZM25 59L30 77H38L35 59ZM45 59V77H55V59ZM65 59L62 77H70L75 59Z
M7 48H93V57H7ZM14 62H36V92H14ZM43 62H57V92H43ZM64 62H86V92H64Z
M8 53Q7 87 47 91L47 74Q38 53 8 53ZM53 91Q92 89 92 53Q60 53 53 74Z
M7 51Q31 48 50 63Q69 48 93 51V83Q69 80 50 94Q31 80 7 83Z
M5 54H30L40 67L52 48L69 72L77 58H95L65 90L52 67L41 87Z
M4 50H96L78 75H22ZM9 79Q26 73 47 81T92 79Q79 96 53 91T9 90Z
M12 49H33L27 61L37 71L49 63V82L39 91L9 62ZM61 50H91V61H61ZM61 68H82V79H61Z
M6 52Q24 44 49 54T94 52Q88 68 58 66T6 52M15 69Q29 65 49 72T86 70Q75 90 51 83T15 69
M13 86Q3 50 28 50H72Q97 50 87 86ZM27 57L35 73H44L36 57ZM51 57L59 73H68L60 57Z
M4 70Q32 37 69 64L93 50V89L69 76Q34 103 4 70M22 68A5 5 0 1 0 32 68A5 5 0 1 0 22 68
M12 49H24V66H76V49H88V78H81V92H70V78H30V92H19V78H12ZM31 49H69V60H31Z
M4 50H44V92L4 75ZM56 50H96V75L56 92ZM65 57V64L85 60V54Z
M5 50H95V91H5ZM39 57V84L66 71ZM12 56H20V64H12ZM12 76H20V84H12ZM80 56H88V64H80ZM80 76H88V84H80Z
M4 50H96V62Q85 79 73 62Q62 79 50 62Q38 79 27 62Q15 79 4 62ZM14 75H25V84H75V75H86V93H14Z
M12 50L36 63A17 17 0 1 1 19 67ZM22 78A7 7 0 1 0 36 78A7 7 0 1 0 22 78M88 50L64 63A17 17 0 1 0 81 67ZM64 78A7 7 0 1 0 78 78A7 7 0 1 0 64 78
M8 49L45 60V92L8 81ZM55 60L92 49V81L55 92Z
M17 50H83V79H56V85H72V93H28V85H44V79H17ZM26 58V71H74V58Z
M9 51H53L43 65H68L37 95L43 74H9ZM74 51H91V91H62L74 78Z
M7 49H18V70H92V92H82V82H18V92H7ZM25 64V53H42V64ZM48 64V51H75Q90 51 90 64Z""".splitlines()
marks="""M22 41L39 9L51 28L63 5L81 41Z
M50 3A20 20 0 1 0 50 43A20 20 0 1 0 50 3M50 13A10 10 0 1 0 50 33A10 10 0 1 0 50 13
M48 42Q19 43 17 11Q49 11 48 42M53 42Q53 10 83 4Q83 42 53 42
M50 1L58 16L77 18L61 29L66 45L50 36L34 45L39 29L23 18L42 16Z
M20 40L62 4H81L40 40ZM54 40L82 16V40Z
M20 42A30 30 0 0 1 80 42H70A20 20 0 0 0 30 42ZM37 42A13 13 0 0 1 63 42Z
M49 43L15 12L42 18L50 29L58 18L85 12Z
M50 3L79 23L50 44L21 23ZM50 14L38 23L50 33L62 23Z
M24 41V19H36V41ZM44 41V5H56V41ZM64 41V13H76V41Z
M50 43C-8 12 38 -8 50 14C62 -8 108 12 50 43
M19 40L13 12L37 24L50 4L63 24L87 12L81 40Z
M26 39Q4 23 30 16Q46 -10 62 14Q93 11 78 39Z
M19 39Q38 3 79 7Q74 46 40 41L62 20Z
M17 38L50 6L83 38H67L50 22L33 38Z
M20 21Q32 2 53 13T82 10Q76 32 51 23T20 21M20 41Q32 22 53 33T82 30Q76 52 51 43T20 41
M50 2Q75 27 50 43Q25 27 50 2M28 41Q13 40 12 20Q30 22 34 41ZM72 41Q87 40 88 20Q70 22 66 41Z
M53 4A21 21 0 1 0 73 33Q47 35 53 4M67 5L71 12L79 16L71 20L67 27L63 20L55 16L63 12Z
M16 41V22L43 5V41ZM51 41V12L81 28V41Z
M26 6H43L50 28L57 6H74L58 42H42Z
M24 38Q9 4 44 12L49 28L56 12Q91 4 76 38L50 43Z""".splitlines()
colors="""153e44 fbf2d3 f2a54b
f5ded1 72273d b65626
ffe183 252047 b94526
293967 fff2db 65d3cf
ebf4d4 23553b bd572c
7a2630 ffebc8 f8ae67
f9f1dc 164f6e 27857d
342138 fde7c8 e999bc
145961 f4f9ee ffb086
f4e7fd 49316a a84c64
242525 e5c589 f5f0df
f9f0e5 583829 a85034
174383 f3f5f4 ffba36
ffd3b8 512a27 9b462b
f8f6dc 394d22 957116
463d74 fdeed0 f49789
ebf4ff 1c3962 c14737
113129 e6f2be dfb060
ffa846 3b221e 773521
f8e6ec 77254d 53589c""".splitlines()
fonts=[TTFont('C:/Windows/Fonts/'+x+'.ttf') for x in ('seguibl','cambriab','segoeuib','arialbd','timesbd')]
@lru_cache(None)
def outline(s,k):
 f=fonts[k];g=f.getGlyphSet();p=SVGPathPen(g);b=BoundsPen(g);x=0
 for c in s:
  glyph=g[f.getBestCmap()[ord(c)]]
  for pen in [p,b]:glyph.draw(TransformPen(pen,(1,0,0,-1,x,0)))
  x+=glyph.width+(120 if k==2 else 0)
 return p.getCommands(),b.bounds
def label(s,k,x,y,w,h,col,center=False):
 path,(l,t,u,v)=outline(s,k);z=min(w/(u-l),h/(v-t))
 dx=x-l*z+((w-(u-l)*z)/2 if center else 0);dy=y-t*z+(h-(v-t)*z)/2
 return f'<path transform="translate({dx:.3f} {dy:.3f}) scale({z:.7f})" fill="#{col}" d="{path}"/>'
def make(d,j,i,name,kind):
 d.mkdir(parents=True,exist_ok=True)
 bg,a,b=colors[(i*7+j*3)%20].split()
 k=(0,1,3,4)[(i+j)%4]
 word=name.upper() if (i+j)%3==1 else name
 def icon(x,y,t,mono=False):
  top=marks[(i+j*7)%20]
  style=(i+3*j)%8
  accent=a if mono else b
  art=f'<path d="{bases[j]}" fill="#{a}"/><path d="{top}" fill="#{accent}"/>'
  if style in (1,4,6):
   border={1:'<circle cx="50" cy="50" r="46"/>',4:'<rect x="5" y="5" width="90" height="90" rx="19"/>',6:'<path d="M50 4L92 19V51Q92 82 50 96Q8 82 8 51V19Z"/>'}[style]
   art=f'<g fill="none" stroke="#{a}" stroke-width="5">{border}</g><g transform="translate(18 16) scale(.64)">{art}</g>'
  elif style in (2,7):
   initials=''.join(z[0] for z in word.upper().split()[:2])
   art=label(initials,k,7,4,86,42,a,True)+f'<path d="{bases[j]}" fill="#{accent}"/>'
  elif style==5:
   art=f'<g transform="translate(-15 12) scale(1.3)"><path d="{top}" fill="#{accent}"/></g>'+label(''.join(z[0] for z in word.upper().split()[:3]),0,6,70,88,24,a,True)
  return f'<g transform="translate({x} {y}) scale({t})" fill-rule="evenodd">{art}</g>'
 def export(key,w,h,body,back=False):
  rect=f'<rect width="{w}" height="{h}" fill="#{bg}"/>' if back else ''
  svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><title>{escape(name)}</title>{rect}{body}</svg>'
  (d/(key+'.svg')).write_text(svg,'utf8')
  (d/(key+'.png')).write_bytes(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True))
 export('logo-mau',256,256,icon(8,8,2.4))
 export('logo-mot-mau',256,256,icon(8,8,2.4,True))
 export('huy-hieu',256,256,f'<circle cx="128" cy="128" r="126" fill="#{bg}"/>'+icon(36,36,1.84))
 export('bien-vuong',512,512,icon(105,34,3.02)+label(word,k,24,364,464,93,a,True),True)
 body=icon(29,27,2.02)+label(word,k,269,37,715,112,a)+label(kind.upper(),2,273,173,705,39,a)
 export('bien-ngang',1024,256,body,True)
 export('dan-ngang',1024,256,body)
 return dict(nen='#'+bg,chinh='#'+a,nhan='#'+b)
lines=[l.split('|') for l in (o/'ten.txt').read_text('utf-8-sig').splitlines()]
old=read(r/'danh-sach.json');extra=read(r/'bo-sung-01/danh-sach.json')
assert len(lines)==len(bases)==28
items=[]
for j,(code,kind,words) in enumerate(lines):
 batch=[]
 def add(name,parent,src,color,glb='',place='',stem='bien-ngang'):
  batch.append(dict(loai=code,nganh=kind,ten=name,ma=parent.name,nguon=src,mau=color,tep=(parent/stem).relative_to(r).as_posix(),glb=glb,vi_tri=place))
 for x in old:
  if x['loai']==code:
   add(x['ten'],r/code/x['ma'],'Kho gốc',x['mau'],f"mo-hinh/thuong-hieu/{code}/{x['ma']}.glb",x['mat_hang'])
 if 10<=j<22:
  x=extra[j-10];add(x['ten'],r/'bo-sung-01'/x['ma'],'Bổ sung 01',x['mau'],'',x['vi_tri'])
 if 22<=j<25:
  name=['Gió Lộng','Mái Ngói','Bến Chữ'][j-22];key=slug(name)
  d=r/'cu-lao'/key
  add(name,d,'Cù Lao',{},f'mo-hinh/cu-lao/cua-hang/{key}.glb','Biển tiệm',key)
 for i,name in enumerate(words.split(',')):
  d=o/code/slug(name)
  if (i+3*j)%8 in (0,3) and (d/'logo-mau.png').exists():
   bg,a,b=colors[(i*7+j*3)%20].split()
   col=dict(nen='#'+bg,chinh='#'+a,nhan='#'+b)
  else:col=make(d,j,i,name,kind)
  add(name,d,'Dự trữ',col)
 assert len(batch)==20
 sheet=Image.new('RGB',(1240,1650),'#eae9e4')
 for i,x in enumerate(batch):
  with Image.open(r/(x['tep']+'.png')) as im:
   im.thumbnail((596,149),Image.Resampling.LANCZOS)
   sheet.paste(im,(16+i%2*612,15+i//2*164+(149-im.height)//2))
 sheet.save(o/code/'bang-mau.png')
 items.extend(batch)
 print(code,flush=True)
assert len(set(slug(x['ten']) for x in items))==len(set(x['ma'] for x in items))==560
(o/'danh-muc.json').write_text(json.dumps(items,ensure_ascii=False,indent=1),'utf8')
with (o/'danh-muc.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Loại','Thương hiệu','Mã','Nguồn','Biển PNG tính từ thuong-hieu','GLB sẵn có','Gợi ý từ kho cũ'])
 for x in items:w.writerow([x['nganh'],x['ten'],x['ma'],x['nguon'],x['tep']+'.png',x['glb'],x['vi_tri']])

from pathlib import Path as P
o=P('thuong-hieu/du-tru')
(o/'index.html').write_text((o/'mau.html.txt').read_text('utf-8-sig').replace('__DATA__',(o/'danh-muc.json').read_text('utf8')),'utf8')
