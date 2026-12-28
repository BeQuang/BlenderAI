"""38 cm lacquer clock. Back at Y=0, facing -Y."""
from kit import *

def clock(far):
    red,wine,ivory,gold,ink='#982f22','#551d20','#fff1cf','#e2a744','#182f35'
    n=20 if far else 64
    def disk(back,front,r,color,r2=None):
        rod((0,-back,.19),(0,-front,.19),r,color,n,r2)
    # Continuous turned profile, without hidden caps between rings.
    profile=[(0,.19,wine),(.025,.19,gold),(.031,.188,red),(.042,.177,red),
             (.042,.168,gold),(.045,.168,gold),(.045,.162,ivory),(.046,.162,ivory)]
    if far:profile=[(0,.19,red),(.042,.181,gold),(.046,.162,ivory)]
    for (d,r,col),(dd,rr,_) in zip(profile,profile[1:]):
        vertices=[(radius*cos(tau*i/n),-depth,.19+radius*sin(tau*i/n))
                  for depth,radius in [(d,r),(dd,rr)] for i in range(n)]
        faces=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        mesh(vertices,faces,col,n)
    for depth,radius,col in (profile[0],profile[-1]):
        vertices=[(radius*cos(tau*i/n),-depth,.19+radius*sin(tau*i/n)) for i in range(n)]
        mesh(vertices,[tuple(range(n)) if depth else tuple(reversed(range(n)))],col)
    def mark(x,z,w,h,color,angle=0,depth=.0466):
        # Flat dial print, facing the viewer.
        corners=[(-w,-h),(w,-h),(w,h),(-w,h)]
        mesh([(x+(u*cos(angle)+v*sin(angle))/2,-depth,.19+z+(v*cos(angle)-u*sin(angle))/2)
              for u,v in corners],[(0,1,2,3)],color)
    for i in range(60):
        a=i*tau/60
        if i%5 and far:continue
        big=i%5==0
        mark(.149*sin(a),.149*cos(a),.006 if big else .0016,.016 if big else .007,ink,a)
    if not far:
        # Gold sunburst inspired by bronze drum ornament.
        for i in range(12):
            a=i*tau/12
            points=[(a-.25,.025),(a,.066),(a+.25,.025)]
            mesh([(sin(t)*r,-.0463,.19+cos(t)*r) for t,r in points],[(2,1,0)],'#efce89')
        segments=[(0,1,1,0),(1,.5,0,1),(1,-.5,0,1),(0,-1,1,0),(-1,-.5,0,1),(-1,.5,0,1),(0,0,1,0)]
        for digit,x,z in [('1',-.014,.115),('2',.01,.115),('3',.118,0),('6',0,-.115),('9',-.118,0)]:
            for j in {'1':[1,2],'2':[0,1,6,4,3],'3':[0,1,6,2,3],'6':[0,5,6,4,3,2],'9':[0,5,1,6,2,3]}[digit]:
                dx,dz,h,v=segments[j]
                mark(x+dx*.009,z+dz*.017,.004+.018*h,.004+.017*v,ink)
    for name,y,turn,length,width,color in [
        ('Hour',.050,10.1666666667/12,.085,.011,ink),
        ('Minute',.055,10/60,.129,.007,ink),
        ('Second',.059,35/60,.143,.003,'#da351d')]:
        if far and name=='Second':continue
        with part(name,(0,-y,.19)):
            angle=turn*tau
            r=(length-.024)/2
            box((sin(angle)*r,-y,.19+cos(angle)*r),(width,.002,length+.024),color,(0,angle,0))
    disk(.046,.062,.011,red)
    disk(.062,.064,.006,gold)
    anchor('Mount',(0,0,.19))
    collider((0,-.032,.19),(.38,.064,.38))

def register():
    asset('noi-that','dong-ho-son-mai','Đồng hồ sơn mài mặt trời',clock)
