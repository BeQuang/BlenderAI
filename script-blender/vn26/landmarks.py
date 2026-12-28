"""Independent stylised monuments. See ke-hoach/nguon-vn26.md for feature references and scale."""
from kit import *
from random import Random
from goods import b,cup,dot,ring,circ
ochre,roof,vermilion,lime,stone,iron,water,green,trees,amber,ink,cloud,wood,brick,steel='#dea047 #983d26 #c2261c #f3ebd4 #a59886 #4b5258 #287f8f #738945 #345a36 #fcb624 #2c2926 #e3edf0 #633422 #92301c #9aabad'.split()
W='that-go-mau.jpg';P='that-voi-mau.jpg';T='that-san-mau.jpg'
def flag(x,y,z,w):
    h=w*2/3
    def pt(u,v,dy=0):return(x+w*u,y+.067*w*sin(tau*u)+dy,z-h*v)
    for j in range(16):
        a=j/16;d=a+.0625
        mesh([pt(a,0),pt(a,1),pt(d,1),pt(d,0)],[(0,1,2,3),(3,2,1,0)],'#da251d')
    for s in [-1,1]:
        v=[pt(.5,.5,.003*w*s)]
        for j in range(10):
            a=j*pi/5;r=.2 if j%2==0 else .0764
            v.append(pt(.5+r*sin(a),.5-r*1.5*cos(a),.014*w*s))
        mesh(v,[((0,j+1,(j+1)%10+1) if s==1 else (0,(j+1)%10+1,j+1)) for j in range(10)],'#ffed1b')
def hipped(far,x,y,z,w,d,h,top=roof,trim=wood):
    # Four curving eaves with raised corner ridges
    n=4 if far else 12
    r=.24*w
    for side in range(4):
        def pt(t,q):
            a,b0=[(t,-1),(1,t),(-t,1),(-1,-t)][side]
            return x+a*(w*.5*(1-q)+r*q),y+b0*(d*.5*(1-q)+.018*q),z+h*(q*q*.35+q*.65+.246*(1-q)*abs(t)**4)
        for j in range(n):
            t=j*2/n-1;u=(j+1)*2/n-1
            for a,e in [(0,.46),(.46,1)]:
                vs=[pt(t,a),pt(u,a),pt(u,e),pt(t,e)]
                mesh(vs,[(0,1,2,3),(3,2,1,0)],top)
            rod(pt(t,0),pt(u,0),w*.014,trim,6)
            if not far:
                rod(pt(t,0),pt(t,.46),w*.006,brick,5)
                rod(pt(t,.46),pt(t,1),w*.006,brick,5)
        for a,e in [(0,.46),(.46,1)]:rod(pt(-1,a),pt(-1,e),w*.019,trim,7)
        i,j,k=pt(-1,0)
        rod((i,j,k),(x+(i-x)*1.057,y+(j-y)*1.057,k+.23*h),.019*w,trim,7,.003*w)
    rod((x-r-.048*w,y,z+h),(x+r+.048*w,y,z+h),.022*w,trim,8)
    b(x,y,z+.036*h,w*.92,d*.92,.084*h,trim)
