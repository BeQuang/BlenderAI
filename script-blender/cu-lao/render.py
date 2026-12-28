import bpy
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene
out=Path(bpy.data.filepath).parent
assert len([o for o in sc.objects if o.name.startswith('BS_')])==308
assert len([o for o in sc.objects if o.type=='CAMERA'])==10
sc.cycles.samples=4
for n,k in [('Gió Lộng','tiem'),('Tiểu học','truong'),('Chợ Cù Lao','tong-quan')]:
 cam=sc.camera=next(o for o in sc.objects if o.type=='CAMERA' and n in o.name)
 if k=='tong-quan':
  cam.data.type="ORTHO";cam.data.ortho_scale=1850
  cam.location=(-48,-620,1400)
  cam.rotation_euler=(Vector((-48,-100,0))-cam.location).to_track_quat('-Z','Y').to_euler()
  sc.render.resolution_x=1600;sc.render.resolution_y=1000
 sc.render.filepath=str(out/(k+'.png'))
 bpy.ops.render.render(write_still=True)

