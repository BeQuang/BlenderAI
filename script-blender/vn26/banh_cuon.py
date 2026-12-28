"""A single serving for the existing 254 mm dining plates."""
from kit import *
from random import Random

def breakfast(far):
    rng=Random(154)
    n=14 if far else 24
    # Banana leaf liner, with a folded edge and alternating veins.
    r=.112
    rod((0,0,0),(0,0,.002),r,'#487242',n)
    if not far:
        for i in range(-6,7):
            y=i*.015
            x=sqrt((r-.003)**2-(y+.015)**2)*.93
            for sign in (-1,1):
                rod((0,y,.002),(sign*x,y+.015,.002),.00065,'#68954b',4)
    # Irregular flattened rice rolls, pinched at both ends.
    for i in range(4):
        y=-.036+i*.029
        x=-.024+.003*sin(2*i)
        length=[.061,.071,.069,.057][i]
        anchor('Tip'+str(i),(x+length,y,.013))
        with part('Roll'+str(i),(x,y,.013)):
            count=6 if far else 12
            sections=[(-1,.65),(-.86,1),(0,.97),(.85,1),(1,.7)]
            verts=[]
            for u,scale in sections:
                for j in range(count):
                    t=tau*j/count
                    verts.append((x+length*u+rng.uniform(-.001,.001),
                                  y+.0145*scale*cos(t)+.002*sin(u*4+i),
                                  .013+.010*scale*sin(t)+rng.uniform(-.0007,.0007)))
            faces=[(k*count+j,k*count+(j+1)%count,(k+1)*count+(j+1)%count,(k+1)*count+j)
                   for k in range(4) for j in range(count)]
            mesh(verts,faces,['#fff4d9','#f1e6cd'][i%2],len(faces))
            mesh(verts,[tuple(reversed(range(count))),tuple(range(count*4,count*5))],'#96613c')
            if not far:
                for sign in (-1,1):
                    for j in (-1,1):
                        ball((x+sign*length,y+j*.004,.013),(.0017,.003,.0026),'#583527',n=5)
            for j in range(2 if far else 10):
                # Curved fried shallot strips with thin tapered ends.
                cx=x+rng.uniform(-.045,.045)
                cy=y+rng.uniform(-.008,.008)
                angle=rng.random()*tau
                z=.0233-.002*abs(cy-y)/.008
                sections=2 if far else 4
                verts=[]
                for k in range(sections+1):
                    a=angle+2.4*k/sections
                    width=.0006+.0013*sin(pi*k/sections)
                    for d,h in [(.006-width,0),(.006,.002),(.006+width,0)]:
                        verts.append((cx+d*cos(a),cy+d*sin(a),z+h+.001*sin(a)))
                faces=[(j,j+1,j+4,j+3) for k in range(sections) for j in (3*k,3*k+1)]
                mesh(verts,faces,rng.choice(['#aa4f19','#da862e','#c06922']))
    # Three overlapping pork sausage slices with pepper flecks.
    for i in range(3):
        x,y,z=.071+.004*i,-.025+.026*i,.003+i*.006
        rod((x,y,z),(x,y,z+.006),.023,'#bb8059',n)
        rod((x,y,z+.006),(x,y,z+.0066),.021,'#f2c9a5',n)
        if not far:
            for j in range(6):
                a=tau*j/6
                rod((x+.014*cos(a),y+.014*sin(a),z+.0066),(x+.014*cos(a),y+.014*sin(a),z+.0069),.001,'#905333',5)
    # Mint and coriander.
    for x,y in [(-.045,.074),(.014,.079),(-.063,-.057)]:
        for i in range(3):
            a=i*2.1+x*20
            ball((x+.011*cos(a),y+.011*sin(a),.009+i*.003),(.016,.007,.004),
                 ['#418b45','#76a947','#306b32'][i],(0,-.23,a),n=6)
    # Cobalt rim, amber dipping sauce, chilli and garlic.
    x,y=.023,-.075
    anchor('Sauce',(x,y,.0305))
    rod((x,y,.002),(x,y,.028),.019,'#fff4de',n,.032)
    rod((x,y,.027),(x,y,.03),.032,'#246398',n)
    rod((x,y,.03),(x,y,.0305),.029,'#d47a29',n)
    for i in range(4 if far else 11):
        a=i*2.4
        d=.006+.012*(i%3)/2
        box((x+d*cos(a),y+d*sin(a),.031),(.006,.003,.0018),'#c52717' if i%2 else '#ffe4a0',rot=(0,0,a))
    collider((0,0,.016),(.224,.224,.032))

def register():
    asset('mon-an','banh-cuon-cha-lua','Bánh cuốn chả lụa',breakfast)