def bridge(far,k):
    if k==0:
        for i in range(16):
            x=(i-7.5)*2.88
            def H(t):return 1.54+1.97*(1-(t/7.5)**2)
            h=H(i-7.5)
            for s in [-1,1]:
                y=1.48*s;cup(x,y,0,h,.224,.195,stone,10)
                b(x,y,h+.644,.174,.188,1.43,vermilion)
                b(x,y,h+1.372,.232,.242,.097,brick)
                if not far:dot(x,y,h+1.467,.087,.087,.11,vermilion)
                if i==15:continue
                h1=H(i-6.5)
                for z in [.18,1.197]:rod((x,y,h+z),(x+2.88,y,h1+z),.077,vermilion,6)
                if not far:
                    for j in range(1,8):
                        a=x+j*.36;t=h+(h1-h)*j/8
                        b(a,y,t+.679,.059,.061,.992,vermilion)
            if i==15:continue
            box((x+1.44,0,(h+h1)/2),(2.934,3.25,.23),brick,(0,-atan2(h1-h,2.88),0))
            collider((x+1.44,0,(h+h1)/2),(2.88,3.25,.23))
        return
    dragon=k==7;length=666 if dragon else 643
    w=36 if dragon else 10;h=14 if dragon else 9
    b(0,0,h,length,w,1.68,iron)
    collider((0,0,h),(length,w,1.68))
    for s in [-1,1]:
        b(0,s*(w*.5-.31),h+1.12,length,.62,.67,stone)
        b(0,s*(w*.5-.31),h+1.866,length,.106,.129,steel)
        if not far:
            for j in range(100):b((j-49.5)*length/100,s*(w*.5-.31),h+1.434,.152,.156,1.15,steel)
            for j in range(20):
                x=(j-9.5)*length/20
                rod((x,s*(w*.5-.31),h),(x,s*(w*.5-.31),h+7.62),.113,steel,6)
                rod((x,s*(w*.5-.31),h+7.62),(x,s*(w*.5-2.13),h+8.14),.1,steel,6)
                b(x,s*(w*.5-2.1),h+8.14,1.22,.5,.288,lime)
        b(0,s*(w*.5-1.46),h+.857,length,.151,.034,lime)
        b(0,s*(w*.5-1.46),h-1.43,length,.73,1.32,stone)
    for j in range(0 if dragon else 1,6 if dragon else 20):
        x=(j-2.5)*107 if dragon else j*length/20-length/2
        b(x,0,h-2.47,3.22,w-.6,.841,stone)
        for s in [-1,1]:
            y=w*.253*s
            cup(x,y,0,h-2.56,2.35 if dragon else 1.29,3.37 if dragon else 1.41,stone,10)
    if not far:
        for j in range(64):
            for y in ([-9,-5,5,9] if dragon else [0]):b(length*(j-31.5)/64,y,h+.861,4.5,.213,.038,lime if dragon else amber)
    if not dragon:return
    def spine(a,t=0):
        return (a,2.34*sin(t),h+2.49+21*abs(cos((a+1)*pi/107))+2.34*cos(t))
    seg=42 if far else 108
    for j in range(seg):
        a,b0=(j/seg-.5)*636,((j+1)/seg-.5)*636
        if far:rod(spine(a),spine(b0),2.96,amber,7)
        else:
            for m in range(5):
                t=m*tau/5;rod(spine(a,t),spine(b0,t),.87,amber,7)
                rod(spine(a,t),spine(a,t+tau/5),.354,ochre,5)
            for s in [-1,1]:rod((a,s*2,h+.86),spine(a,s*pi*.5),.154,amber,5)
    x,y,z=spine(318)
    dot(x,0,z,9,4.9,4.37,amber)
    dot(x+7,0,z-1.4,6,4.6,1.62,ochre)
    dot(x+7,0,z-3.07,6.4,4,.74,brick)
    dot(x+7,0,z-4,6.4,4.14,.71,amber)
    for s in [-1,1]:
        dot(x+3,4.3*s,z+.33,1.127,.74,1,vermilion)
        rod((x-1,2*s,z+2),(x-11,4*s,z+8),1.12,amber,8,.121)
        rod((x+9,3*s,z-1),(x+3,8*s,z+1),.506,amber,7,.251)
        rod((-316,0,z),(-331,s*4,z+7),2.7,amber,8,.23)

