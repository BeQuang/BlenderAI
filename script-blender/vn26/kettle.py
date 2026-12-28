from kit import *

def kettle(far):
    red,cream,coal,gold='#ae3126','#ffedc4','#253038','#edaf45'
    n=12 if far else 36
    def lathe(profile,color):
        verts=[(r*cos(i*tau/n),r*sin(i*tau/n),z) for r,z in profile for i in range(n)]
        faces=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)
               for j in range(len(profile)-1) for i in range(n)]
        mesh(verts,faces,color,len(faces))
    rod((0,0,0),(0,0,.008),.083,coal,n)
    lathe([(.082,.006),(.099,.018),(.108,.045),(.106,.08),(.094,.107),(.068,.133),(.062,.137)],red)
    lathe([(.063,.135),(.068,.139),(.061,.144),(.034,.153),(.009,.154)],cream)
    rod((0,0,.153),(0,0,.169),.012,coal,n,.019)
    if not far:
        lathe([(.106,.037),(.107,.04)],gold)
        lathe([(.101,.094),(.1,.097)],cream)
        for a in (-pi/2,pi/2):
            for k in range(5):
                t=k*tau/5
                ball((.014*cos(t),.107*sin(a),.069+.014*sin(t)),(.009,.002,.009),cream,n=8)
            ball((0,.108*sin(a),.069),(.007,.003,.007),gold,n=8)
    m=6 if far else 16
    for i in range(m):
        def point(t):return (.088*cos(t),0,.115+.127*sin(t))
        grip=.22<(i+.5)/m<.78
        rod(point(i*pi/m),point((i+1)*pi/m),.013 if grip else .007,coal if grip else gold,6 if far else 10)
    for x in (-.088,.088):
        ball((x,0,.112),(.012,.015,.015),coal,n=8)
    tip=(-.166,0,.158)
    rod((-.085,0,.061),(-.133,0,.091),.035,red,n,.022)
    rod((-.13,0,.088),tip,.022,red,n,.016)
    rod((-.161,0,.148),tip,.018,cream,n)
    rod(tip,(-.1665,0,.159),.013,coal,n)
    anchor('Steam',tip)
    collider((0,0,.069),(.216,.216,.138))

def register():
    asset('vat-pham','am-men-hoa-mai','Ấm men hoa mai',kettle)
