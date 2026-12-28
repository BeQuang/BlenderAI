"""Hộp bút tre, nắp sơn màu ngọc, hoa mai khảm."""
from kit import *

def build_case(far):
    def p(x,y,z): return (x*.001,y*.001,z*.001)
    def block(x,y,z,w,d,h,col,b=0):
        box(p(x,y,z),p(w,d,h),col,bevel=b*.001)
    wood,honey,jade,brass='#d89552','#ffcf86','#116762','#f4b949'
    if far:
        block(0,0,13,206,76,26,wood)
        block(0,0,27,205,68,4,jade)
        return
    block(0,0,2,206,76,4,wood,.8)
    for side in (-1,1):
        block(0,side*35,13,206,6,18,wood,.65)
        block(0,side*36,25,206,4,6,honey,.4)
        block(0,side*34,29,206,8,2,wood,.4)
        block(side*100,0,13,6,64,18,wood,.6)
        block(0,side*38,9,204,.3,1.4,honey)
    block(0,0,4.5,194,64,1,'#703a31')
    block(0,-9,12,194,2,14,honey,.4)
    block(-47,-21,12,2,22,14,honey,.4)
    for y,col in [(2,'#cc4343'),(20,'#518757')]:
        for x,u,r,v,c in [(-86,-82,.25,1.2,col),(-82,-71,1.2,4,honey),(-71,78,4,4,col),(78,83,4,4,brass),(83,87,4,4,jade)]:
            rod(p(x,y,9),p(u,y,9),r*.001,c,8,v*.001)
    with part('StudyEraser',p(-72,-21,10.3)):
        block(-72,-21,10.3,39,17,10,'#fff1cc',1)
        block(-72,-21,10.3,21,17.5,10.6,'#268781',.6)
    block(25,-21,6,132,17,2,honey,.4)
    # Printed markings need only the visible surface.
    def stripe(x,y,u,v,z,width,col):
        a=atan2(v-y,u-x)
        dx,dy=-sin(a)*width/2,cos(a)*width/2
        mesh([p(x-dx,y-dy,z),p(u-dx,v-dy,z),p(u+dx,v+dy,z),p(x+dx,y+dy,z)],
             [(0,1,2,3)],col)
    for i in range(25):
        x=-35+5*i
        stripe(x,-13,x,-13-(6 if i%2==0 else 3),7.15,.55,'#673428')
    with part('BambooLid',p(0,0,25)):
        block(0,0,25,205,67,5,jade,.65)
        for side in (-1,1):
            stripe(-98,side*27,98,side*27,27.65,.85,brass)
        for x in (80,84,88):
            block(x,0,28.5,2,28,2,honey,.65)
        for a,b in [((-98,-23),(-52,-4)),((-52,-4),(-15,14)),((-52,-4),(-47,19)),((-15,14),(12,17))]:
            stripe(*a,*b,27.61,1.7,honey)
        for x,y,r in [(-68,-11,10),(-46,14,7),(-29,6,10),(8,16,6)]:
            for i in range(5):
                a=tau*i/5
                # Low relief with its entire rim seated on the lid.
                def petal(u,v,h):
                    return p(x+r*(u*cos(a)-v*sin(a)),y+r*(u*sin(a)+v*cos(a)),h)
                vertices=[petal(.61,0,28.55)]
                for j in range(12):
                    t=tau*j/12
                    vertices.append(petal(.57+.47*cos(t),.35*sin(t)*(1+.28*cos(t)),27.5))
                mesh(vertices,[(0,j+1,(j+1)%12+1) for j in range(12)],'#ffdb61',smooth=12)
            rod(p(x,y,27.5),p(x,y,29),r*.00023,'#ce542e',8)
    anchor('LidGrip',p(84,0,29.5))
    collider(p(0,0,15),p(206,76,30))

def register():
    asset('vat-pham','hop-but-tre-hoa-mai','Hộp bút tre hoa mai',build_case)