def shrine(far,k):
    single=k==2
    z=3.06 if single else 3.7
    w=3 if single else 4.25
    if single:
        cup(0,0,0,z,.59,.543,stone,16)
        for i in range(8):
            x,y=circ(i,8,1.54);rod((0,0,1.31),(x,y,z),.118,wood,7)
        for i in range(13):
            y=-5.38+i*.277
            b(0,y,.122+i*.234,1.53,.312,.244,stone)
            collider((0,y,.122+i*.234),(1.53,.312,.244))
            if i%2==0:
                for s in [-1,1]:b(.714*s,y,.549+i*.234,.105,.131,.747,stone)
        for s in [-1,1]:rod((s*.714,-5.38,.902),(s*.714,-2.056,3.71),.064,stone,8)
    else:
        for s in [-1,1]:
            for t in [-1,1]:
                x,y=1.755*s,1.755*t
                b(x,y,z/2,.872,.872,z,P)
                collider((x,y,z/2),(.872,.872,z))
                for a in [.191,3.26,3.55]:b(x,y,a,1.077,1.077,.213,stone)
                if not far:
                    b(x,y+t*.44,1.792,.668,.038,2.411,stone)
                    b(x,y+t*.468,1.792,.498,.026,2.237,lime)
                    b(x+t*.44,y,1.792,.038,.668,2.411,stone)
    b(0,0,z,w+1.47,w+1.47,.25,wood)
    collider((0,0,z),(w+1.47,w+1.47,.25))
    for s in [-1,1]:
        d=w/2+.573
        for j in range(11):
            x=d*(j-5)/5
            if not single or abs(x)>.58 or s==1:b(x,s*d,z+.491,.072,.072,.821,brick)
            b(s*d,x,z+.491,.072,.072,.821,brick)
        if single and s==-1:
            for t in [-1,1]:b(t*(d+.655)*.5,-d,z+.903,d-.644,.12,.108,brick)
        else:b(0,s*d,z+.903,d*2,.119,.108,brick)
        b(s*d,0,z+.903,.119,d*2,.108,brick)
    h=z+2.717
    b(0,0,z+1.356,w,w,2.526,W if single else brick)
    for s in [-1,1]:
        for t in [-1,1]:
            cup(s*w*.49,t*w*.49,z,h,.145,.145,wood,12)
        if single:
            b(0,s*(w/2+.026),z+1.281,1.724,.064,2.231,ink)
            for i in range(4):b(s*(w*.5+.037),-.906+i*.581,z+1.217,.065,.13,2.15,ochre)
            b(.95*s,-1.59,z+1.15,.178,.138,2.123,vermilion)
        else:
            for j in [-1,1]:
                b(j*1.443,s*(w*.5+.018),z+1.494,.142,.119,2.363,vermilion)
                b(s*(w*.5+.018),j*1.443,z+1.494,.119,.142,2.363,vermilion)
            for a in range(2):
                def pt(u,v,l):return (u,s*(w*.5+l),v+z+1.48) if a==0 else (s*(w*.5+l),u,v+z+1.48)
                rod(pt(0,0,.017),pt(0,0,.068),.865,ink,24)
                n=12 if far else 24
                for j in range(n):
                    x,y=circ(j,n,.907);u,v=circ(j+1,n,.907)
                    rod(pt(x,y,.082),pt(u,v,.082),.064,ochre,7)
                    if not far:
                        r=1.13/max(abs(cos(tau*j/n)),abs(sin(tau*j/n)))
                        rod(pt(x,y,.082),pt(*circ(j,n,r),.082),.028,ochre,5)
    if not single:
        hipped(far,0,0,h-.561,w+2.12,w+2.12,1.097,roof,stone)
        b(0,0,h+.301,4.087,4.087,.881,brick)
        b(0,-2.084,h+.342,1.844,.108,.482,ink)
        text('KHUÊ VĂN CÁC',(0,-2.146,h+.342),.155,ochre)
        h+=.682
    hipped(far,0,0,h,w+1.812,w+1.812,1.487,roof,stone)
    if single:
        for s in [-1,1]:
            dot(s*.62,-.12,h+1.723,.391,.128,.187,stone,.14)
        dot(0,0,h+1.873,.232,.232,.237,ochre)
