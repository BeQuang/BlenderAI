"""Sổ mở trên bàn học. Đơn vị thiết kế mm, gáy dọc theo Y."""
from kit import *

def notebook(far):
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    jade,ink,gold='#196d68','#154649','#edac42'
    paper,edge='#fff4d8','#d7bc93'
    def stroke(x,y,z,w,h,col):
        mesh([p(x+i*w/2,y+j*h/2,z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(0,1,2,3)],col)
    box(p(0,0,1.5),p(278,196,3),jade,bevel=.0012)
    for side in (-1,1):
        box(p(side*68,0,5),p(134,190,4),edge,bevel=.0008)
        if not far:
            box(p(side*68,0,5.6),p(134.3,190.3,.6),'#f4e2bf')
        # A shallow gutter curving up from the binding.
        rows=[(0,7.2),(5,10),(14,11),(23,10),(135,10),(135,7),(0,7)]
        for i,((x,z),(u,v)) in enumerate(zip(rows,rows[1:])):
            verts=[p(a*side,y,b) for a,b in [(x,z),(u,v)] for y in (-95,95)]
            mesh(verts,[(0,2,3,1) if side>0 else (0,1,3,2)],paper if i<4 else '#ead4af')
    if not far:
        for i in range(18):
            stroke(-78,62-i*8,10.15,100,.44,'#83b6ba')
        stroke(-113,-4,10.21,.65,160,'#d16665')
        stroke(-77,72,10.16,102,1.4,jade)
        for i in range(3):
            stroke(-36-i*10,80,10.16,7,4,['#d47567',gold,jade][i])
        stroke(78,-72,10.16,74,.8,jade)
    # Original lotus illustration. Layered pointed petals and two leaves.
    def petal(x,y,z,a,length,width,col):
        n=3 if far else 7
        verts=[]
        for i in range(n+1):
            t=i/n
            for sign in (-1,1):
                d=length*t
                r=sign*width*sin(pi*t)**.78
                verts.append(p(x+sin(a)*d+cos(a)*r,y+cos(a)*d-sin(a)*r,z))
        faces=[(0,3,2)]+[(i,i+1,i+3,i+2) for i in range(2,2*n-2,2)]+[(2*n-2,2*n-1,2*n)]
        mesh(verts,faces,col)
    stroke(78,-23,10.18,1.7,69,jade)
    for side in (-1,1):
        petal(78,-46,10.25,side*1.04,47,12,jade if side<0 else '#469675')
    for i,a in enumerate([0,-.57,.57,-1.13,1.13,-.32,.32]):
        petal(78,0,10.4+i*.13,a,[60,55,55,48,48,34,34][i],13,
              ['#de6789','#f2989c','#f2989c','#bc4067','#bc4067','#f7b4aa','#ec8491'][i])
    if not far:
        ball(p(78,4,11.4),p(9,4,.4),gold,n=10)
        box(p(0,-96,7.8),p(6,28,.6),'#bd4051',(0,0,-.16))
    # Octagonal lacquer pencil with a sharpened tip and a crimped ferrule.
    def axis(t):return p(-72+t*.35,-2+t*.93675,14.05)
    with part('StudyPencil',axis(-31)):
        for a,b,r,s,col in [(-85,-81,.2,1.2,ink),(-81,-69,1.2,4,'#cb9560'),(-69,63,4,4,gold),
                              (63,73,4,4,ink),(73,81,3.85,3.85,'#d96e61')]:
            rod(axis(a),axis(b),r*.001,col,8,s*.001)
    anchor('PencilGrip',axis(-31))
    anchor('LotusPage',p(78,22,11.5))
    collider(p(0,-6,9),p(278,208,18))

def register():
    asset('vat-pham','so-tay-sen-hong','Sổ tay sen hồng và bút chì',notebook)
