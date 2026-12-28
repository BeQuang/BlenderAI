from pathlib import Path
import base64, gzip, json, tempfile, zipfile, sys
root=Path(__file__).resolve().parents[1]
viewer=Path('trang-xem/tham-quan')
def read(name):
    return (root/viewer/name).read_text('utf-8-sig').split('=',1)[1].strip().rstrip(';')
rows=json.loads(read('list.js'))
extras={a['key']:a for a in json.loads(read('bep.js'))}
assert len(rows)==len({a['key'] for a in rows})==38 and len(extras)==3
files={viewer/f for f in ['index.html','LICENSE','tour.js','list.js','bep.js','lamps.js','kitchen-props.js']}
def add_asset(path,blob,far=False):
    glb=Path('mo-hinh')/path
    assert blob[:4]==b'glTF' and blob==(root/glb).read_bytes(),path
    files.update([glb,glb.with_suffix('.json'),Path('file-blender')/path.with_suffix('.blend')])
    if far: files.add(Path('mo-hinh-xa')/path)
for row in rows:
    key=row['key']
    kitchen=key in extras
    js='data/'+('bep-' if kitchen else '')+key.split('/')[1]+'.js'
    files.add(viewer/js)
    add_asset(Path('tham-quan-bep' if kitchen else 'tham-quan')/(key+'.glb'),gzip.decompress(base64.b64decode(read(js).strip("'"))))
props={'lute':'vat-pham/dan-nguyet-kham-sen','pencilCase':'vat-pham/hop-but-tre-hoa-mai','notebook':'vat-pham/so-tay-sen-hong','study':'den/den-hoc-sen-ngoc','deskFan':'noi-that/quat-ban-sen-ngoc','spoonRest':'vat-pham/gac-muong-sen-ngoc','pickle':'vat-pham/hu-toi-ot-ngam','board':'vat-pham/thot-go-dao-chanh','basket':'vat-pham/gio-di-cho','greens':'mon-an/rau-cu-cho-sang','flask':'vat-pham/binh-thuy-boc-may','oil':'den/den-dau-hot-vit','woven':'vat-pham/quat-nan-tre','tray':'vat-pham/khay-tra-sen-lam','soundbar':'noi-that/loa-thanh-vo-go','clock':'noi-that/dong-ho-son-mai','bin':'vat-pham/thung-khan-de-ban','tissue':'vat-pham/hop-khan-son-mai-sen','sticks':'vat-pham/dua-tre-gac-men-ngoc','breakfast':'mon-an/banh-cuon-cha-lua','phin':'do-uong/phin','cup':'vat-pham/tach-tra-hoa-mai','kettle':'vat-pham/am-men-hoa-mai','rack':'noi-that/gia-up-chen','bowl':'vat-pham/chen-men-lam-va-com','cooker':'noi-that/noi-com','lua-cam':'den/lua-cam','chao-kem':'den/chao-kem','torch':'vat-pham/den-pin-bo-tui','remote':'vat-pham/dieu-khien-tv','fan':'noi-that/quat-dao-gio','filter':'noi-that/may-loc-nuoc-de-ban','water':'do-uong/chai-nuoc','bedside':'den/tu-keo-gom-ngoc'}
for key,data in json.loads(read('lamps.js')).items():
    add_asset(Path('viet-nam-26')/(props[key]+'.glb'),base64.b64decode(data),True)
for key,data in json.loads(read('kitchen-props.js')).items():
    add_asset(Path('tham-quan-bep' if key in ('board','deskFan','study') else 'viet-nam-26')/(props[key]+'.glb'),gzip.decompress(base64.b64decode(data)),True)
sink=Path('viet-nam-26/noi-that/chau-am-inox.glb')
add_asset(sink,(root/'mo-hinh'/sink).read_bytes(),True)
assert all((root/p).stat().st_size for p in files)
dest=root/'Tham-quan-38-tuong-tac.zip'
with tempfile.TemporaryDirectory(dir=root/'.tour-tools') as tmp:
    stage=Path(tmp)/dest.name
    with zipfile.ZipFile(stage,'w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
        for p in sorted(files):z.write(root/p,p.as_posix())
        z.write(root/'.tour-tools/guide.txt','HUONG-DAN.txt')
        z.writestr('MO-THAM-QUAN.html','<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=trang-xem/tham-quan/index.html"><a href="trang-xem/tham-quan/index.html">Mở tham quan 3D</a>')
    with zipfile.ZipFile(stage) as z:
        assert z.testzip() is None
        print(len(z.namelist()),stage.stat().st_size)
        if '--test' in sys.argv:
            import subprocess
            z.extractall(tmp)
            subprocess.run(['node','.tour-tools/offline.cjs',tmp],cwd=root,check=True)
    stage.replace(dest)

