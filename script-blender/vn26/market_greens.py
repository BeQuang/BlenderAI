"""Rau chợ sáng. Gốc tại mặt lót giỏ, kích thước thiết kế theo mm."""
from kit import *

def produce(far):
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    def oval(x,y,z,a,b,h,color,rot=(0,0,0),n=12):
        ball(p(x,y,z),p(a,b,h),color,rot,n)
    def leaf(x,y,z,angle,length,rise,width,col,vein):
        # Folded blade with a pale midrib and wavy margins.
        u,v=cos(angle),sin(angle)
        def point(t,w):
            d=length*t**1.45
            r=width*sin(pi*t)**.66*w
            return p(x+u*d-v*r,y+v*d+u*r,z+rise*t+12*sin(t*pi)-abs(r)*.28+2*w*sin(4*pi*t))
        m=3 if far else 6
        verts=[point(j/m,w) for j in range(m+1) for w in (-1,0,1)]
        faces=[]
        for j in range(m):
            for k in range(2):
                i=3*j+k
                face=(i,i+3,i+4,i+1)
                faces.append(face[:3] if not j else (i,i+3,i+1) if j==m-1 else face)
        mesh(verts,faces,col,len(faces))
        if not far:
            for j in range(3):rod(point(j/4,0),point((j+1)/4,0),.0024-j*.0006,vein,5)
    # Banana leaf liner and two cucumber ridges.
    rod(p(0,0,0),p(0,0,9),.143,'#456d32',32,.14)
    oval(0,0,13,137,135,12,'#698633')
    for i in [-1,1]:
        oval(74+i*21,2,48,23,88,25,'#428339' if i>0 else '#80a93d',(.18,.05,-.29))
        if not far:
            for j in [-1,0,1]:
                oval(74+i*21+j*10,2,69-2*abs(j),1.4,37,1.5,'#afd05a',(.18,.05,-.29),8)
    # A bunch of mustard greens, each blade bent outwards.
    for i in range(8 if not far else 5):
        a=i*2.4
        leaf(-53,12,13,a,64+i%3*14,104+i%4*16,29+i%3*4,
             ['#3c803b','#76ad39','#539432','#98c943'][i%4],'#dbe482')
    for i in range(3):
        leaf(-54,13,15,i*tau/3,34,170-11*i,23,'#99c844','#dfeb99')
    # Scallion bundle, tied with red string.
    for i in range(5 if not far else 3):
        x=-26+12*i
        a=p(x,56,17)
        b=p(x*.8+21,62,84)
        rod(a,b,.007,'#f6efbf',8,.005)
        for j in [-1,1]:
            rod(b,p(x*1.3+45+j*12,61+i*5,174+(i*17+j*9)%52),.005,
                '#236449' if j==1 else '#499c49',7,.0017)
    oval(18,62,76,30,9,6,'#bc3728',(0,.04,0))
    for i,(x,y,z,r) in enumerate([(-67,-69,45,34),(1,-67,48,36),(65,-88,40,29),(-9,-108,32,26)]):
        oval(x,y,z,r,r*.96,r*.86,['#dc3520','#ee5221','#b62b1c','#f59423'][i],n=14)
        if not far:
            for k in range(5):
                t=k*tau/5
                oval(x+cos(t)*6,y+sin(t)*6,z+.85*r,10,3,1.7,'#45712a',(0,.27,t),6)
        rod(p(x,y,z+r*.8),p(x+3,y,z+r*.86+7),.0023,'#426129',7)
    anchor('ProduceBase',p(0,0,0))
    collider(p(0,0,113),p(316,316,226))

def register():
    asset('mon-an','rau-cu-cho-sang','Rau củ chợ sáng lót lá chuối',produce)