def lungcu(far):
    for i in range(7):cup(0,0,i*.24,(i+1)*.24,7.73-i*.365,7.73-i*.365,stone,8)
    cup(0,0,1.68,4.49,5.43,5.43,'#645553',8)
    cup(0,0,4.49,5.03,5.73,5.73,stone,8)
    cup(0,0,5.03,19.62,3.01,2.88,'#bca88a',8)
    for i in range(8):
        a=(i+.5)*pi/4
        def pt(r,h):return (cos(a)*r,sin(a)*r,h)
        rod(pt(2.78,17.53),pt(2.883,17.53),.895,wood,16)
        rod(pt(2.883,17.53),pt(2.915,17.53),.734,ochre,16)
        if not far:
            for j in range(8):
                u,v=circ(j,8,.601)
                x,y,z=pt(2.933,17.53)
                rod((x,y,z),(x-u*sin(a),y+u*cos(a),z+v),.034,wood,5)
            box(pt(5.04,3.048),(3.118,.086,2.284),ochre,(0,0,a+pi/2))
            box(pt(5.11,3.048),(2.863,.086,2.035),wood,(0,0,a+pi/2))
        x,y=circ(i,8,2.971);cup(x,y,5.04,19.53,.12,.12,lime,6)
    cup(0,0,19.5,20.3,3.31,4.096,stone,8)
    cup(0,0,20.3,20.56,4.09,4.09,lime,8)
    for i in range(24):
        x,y=circ(i,24,3.744);u,v=circ(i+1,24,3.744)
        cup(x,y,20.56,21.67,.086,.086,lime,7);rod((x,y,21.67),(u,v,21.67),.09,lime,7)
    cup(0,0,20.56,33.12,.252,.149,steel,12)
    flag(.12,0,32.82,9)

