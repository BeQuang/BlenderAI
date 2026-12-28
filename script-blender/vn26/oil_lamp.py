"""Đèn dầu hột vịt men ngọc. Kích thước thiết kế tính bằng mm."""
from kit import *

def glass(mat,inputs):
    inputs['Alpha'].default_value=.21
    inputs['Roughness'].default_value=.12
    mat.surface_render_method='BLENDED'
    mat.use_backface_culling=False

def fire(mat,inputs):
    inputs['Emission Color'].default_value=(1,.28,.018,1)
    inputs['Emission Strength'].default_value=1.6

def oil_lamp(far):
    jade,sea,ink='#35847a','#81c8af','#113f42'
    brass,gold,bronze='#b47132','#ffd277','#683f23'
    milk='#fff2bf'
    def p(x,y,z):return (x*.001,y*.001,z*.001)
    def lathe(rows,n):
        for (r,h,col),(s,z,_) in zip(rows,rows[1:]):
            v=[p(x*d,y*d,t) for d,t in [(r,h),(s,z)] for x,y in circle(n)]
            mesh(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,n if h!=z else 0)
    n=12 if far else 36
    rod(p(0,0,0),p(0,0,4),.047,ink,24 if far else n)
    rows=[(47,3,brass),(50,6,gold),(50,9,jade),(43,13,jade),(22,21,ink),
          (18,27,gold),(18,31,jade),(35,37,jade),(48,48,sea),(52,57,sea),
          (52,68,sea),(48,77,jade),(33,85,ink),(20,88,gold),(21,93,bronze),
          (19,96,brass),(27,101,bronze),(28,109,gold),(29,112,brass),(25,112,bronze),(24,103,bronze)]
    lathe([rows[i] for i in (0,1,2,5,7,8,9,10,11,13,15,16,18,20)] if far else rows,n)
    rod(p(0,0,102),p(0,0,104),.025,bronze,n)
    rod(p(0,0,104),p(0,0,117),.011,brass,18,.007)
    rod(p(0,0,116),p(0,0,122),.004,'#302226',10)
    rod(p(0,0,97),p(36,0,97),.0025,bronze,10)
    rod(p(34,0,97),p(39,0,97),.009,brass,16)
    if not far:
        for k in range(18):
            a=tau*k/18
            def at(d,z,t=0):return p(d*cos(a+t),d*sin(a+t),z)
            for j in [-1,0,1]:
                m=j*.07
                mesh([at(52.6,56),at(52.6,62,m+.042),at(52.6,69-abs(j)*3,m*1.6),at(52.6,62,m-.042)],[(0,1,2,3)],ink if j else milk)
            rod(at(26,105),at(28,105),.0016,'#291c19',6)
            rod(p(34,9*cos(a),97+9*sin(a)),p(39,9*cos(a),97+9*sin(a)),.00065,gold,5)
        for z,r in [(55,51.8),(70,51.8),(92,21.4)]:
            rod(p(0,0,z),p(0,0,z+1.5),r*.001,gold,n)
    with part('Chimney',(0,0,0)):
        ice='#bceaf2'
        rows=[(24,106,ice),(24,113,ice),(34,128,ice),(37,143,ice),(35,158,ice),
              (25,175,ice),(19,189,ice),(18,226,ice),(20,232,ice),(18,232,ice),(17,226,ice)]
        lathe([rows[i] for i in (0,3,6,8,9)] if far else rows,n)
    with part('Flame',p(0,0,121)):
        lathe([(2,120,'#ff6415'),(7,127,'#ffb62a'),(5,137,milk),(.15,153,milk)],8 if far else 14)
    anchor('Wick',p(0,0,135))
    collider(p(0,0,116),p(104,104,232))
    return {'finishes':{'Chimney':glass,'Flame':fire}}

def register():
    asset('den','den-dau-hot-vit','Đèn dầu hột vịt men ngọc',oil_lamp)
