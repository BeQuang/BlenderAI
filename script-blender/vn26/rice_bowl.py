from kit import *

def crockery(far):
    n=12 if far else 36
    glaze,blue,ink='#fff8df','#225c9e','#143c6b'
    profile=[(.026,0),(.028,.007),(.043,.015),(.053,.028),(.061,.047),(.064,.058),(.065,.064),(.061,.064),(.058,.05),(.048,.03),(.036,.019),(.022,.014)]
    verts=[(r*cos(i*tau/n),r*sin(i*tau/n),z) for r,z in profile for i in range(n)]
    for j in range(len(profile)-1):
        faces=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
        mesh(verts,faces,blue if j in (0,4,6) else glaze,n)
    rod((0,0,.001),(0,0,.014),.026,glaze,n,.022)
    if not far:
        for i in range(12):
            for sign in (-1,1):
                a=tau*i/12+sign*.067
                ball((.0576*cos(a),.0576*sin(a),.039),(.0016,.004,.009),ink,(sign*.54,.4,a),n=8)
    with part('Paddle',(-.125,0,.006)):
        ball((-.125,0,.006),(.047,.034,.006),'#dfad69',n=10 if far else 20)
        box((-.22,0,.009),(.133,.021,.011),'#ae6733',bevel=0 if far else .004)
        if not far:
            for i in range(3):
                box((-.267+i*.006,0,.009),(.003,.022,.012),ink)
    collider((0,0,.032),(.13,.13,.064))
    collider((-.183,0,.008),(.21,.068,.016))

def register():
    asset('vat-pham','chen-men-lam-va-com','Chén men lam và vá cơm',crockery)
