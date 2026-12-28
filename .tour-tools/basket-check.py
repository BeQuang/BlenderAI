from pathlib import Path
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
def read(folder,name,dy):
    bpy.ops.import_scene.gltf(filepath=str(Path(folder+'/viet-nam-26/'+name+'.glb').resolve()))
    o=next(o for o in bpy.context.selected_objects if o.type=='MESH')
    m=o.data
    v=[o.matrix_world@p.co+Vector((0,0,dy)) for p in m.vertices]
    f=[list(p.vertices) for p in m.polygons]
    return BVHTree.FromPolygons(v,f),[sum((v[i] for i in face),Vector())/len(face) for face in f],[max(v[i].z for i in face) for face in f]
for d in ['mo-hinh','mo-hinh-xa']:
    a,pa,za=read(d,'mon-an/rau-cu-cho-sang',.228)
    b,pb,zb=read(d,'vat-pham/gio-di-cho',0)
    pairs=[(i,j) for i,j in a.overlap(b) if za[i]>.2281 and zb[j]>.2281]
    print('contacts',d,len(pairs),sorted(set(tuple(round(z*100) for z in pa[i]) for i,j in pairs))[:16])
