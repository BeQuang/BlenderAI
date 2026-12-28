from pathlib import Path
from PIL import Image
import json
d=Path('chat-lieu/vn26')
d.mkdir(exist_ok=True)
avg={}
for p in Path('chat-lieu').glob('that-*-mau.jpg'):
 im=Image.open(p).convert('RGB')
 im.thumbnail((512,512))
 if p.name=='that-ngoi-mau.jpg':
  im=Image.merge('RGB',tuple(ch.point(lambda v:v*factor) for ch,factor in zip(im.split(),(.76,.435,.32))))
 im.save(d/p.name,quality=88)
 avg[p.name]='%02x%02x%02x'%im.resize((1,1)).getpixel((0,0))
(d/'mau.json').write_text(json.dumps(avg))
