"""Đèn học sen ngọc. Kích thước thiết kế theo mm."""
import sys
from pathlib import Path
if __name__=='__main__':
    sys.path.insert(0,str(Path(__file__).parent))
from kit import *

def diffuser(mat,inputs):
    inputs['Roughness'].default_value=.43

def study(far,interactive=False):
    jade,ink,sea,gold,milk='#167766','#113e41','#47ac91','#dc9b48','#ffedc9'
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    def post(x,y,z,h,r,c,r2=None):
        rod(p(x,y,z),p(x,y,z+h),r*.001,c,32,None if r2 is None else r2*.001)
    post(0,0,0,6,79,ink)
    post(0,0,6,11,82,jade,78)
    post(0,0,17,3,78,gold,76)
    post(0,0,20,9,76,jade,48)
    post(0,0,29,25,23,ink,19)
    post(0,0,53,6,21,gold)
    post(0,51,25,5,13,ink)
    if interactive and not far:
        with part('StudySwitch',p(0,51,30)):
            post(0,51,30,5,10,milk)
            # Inlaid power icon, facing the chair.
            points=[]
            for i in range(21):
                t=.58+(tau-1.16)*i/20
                for r in (4.4,5.8):
                    points.append(p(r*sin(t),51-r*cos(t),35.12))
            mesh(points,[(i,i+1,i+3,i+2) for i in range(0,40,2)],ink)
            box(p(0,47.4,35.12),p(1.5,6,.15),ink)
    else:
        post(0,51,30,5,10,milk)
    # Paired links around brass hinge pins.
    for y in (-10,10):
        rod(p(0,y,57),p(46,y,263),.008,jade,12)
        rod(p(46,y,263),p(-139,y,435),.008,jade,12)
    for x,z in [(0,57),(46,263),(-139,435)]:
        rod(p(x,-17,z),p(x,17,z),.017,ink,20)
        rod(p(x,-20,z),p(x,20,z),.009,gold,16)
    if not far:
        rod(p(0,0,95),p(28,0,255),.003,gold,10)
        rod(p(28,0,255),p(-124,0,411),.003,gold,10)
    post(-139,0,402,29,20,ink)
    post(-139,0,396,8,25,gold)
    # Fluted bell with eight alternating petal panels and a rolled rim.
    n=16 if far else 64
    rings=[]
    for radius,z,fold in [(23,398,0),(43,389,1),(64,366,3),(80,326,4),(82,321,4),(77,320,4),(64,351,2)]:
        ring=[]
        for j in range(n):
            t=tau*j/n
            d=radius+fold*cos(8*t)
            ring.append(p(-139+d*cos(t),d*sin(t),z))
        rings.append(ring)
    for k,(a,b) in enumerate(zip(rings,rings[1:])):
        for j in range(n):
            h=(j+1)%n
            col=gold if k in (3,4) else milk if k==5 else sea if (j*16//n)%2 else jade
            mesh([a[j],b[j],b[h],a[h]],[(0,1,2,3)],col)
    with part('StudyGlow',p(-139,0,351)):
        post(-139,0,349,4,65,milk)
    anchor('StudyLight',p(-139,0,315))
    anchor('StudyAim',p(-196,86,0))
    collider(p(-73,0,226),p(310,172,452))
    return {'finishes':{'StudyGlow':diffuser}}

def register():
    asset('den','den-hoc-sen-ngoc','Đèn học sen ngọc',study)

# Keep the original catalog asset unchanged when building the interactive lamp.
if __name__=='__main__':
    bpy.context.preferences.filepaths.save_version=0
    asset('den','den-hoc-sen-ngoc','Đèn học sen ngọc có công tắc',lambda far:study(far,True))
    for far in (False,True):
        build('den/den-hoc-sen-ngoc',far,'tham-quan-bep')
