"""Quạt bàn ba cánh, kích thước thiết kế mm, mặt trước -Y."""
import sys
from pathlib import Path
if __name__=='__main__':
    sys.path.insert(0,str(Path(__file__).parent))
from kit import *

def desk(far,interactive=False):
    teal,ink,mint,ivory,gold='#11796f','#103e43','#6cd8bb','#fff0ce','#e9ae56'
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    def disk(y,end,r,col,r2=None):
        rod(p(0,y,263),p(0,end,263),r*.001,col,32,None if r2 is None else r2*.001)
    def polar(a,r,y):return p(r*cos(a),y,263+r*sin(a))
    def hoop(r,y,w,col):
        n=16 if far else 48
        v=[polar(a*tau/n,r+dr,y+dy) for a in range(n) for dr,dy in [(-w,-w),(w,-w),(w,w),(-w,w)]]
        faces=[]
        for i in range(n):
            j=(i+1)%n
            for k in range(4):
                h=(k+1)%4
                faces.append((4*i+k,4*j+k,4*j+h,4*i+h))
        mesh(v,faces,col)
    # Counterweighted base and four piano keys.
    box(p(0,0,7),p(175,191,14),ink,bevel=.006)
    box(p(0,0,20),p(181,198,26),teal,bevel=.012)
    box(p(0,-60,34),p(117,46,7),ivory,bevel=.003)
    for i in range(4):
        x=(i-1.5)*25
        center=p(x,-60,40)
        if not interactive or far:
            box(center,p(20,31,9),'#cb472c' if not i else ink,bevel=.004)
            continue
        with part('DeskKey'+str(i),center):
            box(center,p(20,31,9),'#cb472c' if not i else ink,bevel=.003)
            if i==0:
                box(p(x,-60,44.65),p(7,7,.3),ivory)
            for j in range(i):
                dx=x+4.5*(j-(i-1)/2)
                rod(p(dx,-60,44.5),p(dx,-60,44.85),.00165,ivory,10)
    rod(p(0,17,30),p(0,9,105),.034,ivory,24,.021)
    rod(p(0,9,104),p(0,9,259),.016,teal,20)
    rod(p(0,9,102),p(0,9,112),.023,gold,20)
    with part('FanHead',p(0,9,263)):
        disk(-12,72,46,ivory,39)
        disk(72,82,39,teal,33)
        if interactive and not far:
            rod(p(0,46,301),p(0,46,307),.010,teal,16,.008)
            with part('SwingPin',p(0,46,320)):
                rod(p(0,46,302),p(0,46,321),.0045,ink,12)
                rod(p(0,46,320),p(0,46,322),.011,gold,20,.013)
                rod(p(0,46,322),p(0,46,329),.013,teal,20,.012)
                rod(p(0,46,329),p(0,46,330),.009,ivory,20,.008)
        else:
            rod(p(0,46,302),p(0,46,321),.006,ink,12)
            rod(p(0,46,317),p(0,46,325),.011,teal,16)
        hoop(145,-37,4,teal)
        if not far:hoop(143,-43,2,ivory)
        hoop(34,-83,2,ivory)
        if not far:
            hoop(99,-68,1.15,ivory)
            hoop(88,-7,1.2,ink)
        n=12 if far else 32
        for i in range(n):
            a=i*tau/n
            rod(polar(a,33,-83),polar(a,144,-44),.00145,ivory,5)
            if not far and i%2==0:
                rod(polar(a,39,6),polar(a,144,-32),.00165,ink,5)
        disk(-81,-89,34,teal,31)
        disk(-89,-91,28,gold)
        disk(-91,-94,25,ink)
        for i in range(3):
            a=i*tau/3
            ball(p(10*cos(a),-94,263+10*sin(a)),p(10,2,4),ivory,(0,-a-.5,0),8)
        with part('Canh quat',p(0,-37,263)):
            disk(-21,-58,24,mint,19)
            # Swept, pitched blades with rounded tips.
            for i in range(3):
                rows=[(18,0,.32),(60,.14,.56),(111,.39,.41),(128,.48,.26),(131,.51,.11)]
                v=[polar(i*tau/3+a+w*t,r,-37+4*t) for r,a,w in rows for t in (-1,0,1)]
                faces=[(k,k+3,k+4,k+1) for j in range(4) for k in (3*j,3*j+1)]
                mesh(v,faces,mint,len(faces))
    collider(p(0,0,206),p(298,198,412))
    parents={'Canh quat':'FanHead'}
    if interactive and not far:parents['SwingPin']='FanHead'
    return {'parents':parents}

def register():
    asset('noi-that','quat-ban-sen-ngoc','Quạt bàn ba cánh sen ngọc',desk)

# Run this script directly to export only the tour variant.
if __name__=='__main__':
    bpy.context.preferences.filepaths.save_version=0
    key='noi-that/quat-ban-sen-ngoc'
    asset('noi-that','quat-ban-sen-ngoc','Quạt bàn sen ngọc có phím nhấn',lambda far:desk(far,True))
    for far in (False,True):
        build(key,far,'tham-quan-bep')