def terrain(far,k):
    rng=Random(k*431)
    def tree(x,y,z,r):
        cup(x,y,z,z+2.97*r,.248*r,.179*r,wood,6)
        if k==9:
            cup(x,y,z+1.51*r,z+5.53*r,1.314*r,.025*r,trees,8)
            if not far:cup(x,y,z+2.984*r,z+6.41*r,1.018*r,.021*r,green,8)
        else:
            dot(x,y,z+r*3.083,r*1.68,r*1.55,r*1.624,rng.choice([trees,green,'#476335']),n=7)
    if k in [4,13]:
        steep=k==13
        n,m=(14,6) if far else (36,13)
        H=986 if steep else 106
        R=1998 if steep else 289
        def pt(i,j):
            t=tau*i/n;p=j/m
            r=(1-p*(.931 if steep else .774))*R*(1+.071*cos(5*t+3*p)+.075*sin(t*3-.3*p)+.041*cos(12*t))
            h=H*(p**1.44 if steep else p**.83)
            return (cos(t)*r+.12*p*R,sin(t)*r*.74,h*(1+.038*sin(11*t+3*p)*sin(pi*p)))
        for i in range(n):
            for j in range(m):
                a,b0,c,d=pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)
                mesh([a,b0,c,d],[(0,1,2),(0,2,3)],rng.choice(['#395836','#41683c','#4b6f42','#4a6232','#56703d']))
                if not far and j>1:
                    x,y,z=a
                    r=(22 if steep else 5)*rng.uniform(.73,1.931)
                    dot(x,y,z,r*1.4,r,r,rng.choice([trees,'#446e3b','#597937']),n=5)
        mesh([pt(i,m) for i in range(n)],[tuple(range(n))],green)
        x=R*.12
        if steep:
            # Summit silhouette and cable car
            cup(x,0,H,H+12,26,20,stone,16)
            cup(x,0,H+12,H+58,15,7,'#544746',16)
            dot(x,0,H+64,6,6,8,'#544746')
            cup(x,0,H+71,H+77,4,.8,'#544746',10)
            for i in range(1,5):
                a=pt(5*m//7,m)
                b(x+21*i,-23,H+7,21,26,14,stone)
            pts=[(x+58,-42,H+22)]
            for j in range(1,7):
                xx=x+58+144*j;yy=-42-186*j;zz=H+22-146*j
                pts.append((xx,yy,zz))
                cup(xx,yy,max(0,zz-184),zz,4.2,3.3,steel,7)
                rod(pts[j-1],pts[j],1.12,iron,6)
                b(xx-72,yy+93,zz+64,13,14,12,vermilion)
        else:
            for i in range(3):
                y=18*i-2
                b(x,y,H+3,28,14,6,lime)
                hipped(far,x,y,H+6,32,17,4.5,roof,stone)
            for j in [-1,0,1]:
                h=7 if j==0 else 5
                hipped(far,x+j*8,-26,H+h,8.9,5,2,roof,stone)
                for t in [-1,1]:b(x+j*8+t*3,-26,H+h*.5,1.5,2,h,ochre)
            b(x,-40,H+.12,6,26,.24,stone)
            for j in range(21):
                u,v=circ(j,21,1)
                if v>-.91:tree(x+u*42,v*39,H,2.1)
        return
    if k==6:
        # Tidal platforms, irregular basalt shelves and exposed branching coral
        b(0,0,.033,47,30,.066,water)
        for i in range(-11,12):
            for j in range(-5,7):
                if far and (i%2 or j%2):continue
                x=i*1.966+rng.uniform(-.474,.474);y=j*2.14+sin(i*.873)*2
                z=max(.047,(j+2)*1.117+sin(i*.57)*1.825+rng.uniform(-1.743,.946))
                if z<.2:continue
                r=2.69 if far else 1.51
                cup(x,y,.041,z,r*1.18,r,rng.choice([iron,'#3a3c40','#615755','#585857']),6)
                if not far and z>2:cup(x,y,z-.239,z,r*1.017,r,'#756b61',6)
                if j==6:dot(x,y,z,1.948,1.71,.986,green,n=7)
        for i in range(12 if far else 56):
            x=rng.uniform(-20,20);y=rng.uniform(-12,-5)
            dot(x,y,.114,.748,.669,.254,iron,n=7)
            if not far:
                col=rng.choice(['#bc785e','#c49f67','#b68a85'])
                for j in range(5):
                    u,v=circ(j,5,.38);rod((x,y,.26),(x+u,y+v,.611),.085,col,6,.039)
        return
    if k==8:
        b(0,0,.232,276,94,.464,water)
        b(0,26,14,256,41,28,iron)
        b(0,26,28,251,41,.54,water)
        for i in range(-18,19):
            x=i*6.521;y=7+sin(i*.68)*4;z=rng.uniform(24,30)
            cup(x,y,.057,z,7.611,6.22,'#564f48',7)
            if i%7==0:
                tree(x,y,z,1.368)
                continue
            for j in range(1 if far else 4):
                x1=x+j*1.54-2.31;front=y-6.643;drift=rng.uniform(-3.13,.929);w=4.61 if far else 1.382
                color=rng.choice([cloud,'#a4d2d3','#c7e1e2'])
                sections=[(y+.54,z+.378),(front,z+.327),(front-1.84,z-2),(front-2.51+drift,z*.38),(front-3.917+drift,.62)]
                for a,d in zip(sections,sections[1:]):
                    vertices=[(x1-w,*a),(x1-w,*d),(x1+w,*d),(x1+w,*a)]
                    mesh(vertices,[(0,1,2,3),(3,2,1,0)],color)
                dot(x1,front-4+drift,.569,w*1.7,rng.uniform(3,6),rng.uniform(.96,2.62),cloud,n=7)
                if not far:dot(x1,front-9+drift,.53,w*1.76,5.129,.32,'#8bc6c6',n=6)
        for i in range(24):
            x=rng.uniform(-125,125);y=rng.uniform(-44,-18)
            dot(x,y,.203,4.11,3.512,rng.uniform(1.42,4.4),iron,n=7)
        return
    if k==9:
        cup(0,0,0,.35,126,126,'#22698a',42)
        for i in range(18):
            u,v=circ(i,18,109)
            if v<-41:continue
            dot(u,v,.32,27,24,rng.uniform(7,19),trees,n=9)
        dot(0,-45,.27,16.822,79,5.091,green,n=15)
        b(0,-57,4.37,5.252,124,2.221,stone)
        for i in range(19):
            for s in [-1,1]:tree(s*4.26,3-i*6.06,2.117,1.802)
        cup(0,9,.35,5.62,12.788,9.482,stone,12)
        for i in range(8):
            x,y=circ(i,8,4.814);cup(x,y+9,5.62,11,.256,.256,wood,9)
        cup(0,9,11,15.77,6.553,.21,roof,8)
        cup(0,9,15.77,16.67,.181,.066,ochre,7)

def church(far):
    # Repeated timber trusses, deep arcade and central belfry
    def gable(x,y,z,w,d,h,col):
        mesh([(x+i*w*.5,y+j*d*.5,z+k*h) for j in [-1,1] for i,k in [(-1,0),(1,0),(0,1)]],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],col)
        for s in [-1,1]:
            box((x+s*w*.25,y,z+h*.5),(hypot(w*.5,h)+.93,d+.884,.237),iron,(0,s*atan2(h,w*.5),0))
            rod((x+s*(w*.5+.311),y-d*.5-.484,z-.214),(x,y-d*.5-.484,z+h+.05),.156,lime,7)
    def arch(x,y,z,r,h):
        b(x,y,z+h/2,r*2,.142,h,ink)
        rod((x,y+.066,z+h),(x,y-.066,z+h),r,ink,16)
        if not far:
            for j in range(9):
                a=j*pi/9;d=(j+1)*pi/9
                rod((x+r*cos(a),y-.098,z+h+r*sin(a)),(x+r*cos(d),y-.098,z+h+r*sin(d)),.073,ochre,6)
            for s in [-1,1]:b(x+s*r,y-.097,z+h/2,.136,.178,h,ochre)
    b(0,0,.443,19.741,51.22,.886,stone)
    b(0,0,6.711,11.74,48,12.813,P)
    collider((0,0,6.711),(11.74,48,12.813))
    gable(0,0,13,12.573,49,5.353,W)
    for s in [-1,1]:
        b(s*7.024,0,3.769,2.477,47.9,6.044,W)
        box((s*7.878,0,7.776),(5.163,49,.223),iron,(0,s*.456,0))
        for j in range(12):
            y=j*4.193-23.06
            b(s*9.61,y,3.513,.351,.374,5.444,wood)
            b(s*5.922,y,9.829,.219,.246,6.532,wood)
            b(s*5.926,y+1,10.431,.221,1.251,3.024,ink)
            if not far:
                for i in [-1,1]:rod((s*9.61,y,4.226),(s*9.61,y+i*1.447,6.737),.106,wood,6)
        x=s*5.227
        b(x,-24,4.54,5.54,4.02,7.56,W)
        gable(x,-24,8.22,5.853,4.36,2.75,P)
        arch(x,-26.074,1.01,1.297,3.255)
        for j in [-1,1]:arch(x+j*.698,-26.08,5.981,.426,1.269)
    for j in range(5):b(0,-27.55+j*.371,.093+j*.176,15.98,.406,.192,stone)
    b(0,-23.71,10.514,5.43,5.34,19.49,W)
    for i in [-1,1]:
        b(i*2.612,-26.39,10.444,.293,.278,19.19,lime)
        b(i*2.153,-26.39,10.444,.193,.214,19.19,ochre)
    for h in [5.63,11.67,15.68,20.26]:b(0,-23.71,h,5.816,5.893,.319,lime)
    arch(0,-26.478,.956,1.485,2.91)
    for j in [-1,0,1]:arch(j*1.282,-26.478,6.236,.498,3.674)
    for j in [-1,1]:arch(j*.898,-26.478,16.19,.68,2.735)
    rod((0,-26.384,13.686),(0,-26.571,13.686),1.451,lime,22)
    ring(0,-26.625,13.686,1.401,1.401,.071,wood,24)
    for j in range(12):
        u,v=circ(j,12,1.182);dot(u,-26.65,13.686+v,.064,.047,.094,wood)
    rod((0,-26.655,13.686),(.654,-26.655,14.122),.063,ink,7)
    rod((0,-26.655,13.686),(-.371,-26.655,14.627),.061,ink,7)
    cup(0,-23.71,20.37,26.982,4.212,.243,iron,8)
    b(0,-23.71,27.794,.135,.135,2.238,lime);b(0,-23.71,28.193,1.244,.135,.138,lime)
