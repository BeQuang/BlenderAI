import math
import kit as K

def basin(x,y,z,far=False):
    # z is the worktop, y is the tap axis at the outlet.
    steel,bright,dark='93AAB1','DCE6E6','354853'
    steps=2 if far else 6
    def ring(w,d,r,h):
        pts=[]
        for i,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            for j in range(steps+1):
                a=(i+j/steps)*math.pi/2
                pts.append((x+sx*(w-r)+r*math.cos(a),y+sy*(d-r)+r*math.sin(a),z+h))
        return pts
    def band(a,b,color):
        n=len(a)
        K.mesh(a+b,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],color,n)
    last=ring(.336,.217,.022,-.006)
    for w,d,r,h,c in [
        (.336,.217,.022,.004,steel),(.331,.212,.021,.009,bright),
        (.304,.19,.046,.009,steel),(.295,.181,.041,.004,bright),
        (.289,.175,.039,-.011,'748F9A'),(.269,.155,.044,-.144,'829BA6'),
        (.253,.139,.041,-.16,'607D88'),(.234,.12,.04,-.164,'92A8AE'),
        (.049,.049,.048,-.18,'A5B8BB'),(.046,.046,.045,-.177,bright),
        (.037,.037,.036,-.177,steel),(.034,.034,.033,-.19,dark)]:
        nxt=ring(w,d,r,h)
        band(last,nxt,c)
        last=nxt
    K.mesh(last,[tuple(range(len(last)))],'192F39')
    def tube(a,b,r,c,n=12):
        K.rod((x+a[0],y+a[1],z+a[2]),(x+b[0],y+b[1],z+b[2]),r,c,n)
    if not far:
        for i in range(-2,3):
            v=i*.011
            length=math.sqrt(.033**2-v*v)
            tube((-length,v,-.182),(length,v,-.182),.002,bright,6)
    tube((0,.25,0),(0,.25,.017),.032,steel)
    tube((0,.25,.017),(0,.25,.219),.019,'597582')
    # Curved spout with the outlet aligned to the viewer's rinse stream.
    pts=[(0,.25,.219)]
    for i in range(1,5):
        t=i*math.pi/8
        pts.append((0,.195+.055*math.cos(t),.219+.055*math.sin(t)))
    pts.append((0,.025,.274))
    for i in range(1,5):
        t=i*math.pi/8
        pts.append((0,.025-.025*math.sin(t),.249+.025*math.cos(t)))
    # Sweep one continuous pipe to avoid overlapping caps at the bends.
    count=8 if far else 16
    verts=[]
    faces=[]
    for i,(_,py,pz) in enumerate(pts):
        _,ya,za=pts[max(0,i-1)]
        _,yb,zb=pts[min(i+1,len(pts)-1)]
        theta=math.atan2(yb-ya,zb-za)
        for j in range(count):
            angle=j*math.tau/count
            lateral=.014*math.sin(angle)
            verts.append((x+.014*math.cos(angle), y+py+lateral*math.cos(theta), z+pz-lateral*math.sin(theta)))
            if i:
                first=(i-1)*count+j
                second=(i-1)*count+(j+1)%count
                faces.append((first,second,second+count,first+count))
    K.mesh(verts,faces,steel,len(faces))
    tube((0,0,.249),(0,0,.244),.018,dark)
    tube((0,.25,.075),(.048,.25,.075),.016,steel)
    tube((.048,.25,.075),(.048,.25,.146),.009,'375965')
    if not far:
        tube((.048,.25,.146),(.048,.25,.152),.01,'4596BB')

def build(far):
    basin(0,0,.19,far)
    K.anchor('Outlet',(0,0,.434))
    K.anchor('Drain',(0,0,.01))
    K.collider((0,0,.1),(.672,.434,.2))

def register():
    K.asset('noi-that','chau-am-inox','Chậu đơn âm bàn inox',build)
