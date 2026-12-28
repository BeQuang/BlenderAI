from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,re,json
root=Path('anh-chup/viet-nam-26')
imgs=sorted(p for p in root.glob('*/*.png') if re.search(sys.argv[1],p.as_posix()) and not p.stem.endswith(('-xa','bench')))
w=192 if len(sys.argv)<3 else int(sys.argv[2])
h=int(w*.8)
n=5
im=Image.new('RGB',(n*w,((len(imgs)+n-1)//n)*(h+20)),'white')
draw=ImageDraw.Draw(im)
for i,p in enumerate(imgs):
 x,y=i%n*w,i//n*(h+20)
 im.paste(Image.open(p).resize((w,h),Image.Resampling.LANCZOS),(x,y))
 draw.text((x+6,y+h+2),p.stem,fill='#132e39',font=ImageFont.truetype('arial.ttf',13))
im.save(root/'kiem-tra.jpg',quality=91)
