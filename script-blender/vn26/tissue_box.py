"""Vietnamese lacquer tissue box. Dimensions in metres."""
from kit import *

def tissue_box(far):
    teal,edge,gilt='#145354','#0c343b','#e9b769'
    shell,rose,leaf='#ffead0','#ed8a79','#6fb594'
    box((0,0,.004),(.188,.099,.008),edge,bevel=.003)
    box((0,0,.009),(.204,.112,.004),gilt,bevel=.001)
    box((0,0,.042),(.206,.114,.063),teal,bevel=.004)
    box((0,0,.074),(.207,.115,.003),gilt,bevel=.001)
    box((0,0,.078),(.209,.117,.005),edge,bevel=.002)
    # Recessed slot in a four-piece lid.
    for sign in (-1,1):
        box((0,.034*sign,.083),(.209,.049,.006),teal,bevel=.001)
        box((.085*sign,0,.083),(.039,.019,.006),teal,bevel=.001)
        if not far:
            box((0,.010*sign,.086),(.133,.0016,.001),gilt)
            box((.066*sign,0,.086),(.0016,.019,.001),gilt)
    # Paired pointed petals on both long faces.
    for side in (-1,1):
        def petal(x,z,angle,length,width,color,layer):
            a=radians(angle)
            pts=[(0,0),(-.8,.25),(-1,.51),(-.66,.77),(0,1),(.66,.77),(1,.51),(.8,.25)]
            verts=[(x+u*width*cos(a)+v*length*sin(a),side*(.0571+layer*.00016),
                    z+v*length*cos(a)-u*width*sin(a)) for u,v in pts]
            mesh(verts,[tuple(range(8)) if side>0 else tuple(reversed(range(8)))],color)
        for sign in (-1,1):
            petal(0,.024,sign*64,.038,.007,gilt,0)
            if not far:
                petal(0,.024,sign*37,.036,.009,rose,1)
                petal(.039*sign,.029,sign*67,.032,.005,leaf,0)
                petal(.055*sign,.027,sign*87,.032,.002,gilt,0)
                petal(.068*sign,.045,sign*44,.014,.003,gilt,0)
        petal(0,.024,0,.039,.009,shell,2)
        if not far:petal(0,.024,0,.024,.004,rose,3)
    # A single pleated sheet with a curved free edge and a reverse face.
    with part('Tissue',(0,0,.081)):
        n,m=(8,2) if far else (32,6)
        vertices=[]
        for j in range(m+1):
            v=j/m
            for i in range(n+1):
                u=2*i/n-1
                x=.059*u*(1+.09*v)
                y=.004*sin(4*pi*u+.8*v)*(1+v)-.023*v*v+.008*u*v
                z=.081+v*(.066-.025*u*u+.01*sin(4*u)+.004*cos(10*u))
                vertices.append((x,y,z))
        faces=[(k,k+1,k+n+2,k+n+1) for j in range(m) for k in range(j*(n+1),j*(n+1)+n)]
        mesh(vertices,faces,'#fffaf0',len(faces))
        mesh(vertices,[tuple(reversed(f)) for f in faces],'#f2f5ef',len(faces))
    anchor('Pull',(0,-.023,.151))
    collider((0,0,.043),(.209,.117,.086))

def register():
    asset('vat-pham','hop-khan-son-mai-sen','Hộp khăn sơn mài hoa sen',tissue_box)
