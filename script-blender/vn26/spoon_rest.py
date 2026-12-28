"""Gác muỗng men ngọc, trang trí cánh sen. Đơn vị mm."""
from kit import *

def rest(far):
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    n=14 if far else 36
    jade,sea,deep,gold,ivory='#54ad9b','#a7debd','#195954','#efbc58','#fff3d1'
    # Oval foot, flared sides and a low notch for the handle.
    profile=[(15,19,0,deep),(15,19,2,jade),(24,30,8,deep),(24,30,9,gold),
             (22,28,9,sea),(18,21,4,sea)]
    rings=[]
    for w,d,h,col in profile:
        rings.append([p(w*x,d*y,h-(2.8*max(0,y)**22 if h>=8 else 0)) for x,y in circle(n)])
    for a,b,(_,_,_,col) in zip(rings,rings[1:],profile):
        mesh(a+b,[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)],col,n)
    mesh(rings[-1],[tuple(range(n))],sea)
    mesh(rings[0],[tuple(reversed(range(n)))],deep)
    if not far:
        for sign in (-1,1):
            for k in (-1,0,1):
                ball(p(12*sign,4*k,4.25),p(4.6,1.7,.35),ivory,(0,0,sign*k*.49),8)
            ball(p(8*sign,0,4.45),p(1.5,1.5,.48),gold,n=8)
    anchor('SpoonSeat',p(0,0,16.56))
    collider(p(0,0,4.5),p(48,60,9))

def register():
    asset('vat-pham','gac-muong-sen-ngoc','Gác muỗng men ngọc cánh sen',rest)
