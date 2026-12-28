"""Bộ dựng kho VN26. Đơn vị mét, mặt trước -Y."""
from math import *
from mathutils import Vector,Euler
import bpy,bmesh,csv,json,sys,os,traceback
from contextlib import contextmanager
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parents[2]
pal=json.loads((root/'chat-lieu/vn26/mau.json').read_text())
brands={r[2]:root/'thuong-hieu'/r[4] for r in list(csv.reader((root/'thuong-hieu/du-tru/danh-muc.csv').open(encoding='utf-8-sig')))[1:]}
jobs={}
def asset(group,slug,title,builder):
    k=group+'/'+slug
    assert k not in jobs,k
    jobs[k]=(title,builder)

@contextmanager
def part(name,pivot_xyz):
    global current
    old=current
    current=name
    pivots[name]=tuple(pivot_xyz)
    try: yield
    finally: current=old

def animate(name,keys): motions[name]=keys
def anchor(name,point_xyz): anchors[name]=tuple(point_xyz)
def collider(center,full_dimensions): bounds.append([tuple(center),tuple(full_dimensions)])

def mesh(vertices,faces,color,smooth=0,uv=None):
    v,f,attr=data.setdefault(current,([],[],[]))
    i=len(v)
    v.extend(vertices)
    for j,face in enumerate(faces):
        f.append(tuple(i+k for k in face))
        attr.append((color,j<smooth,uv))

@lru_cache(None)
def cube(dim,b):
    x,y,z=[abs(t)*.5 for t in dim]
    v=[(a*x,c*y,d*z) for d in (-1,1) for a,c in ((-1,-1),(1,-1),(1,1),(-1,1))]
    f=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
    if b:
        bm=bmesh.new()
        vs=[bm.verts.new(p) for p in v]
        for face in f: bm.faces.new([vs[k] for k in face])
        bm.normal_update()
        bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(b,.85*min(x,y,z)),segments=1,affect='EDGES')
        bm.verts.index_update()
        v=[tuple(t.co) for t in bm.verts]
        f=[tuple(t.index for t in face.verts) for face in bm.faces]
        bm.free()
    return v,f
def box(center,full_dimensions,color,rot=(0,0,0),bevel=0):
    v,f=cube(tuple(full_dimensions),0 if distant else bevel)
    c,R=Vector(center),Euler(rot).to_matrix()
    mesh([c+R@Vector(p) for p in v],f,color)
@lru_cache(None)
def circle(n):
    return [(cos(t*tau/n),sin(t*tau/n)) for t in range(n)]
def rod(a,b,radius,color,n=10,r2=None):
    d=Vector(b)-Vector(a)
    if d.length<1e-7:return
    R=d.to_track_quat('Z','Y').to_matrix()
    n=max(3,int(n)//(2 if distant else 1))
    v=[Vector(p)+R@Vector((x*r,y*r,0)) for p,r in ((a,radius),(b,radius if r2 is None else max(r2,1e-6))) for x,y in circle(n)]
    mesh(v,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(reversed(range(n))),tuple(range(n,2*n))],color,n)
