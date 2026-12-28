"""Tabletop tissue bin, dimensions in metres."""
from kit import *

def build_bin(far):
    n=12 if far else 32
    jade,deep,brass,ivory='#176260','#10373b','#ecb75e','#fff0cf'
    def turn(profile):
        for (r,z,col),(r2,z2,_) in zip(profile,profile[1:]):
            verts=[(d*cos(i*tau/n),d*sin(i*tau/n),h) for d,h in [(r,z),(r2,z2)] for i in range(n)]
            faces=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
            mesh(verts,faces,col,n)
    rod((0,0,0),(0,0,.009),.048,deep,n)
    turn([(.048,.005,brass),(.052,.009,jade),(.061,.121,deep),
          (.064,.124,brass),(.064,.129,ivory),(.057,.129,deep),(.045,.009,deep)])
    if not far:
        for j in range(12):
            a=tau*j/12
            def point(d,h):
                r=.052+.009*(h-.009)/.112+.00035
                return (r*cos(a+d),r*sin(a+d),h)
            # Inlaid gold and ivory lozenges.
            for z,size,col in [(.032,.011,brass),(.048,.004,ivory)]:
                mesh([point(0,z-size),point(.085,z),point(0,z+size),point(-.085,z)],[(0,1,2,3)],col)
    pivot=(0,-.062,.132)
    rod((-.024,-.062,.132),(.024,-.062,.132),.005,brass,10)
    box((0,-.059,.124),(.028,.009,.016),deep)
    with part('Lid',pivot):
        rod((0,0,.130),(0,0,.135),.064,deep,n)
        rod((0,0,.135),(0,0,.144),.063,jade,n,.052)
        rod((0,0,.144),(0,0,.146),.052,brass,n)
        rod((0,0,.146),(0,0,.147),.049,jade,n)
        for sign in (-1,1):
            box((sign*.018,0,.151),(.006,.009,.012),brass)
        box((0,0,.158),(.047,.012,.008),'#ae5930',bevel=.002)
    anchor('Opening',(0,0,.13))
    collider((0,0,.065),(.128,.128,.13))

def register():
    asset('vat-pham','thung-khan-de-ban','Thùng khăn giấy để bàn',build_bin)