def floating(far):
    rng=Random(31)
    for i in range(-2,3):
        x=4*i;y=2.4*sin(1.82*i);w=1.453 if i%2 else 1.688
        pts=[(-6.74,.134,1.55),(-4.61,.834,1),(-2.11,1,.838),(2.431,1,.891),(5.17,.794,1.043),(6.172,.493,1.302)]
        vs=[]
        for u,v,h in pts:vs.extend([(x+s*w*v,y+u,z) for s,z in [(-1,h),(-.617,0),(.617,0),(1,h)]])
        faces=[(0,1,2,3),(23,22,21,20)]
        for j in range(5):
            q=j*4
            for t in range(4):faces.append((q+t,q+4+t,q+4+(t+1)%4,q+(t+1)%4))
        mesh(vs,faces,[wood,'#227272',brick,'#1a5073',wood][i+2])
        for s in [-1,1]:
            for j in range(5):rod(vs[4*j+(3 if s==1 else 0)],vs[4*j+(3 if s==1 else 0)+4],.076,ochre,5)
        b(x,y+3.613,1.596,w*1.43,3.807,1.423,wood)
        b(x,y+3.613,2.332,w*1.77,4.371,.143,[roof,water,iron][i%3])
        b(x,y+1.685,1.84,w*1.214,.074,.591,ink)
        for j in range(3):
            yy=y-3.7+1.957*j
            b(x,yy,1.091,w*1.473,1.857,.366,ochre)
            col=[amber,green,'#96b02f','#c56b32',trees][i+2]
            if far:dot(x,yy,1.372,1.08,.79,.526,col,n=6)
            else:
                for l in range(20):
                    xx=x+.44*(l%5-2);yyy=yy+.441*(l//5-1.5)
                    dot(xx,yyy,1.341+rng.uniform(.032,.254),.221,.243,.287,col,n=6)
        rod((x,y-4.87,1.022),(x+.338,y-4.87,6.26),.047,ochre,7)
        rod((x+.338,y-4.87,6.12),(x+1.11,y-4.87,6.12),.043,ochre,6)
        for j in range(3):dot(x+1,y-4.87,5.9-.411*j,.173,.184,.265,col)
        collider((x,y,.5),(2*w,11.8,1))
def cape(far):
    b(0,0,.198,13.48,6.442,.396,stone)
    def slab(pts,d,c):
        n=len(pts);v=[(x,y,z) for y in [-d,d] for x,z in pts]
        mesh(v,[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)],c)
    slab([(-4.68,.396),(3.12,.396),(5.88,3.62),(1.13,2.741),(-5.449,2.741)],1.052,vermilion)
    slab([(-4.937,1.401),(4.05,1.401),(5.924,3.762),(1.13,2.921),(-5.481,2.921)],1.064,'#145885')
    slab([(-4.23,3.03),(3.983,3.03),(-.97,10.084)],.355,lime)
    cup(-1.018,0,2.84,11.721,.114,.081,steel,10)
    flag(-.995,0,11.561,2.727)
    text('MŨI CÀ MAU',(-.36,-.372,5.239),.537,vermilion)
    text('8°37′30″ N   104°43′ E',(-.278,-.381,4.238),.316,'#145885')
    for i in [-1,1]:
        for j in [-1,1]:
            x=i*5.887;y=j*2.667
            cup(x,y,.4,2.586,.101,.071,iron,8)
            dot(x,y,2.7,.243,.243,.249,lime)
    collider((0,0,1.521),(10.122,2.127,3))

def register():
    names='Cầu Thê Húc|Khuê Văn Các|Chùa Một Cột|Cột cờ Lũng Cú|Núi Thiên Ấn|Cầu Trà Khúc 1 cũ|Gành Yến|Cầu Rồng|Thác Dray Nur|Hồ T’Nưng|Nhà thờ gỗ Kon Tum|Chợ nổi Cái Răng|Mũi Cà Mau|Núi Bà Đen'
    keys='cau-the-huc khue-van-cac chua-mot-cot cot-co-lung-cu nui-thien-an cau-tra-khuc ganh-yen cau-rong thac-dray-nur ho-tnung nha-tho-go-kon-tum cho-noi-cai-rang mui-ca-mau nui-ba-den'
    for k,(slug,name) in enumerate(zip(keys.split(),names.split('|'))):
        if k in [0,5,7]:f=lambda far,k=k:bridge(far,k)
        elif k in [1,2]:f=lambda far,k=k:shrine(far,k)
        elif k in [4,6,8,9,13]:f=lambda far,k=k:terrain(far,k)
        else:f={3:lungcu,10:church,11:floating,12:cape}[k]
        asset('dia-danh',slug,name,f)