def ball(center,radii_xyz,color,rot=(0,0,0),n=12):
    n=max(5,int(n)//(2 if distant else 1))
    h=max(3,n//2)
    c,R=Vector(center),Euler(rot).to_matrix()
    a,b,d=radii_xyz if hasattr(radii_xyz,'__len__') else (radii_xyz,)*3
    v=[c+R@Vector((x*a*sin(i*pi/h),y*b*sin(i*pi/h),-d*cos(i*pi/h))) for i in range(1,h) for x,y in circle(n)]
    v.extend([c+R@Vector((0,0,s*d)) for s in (-1,1)])
    f=[]
    for j in range(n):
        k=(j+1)%n
        f.extend([(len(v)-2,k,j),(len(v)-1,j+n*(h-2),k+n*(h-2))])
        for l in range(h-2):
            t=l*n
            f.append((t+j,t+k,t+k+n,t+j+n))
    mesh(v,f,color,len(f))
def logo(brand_slug,center,width):
    if distant:return
    assert brand_slug in brands,brand_slug
    w=width/2
    x,y,z=center
    with part('Logo '+brand_slug+' '+str(len(pivots)),center):
        mesh([(x+s*w,y,z+t*w/4) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],'@'+brand_slug,uv=[(0,0),(1,0),(1,1),(0,1)])
def text(label,center,height,color):
    if distant:return
    font=bpy.data.fonts.get('Arial Bold') or bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf',check_existing=True)
    t=bpy.data.curves.new('Chữ','FONT')
    t.font=font
    t.align_x='CENTER'
    t.align_y='CENTER'
    t.body=str(label)
    t.size=height*1.35
    t.resolution_u=2
    obj=bpy.data.objects.new('Chữ',t)
    bpy.context.scene.collection.objects.link(obj)
    m=bpy.data.meshes.new_from_object(obj.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    x,y,z=center
    mesh([(x+p.co.x,y,z+p.co.y) for p in m.vertices],[tuple(p.vertices) for p in m.polygons],color)
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.meshes.remove(m)
    bpy.data.curves.remove(t)
@lru_cache(None)
def rgba(col):
    s=col.lstrip('#')
    if len(s)==3:s=''.join(x*2 for x in s)
    def linear(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    return tuple(linear(int(s[i:i+2],16)/255) for i in (0,2,4))+(1.,)

def material(key):
    m=bpy.data.materials.get(key)
    if m:return m
    m=bpy.data.materials.new(key)
    m.use_nodes=True
    nt=m.node_tree
    shader=nt.nodes.get('Principled BSDF')
    shader.inputs['Roughness'].default_value=.68
    if key=='Màu':
        node=nt.nodes.new('ShaderNodeVertexColor')
        node.layer_name='Sắc'
    else:
        node=nt.nodes.new('ShaderNodeTexImage')
        path=brands[key[1:]] if key.startswith('@') else root/'chat-lieu/vn26'/key
        node.image=bpy.data.images.load(str(path),check_existing=True)
        node.image.pack()
    nt.links.new(node.outputs[0],shader.inputs['Base Color'])
    return m
def make(name,v,f,attrs):
    m=bpy.data.meshes.new(name)
    offset=Vector(pivots.get(name,(0,0,0)))
    m.from_pydata([Vector(p)-offset for p in v],[],f)
    m.update()
    ob=bpy.data.objects.new(name,m)
    bpy.context.scene.collection.objects.link(ob)
    ob.location=offset
    slots={}
    colors=m.color_attributes.new(name='Sắc',type='BYTE_COLOR',domain='CORNER')
    uv=m.uv_layers.new() if any(k in pal or k.startswith('@') for k,_,_ in attrs) and not distant else None
    colors=m.color_attributes['Sắc']
    for p,(k,s,u) in zip(m.polygons,attrs):
        if distant:k=pal.get(k,k)
        key=k if k in pal or k.startswith('@') else 'Màu'
        if key not in slots:
            slots[key]=len(slots)
            m.materials.append(material(key))
        p.material_index=slots[key]
        p.use_smooth=s
        col=rgba(k) if key=='Màu' else (1,1,1,1)
        axis=max(range(3),key=lambda a:abs(p.normal[a]))
        for j,i in enumerate(p.loop_indices):
            colors.data[i].color=col
            if uv is not None:
                x,y,z=v[m.loops[i].vertex_index]
                uv.data[i].uv=u[j] if u else [(y/2,z/2),(x/2,z/2),(x/2,y/2)][axis]
    m.validate()
    for frame,rot,*move in motions.get(name,[]):
        if move:
            ob.location=offset+Vector(move[0])
            ob.keyframe_insert(data_path='location',frame=frame)
        ob.rotation_euler=rot
        ob.keyframe_insert(data_path='rotation_euler',frame=frame)
        bpy.context.scene.frame_end=max(bpy.context.scene.frame_end,frame)
    return ob
def combine_motion(dest):
    """Scene export writes one track per moving object. Play them in sync."""
    import struct
    raw=dest.read_bytes()
    n=struct.unpack_from('<I',raw,12)[0]
    doc=json.loads(raw[20:20+n])
    track={'name':'Chuyển động','channels':[],'samplers':[]}
    for clip in doc['animations']:
        for channel in clip['channels']:
            channel['sampler']+=len(track['samplers'])
            track['channels'].append(channel)
        track['samplers'].extend(clip['samplers'])
    doc['animations']=[track]
    header=json.dumps(doc,ensure_ascii=False,separators=(',',':')).encode()
    header+=b' '*(-len(header)%4)
    dest.write_bytes(struct.pack('<4sIII4s',b'glTF',2,len(raw)-n+len(header),len(header),b'JSON')+header+raw[20+n:])

def build(key,far,collection='viet-nam-26'):
    global current,pivots,data,anchors,motions,bounds,distant
    distant=far
    current='Thân'
    pivots,data,anchors,motions,bounds={},{},{},{},[]
    for obj in list(bpy.data.objects):bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.orphans_purge(do_recursive=True)
    scene=bpy.context.scene
    scene.frame_end=1
    scene.name=jobs[key][0]
    hierarchy=jobs[key][1](far)
    # Keep transparent and emissive parts separate even when merging distant meshes.
    finishes=hierarchy.get('finishes',{}) if isinstance(hierarchy,dict) else {}
    if far:
        # Do not spend a draw call on each door, wheel or bottle in the distance.
        original=list(data.items())
        data={}
        for name,(v,f,attr) in original:
            bucket=name if name in motions or name in finishes else 'Khối xa'
            vv,ff,aa=data.setdefault(bucket,([],[],[]))
            start=len(vv)
            vv.extend(v)
            ff.extend(tuple(start+i for i in face) for face in f)
            aa.extend(attr)
    for name,(v,f,attrs) in data.items():
        if f:make(name,v,f,attrs)
    for name,finish in finishes.items():
        obj=scene.objects[name]
        mat=obj.data.materials[0].copy()
        mat.name=name
        finish(mat,mat.node_tree.nodes.get('Principled BSDF').inputs)
        obj.data.materials[0]=mat
    if not far and isinstance(hierarchy,dict) and 'parents' in hierarchy:
        for child,parent in hierarchy['parents'].items():
            obj=scene.objects[child]
            obj.parent=scene.objects[parent]
            obj.location-=obj.parent.location
    for name,point in anchors.items():
        obj=bpy.data.objects.new(name,None)
        obj.location=point
        obj.empty_display_size=.05
        scene.collection.objects.link(obj)
    scene.frame_set(1)
    bpy.context.view_layer.update()
    rel=collection+'/'+key
    if not far:
        b=root/'file-blender'/(rel+'.blend')
        b.parent.mkdir(parents=True,exist_ok=True)
        for screen in bpy.data.screens:
            for a in screen.areas:
                if a.type=='VIEW_3D':
                    a.spaces.active.shading.color_type='VERTEX'
        bpy.ops.wm.save_as_mainfile(filepath=str(b),compress=True,copy=True)
    dest=root/('mo-hinh-xa' if far else 'mo-hinh')/(rel+'.glb')
    dest.parent.mkdir(parents=True,exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=str(dest),export_format='GLB',export_animations=bool(motions),export_animation_mode='SCENE',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_force_sampling=False,export_yup=True)
    if motions:combine_motion(dest)
    if not far:
        ps=[p for v,f,a in data.values() for p in v]
        ps.extend(ob.matrix_world @ Vector(c) for ob in scene.objects if ob.type=='MESH' for c in ob.bound_box)
        lo,hi=([fn(p[i] for p in ps) for i in range(3)] for fn in (min,max))
        info=dict(title=jobs[key][0],key=key,pivots=pivots,anchors=anchors,box=[lo,hi],colliders=bounds or [[[ (a+b)/2 for a,b in zip(lo,hi)],[b-a for a,b in zip(lo,hi)]]],automatic=not bounds,motion=list(motions))
        dest.with_suffix('.json').write_text(json.dumps(info,ensure_ascii=False,indent=1),encoding='utf8')

