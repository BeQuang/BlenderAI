"""Bộ trà men lam. Kích thước thiết kế tính bằng mm."""
from kit import *
from contextlib import nullcontext

def tray(far):
    blue,white,brass,tea='#184581','#fff5db','#dda551','#ad5618'
    wood,dark='#984826','#4c251b'
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    def plank(x,y,z,w,d,h,col,b=0):
        box(p(x,y,z),p(w,d,h),col,bevel=b*.001)
    plank(0,0,7,380,204,14,dark,4)
    if far:plank(0,0,16,378,202,4,wood)
    else:
        for i in range(11):plank(0,(i-5)*17,16,362,15,4,wood,1)
        for sign in [-1,1]:
            plank(0,sign*96,19,380,12,16,dark,2)
            plank(0,sign*96,27,372,2,1,brass)
            plank(sign*185,0,19,10,182,16,dark,2)
            for y in [-36,36]:plank(sign*185,y,32,6,6,15,brass)
            plank(sign*185,0,40,8,80,7,brass,2)
    def turn(x,y,rows,n):
        rim=circle(n)
        for (r,z,col),(rr,zz,_) in zip(rows,rows[1:]):
            v=[p(x+a*u,y+a*w,h) for a,h in [(r,z),(rr,zz)] for u,w in rim]
            mesh(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,n if z!=zz else 0)
    x=-69
    with part('LotusPot',p(x,0,65)) if not far else nullcontext():
        base=[(35,18,blue),(38,26,white),(55,36,white),(64,56,white),(64,73,white),(57,89,white),(39,103,blue),(40,110,white),(25,118,white),(7,120,blue)]
        turn(x,0,base if not far else [base[i] for i in (0,3,4,6,8,9)],10 if far else 28)
        rod(p(x,0,18),p(x,0,22),.035,blue,24)
        rod(p(x,0,119),p(x,0,128),.008,blue,16,.012)
        ball(p(x,0,129),(.012,.012,.007),blue,n=8)
        if not far:
            # Alternating lotus petals on the cylindrical band.
            for i in range(12):
                t=tau*i/12
                for k in [-1,0,1]:
                    def petal(a,z):return p(x+64.8*cos(t+a),64.8*sin(t+a),z)
                    m=k*.092
                    mesh([petal(0,56),petal(m+.052,64),petal(1.65*m,73-abs(k)*4),petal(m-.052,64)],[(0,1,2,3)],blue)
            for z,r in [(54,64),(74,64),(110,41)]:rod(p(x,0,z),p(x,0,z+2),r*.001,blue,32)
        # Continuous rings along handle and tapered spout.
        def tube(path,col):
            n=6 if far else 12
            v=[]
            for i,(u,z,r) in enumerate(path):
                a,b=path[max(0,i-1)],path[min(len(path)-1,i+1)]
                t=atan2(b[1]-a[1],b[0]-a[0])
                v.extend(p(x+u-r*w*sin(t),r*h,z+r*w*cos(t)) for h,w in circle(n))
            mesh(v,[(j+i,j+(i+1)%n,j+n+(i+1)%n,j+n+i) for j in range(0,len(v)-n,n) for i in range(n)],col,len(v))
        tube([(-46,89,9),(-73,99,8),(-89,95,8),(-95,80,8),(-90,60,8),(-72,44,8),(-49,39,9)],blue)
        tube([(48,52,18),(72,60,14),(83,77,11),(90,98,9),(102,107,9)],white)
        rod(p(100+x,0,106),p(104+x,0,109),.010,blue,16)
        rod(p(104+x,0,109),p(104.8+x,0,109.6),.007,dark,16)
    if not far:
        anchor('LotusSpout',p(x+104.8,0,109.6))
    for i,(u,v) in enumerate([(65,-43),(65,43),(139,0)]):
        with part('LotusCup',p(u,v,18)) if i==2 and not far else nullcontext():
            movable=i==2 and not far
            turn(u,v,[(17,18,blue),(18,24,white),(28,34,white),(34,55,blue),(34,59,white),(31,59,white),
                      (16,28,white) if movable else (30,52,white)],8 if far else 20)
            rod(p(u,v,18),p(u,v,21),.017,blue,16)
            if movable:
                rod(p(u,v,26),p(u,v,28),.016,white,20)
                with part('LotusTea',p(u,v,53)):
                    radius=16+15*25/31
                    mesh([p(u+radius*x,v+radius*y,53) for x,y in circle(20)],[tuple(range(20))],tea)
            else:
                rod(p(u,v,50),p(u,v,53),.0305,tea,20)
            if not far:
                # Fan of cobalt petals following the sloping porcelain wall.
                for k in range(8):
                    def petal(angle,h):
                        r=28.45+(h-34)*6/21
                        t=tau*k/8+angle
                        return p(u+r*cos(t),v+r*sin(t),h)
                    for j in [-1,0,1]:
                        t=j*.116
                        mesh([petal(0,36),petal(t+.072,43),petal(t*1.7,52-abs(j)*4),petal(t-.072,43)],[(0,1,2,3)],blue)
        anchor('Tea'+str(i+1),p(u,v,53))
    collider(p(0,0,68),p(380,204,136))

def register():
    asset('vat-pham','khay-tra-sen-lam','Khay trà sen men lam',tray)
