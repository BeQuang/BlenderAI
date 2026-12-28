"""Đàn nguyệt hai dây, mặt gỗ sáng khảm sen. Kích thước thiết kế theo mm."""
from kit import *

def lute(far):
    def p(x,y,z): return (x*.001,y*.001,z*.001)
    def block(x,y,z,w,d,h,c,b=0):
        box(p(x,y,z),p(w,d,h),c,bevel=b*.001)
    rose,dark,face,ivory,gold='#813e26','#391f22','#efb975','#fff1bb','#d99238'
    # Turn the rim as a single shell without buried end caps.
    n=24 if far else 48
    def ring(r,y):
        return [p(r*cos(i*tau/n),y,160+r*sin(i*tau/n)) for i in range(n)]
    mesh(ring(153,-47),[tuple(range(n))],face)
    mesh(ring(160,46),[tuple(reversed(range(n)))],rose)
    profile=[(153,-47,face),(160,-46,dark),(160,-40,dark)]
    if not far:profile.extend([(160,-38,ivory),(160,36,rose),(160,38,ivory)])
    profile.append((160,46,rose))
    for (r,y,_),(u,v,c) in zip(profile,profile[1:]):
        mesh(ring(r,y)+ring(u,v),[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],c,n if r==u else 0)
    if not far:
        for r,w,c in [(148,2,dark),(143,1,rose),(138,1.6,gold)]:
            v=[p(rad*cos(a*tau/64),-47.25,160+rad*sin(a*tau/64)) for a in range(64) for rad in (r,r-w)]
            mesh(v,[(i,(i+2)%128,(i+3)%128,i+1) for i in range(0,128,2)],c)
    # Neck, raised fingerboard, nut and pegbox.
    block(0,-25,561,36,35,504,rose,3)
    block(0,-45,557,38,7,514,dark,1)
    block(0,-25,880,47,40,145,dark,6)
    block(0,-25,955,54,43,12,gold,2)
    block(0,-25,968,43,38,16,rose,3)
    for i in range(4):
        sign=(-1)**i
        z=833+i*31
        rod(p(0,-25,z),p(sign*51,-25,z),.006,gold,10)
        rod(p(sign*47,-25,z),p(sign*96,-25,z),.009,rose,12,.015)
        if not far:
            rod(p(sign*91,-25,z),p(sign*96,-25,z),.0155,ivory,12)
            rod(p(sign*96,-25,z),p(sign*103,-25,z),.012,dark,10,.008)
    for z in (250,304,363,420,481,546,619,699,770,808):
        block(0,-54,z,42,13,6,ivory if z==808 else rose)
        if not far:block(0,-61,z,42,2,5,ivory)
    block(0,-54,85,86,14,21,dark,2)
    block(0,-63,93,71,6,5,ivory)
    for side in (-1,1):
        rod(p(side*12,-67,85),p(side*8,-63,809),.001 if far else .00064,ivory,6)
        if not far:
            rod(p(side*8,-63,809),p(side*22,-46,864 if side<0 else 833),.00064,ivory,5)
            rod(p(side*12,-61,84),p(side*12,-68,84),.003,gold,8)
    anchor('NeckGrip',p(0,-25,520))
    anchor('Bridge',p(0,-67,93))
    collider(p(0,0,160),p(320,135,320))
    collider(p(0,-35,563),p(44,60,490))
    collider(p(0,-25,892),p(206,50,168))

    if far:return
    # Paired mother-of-pearl floral inlays on the soundboard.
    def leaf(x,z,a,h,w,y,c):
        pts=[]
        for j in range(14):
            t=tau*j/14
            u=h*(1-cos(t))/2
            v=w*sin(t)*(1-.32*cos(t))
            pts.append(p(x+u*sin(a)+v*cos(a),y,z+u*cos(a)-v*sin(a)))
        mesh(pts,[tuple(range(14))],c)
    for side in (-1,1):
        x=side*74
        rod(p(x,-47.5,124),p(x,-47.5,176),.0016,'#346859',6)
        for k in (-1,1):
            leaf(x,126,k*1.03,43,10,-47.8,'#347367')
        for i,a in enumerate([0,-.59,.59,-1.15,1.15,-.27,.27]):
            leaf(x,169,a,[62,54,54,41,41,35,35][i],11,-48-i*.24,
                 [rose,'#ba5841','#ba5841','#e88954','#e88954',ivory,ivory][i])
        rod(p(x,-49.7,173),p(x,-50,173),.005,gold,10)
    for z in (335,511,658,879):
        block(0,-48.8,z,8,1,8,ivory)

def register():
    asset('vat-pham','dan-nguyet-kham-sen','Đàn nguyệt khảm sen',lute)
