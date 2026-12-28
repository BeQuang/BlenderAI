from kit import *
Module defines register() which calls asset("group-slug","model-slug","Tên tiếng Việt",builder) for each. builder(far) called twice False then True. Omit small details when far, simplify silhouette. Meters Z up front -Y. math.* imported globally. color hex string. These helpers batch into mesh per part, return None:
box(center, full_dimensions, color, rot=(0,0,0), bevel=0)
ball(center, radii_xyz, color, rot=(0,0,0), n=12)
rod(a,b,radius,color,n=10,r2=None)
mesh(vertices,faces,color)
text(label,center,height,color) facing -Y
logo(brand_slug,center,width) facing -Y height=width/4. use Mã in thuong-hieu/du-tru/danh-muc.csv
with part("name",pivot_xyz): ...   # group movable parts, no nesting. world coords. 
animate("name", [(frame,(rx,ry,rz)), ...])  # rotations radians xyz keys 24fps
anchor("name",point_xyz)
collider(center,full_dimensions) # sidecar. supply for large objects, automatic bounds if none
Use Python closures with default args to bind loop variables. Keep script size manageable, target finish within 12 minutes, notify when each module ready.
