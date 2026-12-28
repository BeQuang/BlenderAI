from kit import *

def teacup(far):
    red,cream,gold='#ae3126','#ffedc4','#edaf45'
    n=12 if far else 32
    def profile(rows):
        for (r,z,col),(rr,zz,_) in zip(rows,rows[1:]):
            v=[(d*cos(tau*i/n),d*sin(tau*i/n),h) for d,h in [(r,z),(rr,zz)] for i in range(n)]
            mesh(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,n)
    rod((0,0,0),(0,0,.005),.036,cream,n)
    profile([(.036,0,cream),(.063,.008,red),(.065,.013,gold),(.062,.013,cream),(.036,.005,cream)])
    with part('Cup',(0,0,0)):
        rod((0,0,.005),(0,0,.014),.024,red,n)
        profile([(.024,.01,cream),(.034,.024,cream),(.04,.055,red),(.041,.063,gold),
                 (.041,.066,cream),(.037,.066,cream),(.03,.025,cream),(.024,.014,cream)])
        rod((0,0,.014),(0,0,.015),.024,cream,n)
        m=6 if far else 14
        def loop(i):
            t=-pi/2+pi*i/m
            return (.034+.025*cos(t),0,.041+.017*sin(t))
        for i in range(m):
            rod(loop(i),loop(i+1),.004,red,6 if far else 8)
        if not far:
            for k in range(5):
                a=k*tau/5
                ball((.008*cos(a),-.0365-.0015*sin(a),.039+.008*sin(a)),(.005,.0015,.005),red,n=8)
            ball((0,-.037,.039),(.004,.002,.004),gold,n=8)
    anchor('Fill',(0,0,.056))
    collider((0,0,.033),(.13,.13,.066))

def register():
    asset('vat-pham','tach-tra-hoa-mai','Tách trà hoa mai và đĩa lót',teacup)
