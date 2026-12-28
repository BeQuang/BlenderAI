"""Bộ thớt gỗ và chanh thái lát. Đơn vị thiết kế mm."""
import sys
from pathlib import Path
if __name__=="__main__":sys.path.insert(0,str(Path(__file__).parent))
from kit import *

from contextlib import nullcontext

def build_board(far,interactive=False):
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    def disk(x,y,z,r,h,col,n=32,end=None):
        rod(p(x,y,z),p(x,y,z+h),r*.001,col,n,None if end is None else end*.001)
    # Rounded edge and turned groove around the side.
    profile=[(0,3,110,115,'#874126'),(3,11,115,115,'#ae5c31'),
                          (14,2,115,115,'#793b21'),(16,5,115,115,'#b96537'),(21,3,115,111,'#d89250')]
    if far:profile=[(0,24,115,115,'#d89250')]
    for z,h,r,end,col in profile:
        disk(0,0,z,r,h,col,48,end)
    if not far:
        for j in range(-9,10):
            y=j*11
            span=sqrt(108**2-y*y)
            v=[]
            for k in range(21):
                x=span*(k/10-1)
                bend=2.4*sin(.052*x+j*.37)+1.7*sin(x*.081+j)
                for side in (-1,1):
                    v.append(p(x,y+bend+side*(.38+.3*cos(x*.14-j)),24.15))
            mesh(v,[(i,i+2,i+3,i+1) for i in range(0,40,2)],'#bd713d' if j%3 else '#e8aa6d')
    # Paring knife, with the spine resting a little above the board.
    def slab(points,z,h,col,tilt=False):
        n=len(points)
        verts=[p(x,y,t+((x-7)*7.8/106 if tilt else 0)) for t in (z,z+h) for x,y in points]
        mesh(verts,[tuple(reversed(range(n))),tuple(range(n,2*n))]+
             [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],col)
    slab([(-99,-24),(-68,-36),(-44,-39),(10,-39),(10,-15),(-60,-15)],32,2,'#a5b9c4',True)
    slab([(-99,-24),(-68,-36),(-44,-39),(6,-39),(6,-34),(-43,-34),(-68,-32)],34,.3,'#eff7fa',True)
    slab([(7,-37),(32,-36),(82,-39),(98,-35),(98,-18),(84,-15),(33,-18),(7,-15)],24.2,17.6,'#693321')
    box(p(11,-26,33),p(10,24,17.6),'#c5cdd0',bevel=.002)
    for x in (26,57,86):disk(x,-27,41.8,2.6,.45,'#f0c785',12)
    anchor('KnifeGrip',p(56,-27,33))
    # Lime half and two slices, including pith, pulp and radial membranes.
    for x,y,h,r in [(-53,27,6,26),(-11,58,8,24),(46,32,25,27)]:
        pivot=part('LimeSlice',p(x,y,27.7)) if interactive and not far and x==-53 else nullcontext()
        with pivot:
            z=24.2+h
            if far:
                disk(x,y,24.2,r,h,'#528717',20)
                disk(x,y,z,r-3,.9,'#c5d956',20)
                continue
            if h>10:
                disk(x,y,24.2,10,10,'#508127',28,23)
                disk(x,y,34.2,23,h-10,'#76a82b',28,r)
            else:disk(x,y,24.2,r,h,'#528717',28)
            disk(x,y,z,r-2,.45,'#fff2bd',28)
            for k in range(9):
                a=k*tau/9+x
                points=[(x+3*cos(a+.34),y+3*sin(a+.34))]
                for i in range(5):
                    t=a+.035+i*.156
                    points.append((x+(r-4)*cos(t),y+(r-4)*sin(t)))
                slab(points,z+.45,.55,'#c0d950' if k%2 else '#d4e474')
    anchor('BoardTop',p(0,0,24))
    collider(p(0,0,25.1),p(230,230,50.2))

def register():
    asset('vat-pham','thot-go-dao-chanh','Thớt gỗ tròn, dao và chanh thái lát',build_board)

# Blender -b --factory-startup -P script-blender/vn26/lime_board.py
if __name__=='__main__':
    bpy.context.preferences.filepaths.save_version=0
    asset('vat-pham','thot-go-dao-chanh','Thot go - LimeSlice',lambda far:build_board(far,True))
    for far in (False,True):
        build('vat-pham/thot-go-dao-chanh',far,'tham-quan-bep')
