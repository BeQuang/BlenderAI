"""Quạt nan tre đặt nằm, gốc tại tâm mặt quạt, cán hướng +X."""
from kit import *

def woven_fan(far):
    red,deep,gold,green='#bc3925','#802519','#ffcd6c','#216d60'
    cane,shade='#dea05a','#804326'
    n=20 if far else 64
    # A solid backing closes the seams between the alternating raised strips.
    rod((0,0,.005),(0,0,.010),.121,cane if far else shade,2*n if far else n)
    if not far:
        pitch=.0106
        straw=['#e7a958','#f3c878','#ffe098','#d68d40']
        # Clip the paired twill tiles at the inside of the binding.
        for i in range(-11,12):
            for j in range(-11,12):
                if hypot(i,j)*pitch>.126:continue
                warp=(i-j)%4<2
                k=i if warp else j
                band=abs(k)
                color=green if band==7 else red if band in (4,8) else straw[(k+2*int(warp))%4]
                def point(u,v,z):
                    a,b=(i+u,j+v) if warp else (i-v,j+u)
                    scale=min(pitch,.122/max(.01,hypot(a,b)))/sqrt(2)
                    return ((a-b)*scale,(a+b)*scale,z)
                # The narrow shadow along one edge separates adjacent bamboo strips.
                if min(hypot(i+a,j+b) for a in [-.5,.5] for b in [-.5,.5])*pitch>=.121:continue
                v=[point(u,w,z) for w,z in [(-.5,.0102),(-.37,.011),(.465,.0108)] for u in [-.5,.5]]
                mesh(v[:4],[(0,1,3,2)],shade if band in (4,7,8) else '#ba7535')
                mesh(v[2:],[(0,1,3,2)],color)
    else:
        for r,c in [(.095,green),(.085,gold),(.059,red),(.05,cane)]:
            z=.0101+(.1-r)*.01
            mesh([(r*cos(a*pi/2),r*sin(a*pi/2),z) for a in range(4)],[(0,1,2,3)],c)
    # Rolled cloth binding, with gold stitches around the perimeter.
    profile=[(.116,.0117),(.123,.012),(.126,.009),(.126,.005),(.122,.002),(.116,.004)]
    if far:profile=[(.115,.012),(.126,.012),(.126,.003),(.115,.003)]
    for j,((r,z),(rr,zz)) in enumerate(zip(profile,profile[1:]+profile[:1])):
        v=[(d*x,d*y,h) for d,h in [(r,z),(rr,zz)] for x,y in circle(n)]
        for i in range(n):
            color=gold if not far and j==0 and i%4==0 else red if j<3 else deep
            mesh([v[i],v[(i+1)%n],v[n+(i+1)%n],v[n+i]],[(0,3,2,1)],color)
    # Bamboo grip and split reinforcement at the neck.
    rod((.119,0,.008),(.284,0,.008),.007,cane,12,.0075)
    for x,r,c in [(.122,.008,deep),(.131,.008,gold),(.14,.008,red),(.262,.008,green),(.271,.008,gold),(.28,.008,deep)]:
        rod((x,0,.008),(x+.009,0,.008),r,c,12)
    if not far:
        for sign in [-1,1]:
            rod((.067,sign*.022,.012),(.13,0,.012),.002,gold,8,.003)
        for x in [.124,.127,.141,.144,.264,.267,.282,.285]:
            rod((x,0,.0082),(x+.001,0,.0082),.0082,shade,12)
        rod((.152,0,.015),(.254,0,.0154),.0007,gold,6)
    anchor('FanGrip',(.213,0,.008))
    collider((.0815,0,.008),(.415,.252,.017))

def register():
    asset('vat-pham','quat-nan-tre','Quạt nan tre đan viền son',woven_fan)
