"""Reopen each production scene and frame its actual geometry for editing."""
from pathlib import Path
from mathutils import Vector
import bpy,sys,json,math
root=Path(__file__).resolve().parents[2]
bpy.context.preferences.filepaths.save_version=0
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for f in sorted((root/'file-blender/viet-nam-26').glob('*/*.blend')):
    key=f.parent.name+'/'+f.stem
    if args and not any(a in key for a in args):continue
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False)
    sc=bpy.context.scene
    sc.frame_set(1)
    meshes=[o for o in sc.objects if o.type=='MESH']
    assert meshes and all(len(o.data.polygons) for o in meshes),f
    assert all(i.packed_file or i.source!='FILE' or i.name=='Render Result' or Path(bpy.path.abspath(i.filepath)).exists() for i in bpy.data.images if i.users),f
    v=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
    lo,hi=[Vector([fn(p[a] for p in v) for a in range(3)]) for fn in (min,max)]
    d=(hi-lo).length
    assert math.isfinite(d) and d>0
    for s in bpy.data.screens:
        for a in s.areas:
            if a.type!='VIEW_3D':continue
            view=a.spaces.active
            view.overlay.show_extras=False
            view.overlay.show_floor=False
            view.overlay.show_axis_x=False
            view.overlay.show_axis_y=False
            view.clip_start=max(.0001,d*.0002)
            view.clip_end=max(100,d*20)
            reg=view.region_3d
            reg.view_location=(hi+lo)/2
            reg.view_distance=d*1.67
            reg.view_rotation=Vector((-.54,1,-.395)).to_track_quat('-Z','Y')
            view.shading.type='SOLID'
            view.shading.color_type='VERTEX'
            view.shading.show_cavity=True
    for o in sc.objects:o.select_set(False)
    bpy.ops.wm.save_as_mainfile(filepath=str(f),compress=True)
    print('CHECK',key,flush=True)
