"""Bình thủy bọc mây, đơn vị thiết kế mm."""
from kit import *

def flask(far):
    jade,green,deep='#176959','#2b9076','#113f3e'
    red,gold,cream='#ac3624','#f0ac49','#fff2cb'
    bark,honey='#744320','#dc9450'
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    n=12 if far else 32
    def profile(rows):
        for (r,h,col),(rr,hh,_) in zip(rows,rows[1:]):
            v=[p(d*x,d*y,z) for d,z in [(r,h),(rr,hh)] for x,y in circle(n)]
            mesh(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,n if h!=hh else 0)
    def disk(h,r,color,t=2):
        # Bands sit over the body and only need their outer wall.
        if r>56:
            profile([(r,h,color),(r,h+t,color)])
        else:
            rod(p(0,0,h),p(0,0,h+t),r*.001,color,n*2 if far else n)
    disk(0,54,deep,4)
    rows=[(54,4,jade),(58,8,jade),(58,20,gold),(58,23,green),(56,26,honey if far else bark),
          (56,228,jade),(58,231,gold),(58,234,jade),(58,249,green),(54,256,jade),
          (41,266,deep),(39,271,gold),(39,276,cream),(29,276,cream),(29,286,deep),(23,286,deep)]
    profile([rows[i] for i in (0,1,2,4,5,7,8,10,12,13,14,15)] if far else rows)
    if not far:
        # Recessed liner, open down to the dark interior.
        profile([(23,286,cream),(22,284,'#a3a899'),(22,270,'#556866'),
                 (21,260,'#243e40'),(28,242,deep)])
        def end_face(h,r,color,down=False):
            ring=list(circle(n))
            if down:ring.reverse()
            mesh([p(r*x,r*y,h) for x,y in ring],[tuple(range(n))],color)
        end_face(242,28,'#11292a')
        with part('FlaskCork',p(0,0,260)):
            end_face(260,18,bark,True)
            profile([(18,260,honey),(19,262,'#b07946'),(21,281,honey),
                     (21,286,bark),(25,286,'#c08750'),(26,288,honey),
                     (26,296,bark),(24,299,honey)])
            end_face(299,24,'#d59b60')
            # Small inclusions in the cork grain.
            for k in range(28):
                a=k*2.4
                r=21*sqrt((k+.5)/28)
                mesh([p(r*cos(a)+u,r*sin(a)+v,299.12) for u,v in
                      [(-1,0),(.1,-.48),(1+k%3,.1),(.4,.4)]],[(0,1,2,3)],
                     bark if k%3 else '#f2c180')
    if far:
        disk(283,24,deep,2)
        disk(285,23,bark,6)
        for z,c in [(47,red),(119,green),(193,red)]:disk(z,56.6,c,12)
        for i in range(12):
            t=tau*i/12
            def tip(a,h):return p(57*cos(t+a),57*sin(t+a),h)
            for h in (83,165):
                mesh([tip(0,h-15),tip(.19,h),tip(0,h+15),tip(-.19,h)],[(0,1,2,3)],red)
    else:
        # Interleaved cane with stepped diamonds and contrasting border threads.
        colors=['#d69c50','#efbc6c','#e6af5c','#ffd588']
        for i in range(32):
            for j in range(20):
                d=abs(i%8-4)+abs((j+2)%8-4)
                horizontal=(i+j)%2==0
                col=colors[(i+2*j)%4]
                if j in (1,18):col=red
                elif j in (2,17):col=jade
                elif d==2:col=red
                elif d==3:col=bark
                elif d==0:col=jade
                def corner(u,v,r):
                    if not horizontal:u,v=-v,u
                    a=tau*(i+u)/32
                    return p(r*cos(a),r*sin(a),26+(j+.5+v)*10.1)
                v=[corner(u,w,r) for w,r in [(-.49,56.3),(-.35,57.5),(.47,57)] for u in (-.499,.499)]
                mesh(v[:4],[(0,1,3,2)],bark)
                mesh(v[2:],[(0,1,3,2)],col)
        for z in (25,226):disk(z,57.8,gold)
    # Flat-sided handle with radiused bends.
    path=[(52,242),(82,242),(94,236),(100,224),(100,104),(95,93),(84,87),(54,87)]
    v=[]
    for i,(x,z) in enumerate(path):
        a,b=path[max(0,i-1)],path[min(len(path)-1,i+1)]
        angle=atan2(b[1]-a[1],b[0]-a[0])
        v.extend(p(x-w*sin(angle),y,z+w*cos(angle)) for y,w in [(-9,-5),(9,-5),(9,5),(-9,5)])
    for k in range(4):
        strip=[v[i+j] for i in range(0,len(v),4) for j in (k,(k+1)%4)]
        mesh(strip,[(i,i+1,i+3,i+2) for i in range(0,len(strip)-2,2)],green if k==2 else jade)
    if not far:
        for z in (87,242):
            rod(p(65,-10,z),p(65,10,z),.0035,gold,10)
        for z in (113,211):box(p(100,0,z),p(11,19,4),gold,bevel=.001)
    with part('FlaskCap',p(0,0,277)):
        profile([(38,276,red),(39,282,red),(39,310,red),(36,315,gold),(32,317,red)])
        disk(317,32,red,1)
        if not far:
            profile([(39.5,281,gold),(39.5,283,gold)])
            profile([(31,314,cream),(35,309,cream),(35,280,cream),(34,276,gold),(38,276,red)])
            disk(313,32,cream,2)
            for k in range(24):
                a=tau*k/24
                box(p(39*cos(a),39*sin(a),297),p(1.6,2,21),'#d45834',(0,0,a))
            for k in range(6):
                a=tau*k/6
                ball(p(10*cos(a),10*sin(a),318),p(7,4,1),cream,(0,0,a),8)
            disk(318,4,gold,1)
    anchor('FlaskGrip',p(100,0,165))
    anchor('FlaskMouth',p(0,0,286))
    collider(p(23.5,0,160),p(163,116,320))

def register():
    asset('vat-pham','binh-thuy-boc-may','Bình thủy bọc mây nắp hoa',flask)
