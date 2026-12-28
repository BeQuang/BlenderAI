"""Vietnamese pickled garlic and bird's eye chillies. Dimensions in mm."""
from kit import *

def glass(mat,inputs):
    inputs['Alpha'].default_value=.24
    inputs['Roughness'].default_value=.13
    mat.surface_render_method='BLENDED'
    mat.use_backface_culling=True

def jar(far):
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    n=12 if far else 32
    def turn(rows):
        for (r,h,col),(s,z,_) in zip(rows,rows[1:]):
            v=[p(x*d,y*d,t) for d,t in ((r,h),(s,z)) for x,y in circle(n)]
            mesh(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,n if h!=z else 0)
    jade,deep,gold,cream='#258879','#104a47','#ecb65d','#ffedba'
    ice,brine='#b4eeec','#ffbc49'
    rod(p(0,0,0),p(0,0,5),.037,'#86b2a1',n,.042)
    with part('PickleGlass',p(0,0,0)):
        turn([(42,5,brine),(42,80,ice),(42,86,ice),(35,96,ice),(35,104,ice),(32,104,ice),(32,96,ice)])
        rod(p(0,0,79),p(0,0,80),.040,brine,n)
    turn([(41,4,ice),(42,6,ice),(42,7,ice),(40,7,ice)])
    turn([(35,98,ice),(37,99,ice),(37,102,ice),(32,102,ice)])
    if not far:
        for a in (-1.05,1.96):
            for off,h in [(0,68),(.08,49)]:
                x,y=42*cos(a+off),42*sin(a+off)
                rod(p(x,y,19),p(x,y,h),.00065,'#e2ffef',5,.00022)
    # A shallow layer of sliced garlic settled on the bottom.
    if far:
        rod(p(0,0,5),p(0,0,11),.036,'#e7bb76',20,.038)
    else:
        for i in range(13):
            a=i*2.4
            d=29 if i<8 else 13
            ball(p(d*cos(a),d*sin(a),9),p(9,12,4),cream if i%3 else '#f4d298',(0,0,a),8)
    # Tangential rows of curved peppers interleaved with ivory garlic cloves.
    for row in ((0,2) if far else range(3)):
        for i in range(6):
            a=tau*i/6+.41*row
            def at(u,r,z):return p(r*cos(a)-u*sin(a),r*sin(a)+u*cos(a),z)
            z=(24+row*20) if far else 21+row*23
            if (i+row)%2:
                ball(at(0,29,z),p(8,14,14) if far else p(8,12,8),cream,(.27,-.22,a),10)
                if not far:
                    rod(at(6,29,z+2),at(12,28,z+8),.005,cream,8,.001)
            else:
                red=['#db2617','#f34c18','#aa160e'][(row+i)%3]
                pts=[at(-13,29,z-7),at(-4,31,z-3),at(8,31,z+5)]
                rod(pts[0],pts[1],.0007,red,9,.005)
                rod(pts[1],pts[2],.005,red,9,.0056)
                rod(pts[2],at(12,30,z+7),.0056,'#557825',8,.002)
                if not far:rod(at(12,30,z+7),at(15,29,z+10),.0016,'#718734',6,.0009)
    for i in range(2 if far else 9):
        a=i*2.4
        ball(p(14*cos(a),14*sin(a),69-i*5),p(9,11,7),cream if i%3 else '#bc2316',(0,.24,a),8)
    with part('PickleLid',p(0,0,104)):
        rows=[(38,103,deep),(39,106,gold),(39,108,jade),(38,112,jade),(32,115,deep),
              (30,115,gold),(28,115,jade),(10,117,deep),(8,120,gold),(12,124,jade),(11,128,jade),(7,130,jade)]
        turn([rows[i] for i in (0,1,3,7,8,9,11)] if far else rows)
        rod(p(0,0,104),p(0,0,105),.038,deep,n)
        rod(p(0,0,129),p(0,0,130),.007,gold,n)
        if not far:
            for i in range(12):
                a=tau*i/12
                ball(p(21*cos(a),21*sin(a),115.95),p(4,1.6,.65),cream,(0,.115,a+.45),8)
    anchor('PickleGrip',p(0,0,125))
    anchor('PickleMouth',p(0,0,104))
    collider(p(0,0,65),p(84,84,130))
    return {'finishes':{'PickleGlass':glass}}

def register():
    asset('vat-pham','hu-toi-ot-ngam','Hũ tỏi ớt ngâm',jar)
