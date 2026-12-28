from kit import *

def lamp(far,silk):
    n=10 if far else 24
    def disc(z,h,r,color,r2=None):
        rod((0,0,z),(0,0,z+h),r,color,n,r2)
    gold='#dea951'
    wood='#573127'
    disc(.44,.04,.095,wood)
    disc(.34,.1,.012,wood)
    disc(.315,.025,.078,gold)
    profile=[(.065,.075),(.11,.16),(.19,.199),(.265,.163),(.315,.075)] if silk else [(.12,.238),(.145,.24),(.295,.107),(.315,.075)]
    with part('Glow',(0,0,0)):
        for (z,r),(h,b) in zip(profile,profile[1:]):
            disc(z,h-z,r,'#fb8c46' if silk else '#ffe7b7',b)
    if not far:
        for j in range(12):
            t=j*pi/6
            pts=[(cos(t)*r,sin(t)*r,z) for z,r in profile]
            for u,v in zip(pts,pts[1:]):rod(u,v,.0038,wood if silk else gold,5)
    z,r=profile[0]
    disc(z-.01,.014,r+.003,wood)
    disc(z-.016,.006,r,gold)
    if silk:
        disc(.025,.025,.013,gold)
        disc(0,.032,.021,'#b32926',.008)
    else:
        ball((0,0,.122),(.064,.064,.065),'#ffefca',n=n)
    anchor('Light',(0,0,.09))

def register():
    asset('den','lua-cam','Đèn lồng lụa cam',lambda far: lamp(far,True))
    asset('den','chao-kem','Đèn trần viền đồng',lambda far: lamp(far,False))
