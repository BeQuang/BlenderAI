from pathlib import Path
import bpy
from mathutils.bvhtree import BVHTree
from math import radians
from mathutils import Matrix
bpy.ops.import_scene.gltf(filepath=str(Path('mo-hinh/viet-nam-26/noi-that/quat-ban-sen-ngoc.glb').resolve()))
head=bpy.data.objects['FanHead']
rotor=next(c for c in head.children if c.type=='MESH')
def tree(o):
    return BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[list(f.vertices) for f in o.data.polygons])
fixed=tree(head)
start=rotor.matrix_world.copy()
print(start)
for angle in range(120):
    rotor.matrix_world=Matrix.Translation(start.translation)@Matrix.Rotation(radians(angle),4,'Y')@Matrix.Translation(-start.translation)@start
    bpy.context.view_layer.update()
    hits=fixed.overlap(tree(rotor))
    if hits:raise ValueError((angle,len(hits)))
print('120 blade angles OK')
