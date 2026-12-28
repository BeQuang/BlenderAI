"""Chuyển động theo vòng ở 24 fps. Thú nuôi đi 1–25, ăn 25–49, nằm 49–73, dậy 73–97."""
from kit import *
from math import pi, tau, sin, cos, atan2
from random import Random
S=(-1,1)
coal='272628'; ivory='F5EBD4'; pink='DB876B'; horn='C9AA74'; rust='A8522A'
orange='DB8023'; gold='EDB639'; red='B42425'; sky='80B5CA'
wood='that-go-mau.jpg'; bark='that-vo-mau.jpg'; stone='8F9692'; rope='BF995D'
leaf=['386443','69943F','39805A','83A741','275547']

def mammal(k,far):
    scale=[1,.641,.724,.645][k]
    pig=k==2; goat=k==3; calf=k==1
    coat=['AB5728','CD8550','F2B092','E6D6B6'][k]
    light=['D48649','EDB780','FFCEB9','F5E9D3'][k]
    dark=['663425','835036','CA695A','654126'][k]
    z=.717 if pig else .994
    w=.361 if not goat else .252
    bend=.281 if pig else (.441 if not calf and not goat else .538)
    def v(p): return tuple(a*scale for a in p)
    def oval(p,r,c,rx=0,ry=0,rz=0,n=12): ball(v(p),v(r),c,(rx,ry,rz),n=n)
    def limb(a,b,r,t,c,n=9): rod(v(a),v(b),r*scale,c,n,t*scale)
    def keys(label,walk_axis=0,bow=0,fold=0,swish=0):
        frames=[]
        for j in range(0,97,3 if not far else 6):
            low=max(0,1-abs(j-72)/24)
            nod=(sin((j-24)*pi/24)**.45 if 24<j<48 else 0)
            a=walk_axis*sin(tau*j/24) if j<24 else 0
            a+=nod*bow+fold*low
            # Lower the chest along the arc of the folding limbs, not linearly.
            dz=-low*low*bend
            if label.startswith('chan_'):
                from kit import data,pivots
                _,py,pz=pivots[label]
                floor=min((p[1]-py)*sin(a)+(p[2]-pz)*cos(a)+pz for p in data[label][0])
                dz=-floor/scale+.007
                if j<24: dz+=.044*max(0,-walk_axis*cos(tau*j/24)/.287)*sin(tau*j/12)**2
            frames.append((j+1,(a,swish*sin(j*tau/24),0),v((0,0,dz))))
        animate(label,frames)
    with part('lung',(0,0,scale*z)):
        oval((0,0,z),(w,.887,.397 if not pig else .425),coat,n=16)
        oval((0,-.421,z+.034),(w*.92,.412,.398),coat)
        oval((0,.49,z+.019),(w*.955,.413,.394),coat)
        oval((0,.01,z-.181),(w*.846,.693,.243),light)
        if not far and not pig:
            oval((0,-.353,z+.335),(.212,.241,.139),coat)
            for s in S:
                oval((s*w*.94,-.064,z+.044),(.032,.216,.166),light,.42)
                oval((s*w*.87,.194,z+.07),(.037,.144,.097),light,-.54)
            if not calf and not goat:
                oval((0,.399,.686),(.187,.24,.165),pink)
                for s in S:
                    for d in S: limb((s*.079,.393+d*.07,.558),(s*.084,.393+d*.079,.462),.023,.016,pink)
    keys('lung')
    for s in S:
        for d in S:
            x=w*s*.61; y=.498*d; sign=1 if d>0 else -1
            name='chan_%s_%s'%(s,d)
            with part(name,v((x,y,z))):
                knee=(x,y+(.108 if d>0 else -.025),z*.451)
                ankle=(x,y+.046,.147)
                oval((x,y,z*.824),(.134 if goat else .164,.205,z*.303),coat,-.157*d)
                limb((x,y,z*.81),knee,.122,.079,coat)
                limb(knee,ankle,.072,.049,light,8)
                oval(knee,(.077,.077,.086),coat,n=8)
                oval((x,y+.02,.099),(.067,.082,.076),dark,n=8)
                if far: oval((x,y,.057),(.082,.115,.058),coal,n=8)
                else:
                    for a in S: oval((x+a*.038,y-.009,.055),(.043,.101,.055),coal,-.05,n=8)
            keys(name,walk_axis=.287*d*s,fold=-sign*(1.182 if calf or goat else 1.055))
    with part('duoi',v((0,.788,z+.136))):
        if pig:
            for j in range(12):
                def p(i): return (.078*sin(i*.631),.824+i*.014,z+.185-.073*cos(i*.631))
                limb(p(j),p(j+1),.019,.018,dark,5)
        elif goat:
            oval((0,.894,z+.252),(.069,.075,.208),dark,-.69)
        else:
            limb((0,.766,z+.214),(0,.956,z-.16),.045,.025,coat)
            limb((0,.956,z-.16),(0,.946,z-.49),.026,.022,coat)
            oval((0,.951,z-.53),(.05,.055,.134),dark)
    keys('duoi',swish=.269,fold=.649)
    pivot=(0,-.46,z)
    with part('dau',v(pivot)):
        a=z+(.103 if pig else .335)
        y=-.997 if pig else -1.126
        limb((0,-.504,z+.021),(0,y+.129,a),.279,.172,coat,12)
        oval((0,y,a),(.242 if pig else .203,.261,.259),coat,-.318,n=14)
        oval((0,y-.167,a-.069),(.167,.237,.167),light,.483)
        oval((0,y-.337,a-.147),(.156,.088,.109),pink if pig else dark,.207)
        if not pig:
            oval((0,y-.242,a-.214),(.13,.166,.063),light,.247)
            oval((0,y-.237,a+.067),(.056,.039,.154),ivory,.45)
        if goat: limb((0,y-.255,a-.223),(0,y-.157,a-.437),.073,.004,dark)
        for s in S:
            oval((s*.067,y-.411,a-.134),(.034,.022,.024),coal,n=8)
            oval((s*.168,y-.145,a+.038),(.044,.033,.039),coal,n=10)
            if not far: oval((s*.19,y-.164,a+.053),(.012,.01,.012),ivory,n=7)
            if pig:
                oval((s*.171,y+.021,a+.208),(.116,.068,.184),coat,.24,s*.558)
                oval((s*.182,y-.019,a+.225),(.088,.047,.129),dark,.24,s*.558)
            else:
                oval((s*.286,y+.066,a+.115),(.192,.067,.074),coat,0,s*(.524 if goat else .168))
                if not far: oval((s*.298,y+.018,a+.113),(.129,.024,.042),pink,0,s*.166)
                if not calf:
                    tip=(s*.242,y+.287,a+.49) if goat else (s*.329,y+.147,a+.324)
                    p=(s*.195,y+.102,a+.261)
                    limb((s*.115,y+.041,a+.144),p,.067,.042,horn)
                    limb(p,tip,.044,.006,coal)
    keys('dau',walk_axis=.041,bow=.707 if pig else 1.251,fold=.205)
    collider(v((0,-.147,z*.786)),v((2*w,2.041,z*1.56)))

def avian(k,far):
    duck=k==0; chick=k==1; swallow=k==3; dove=k==4
    scale=[.668,.159,.251,.227,.415][k]
    body=[ivory,'F6C835','9D6A40','21394A','86959D'][k]
    wing=[coal,'FFE08B','765039','1B2E3D','4D5F6B'][k]
    breast=[ivory,'FFDF7F','D4B07C',ivory,'ADBDC1'][k]
    beak=[orange,orange,'50392A',coal,'A15243'][k]
    def v(p): return tuple(x*scale for x in p)
    def oval(p,r,c,rx=0,ry=0,rz=0,n=12): ball(v(p),v(r),c,(rx,ry,rz),n=n)
    def r(a,b,t,b2,c): rod(v(a),v(b),t*scale,c,7,b2*scale)
    z=.422 if duck else .453
    h=.873 if duck else .761
    y=-.423 if duck else -.318
    oval((0,0,z),(.285,.523 if not chick else .341,.264),body,.117,n=16)
    oval((0,-.101,z-.061),(.257,.403 if not chick else .289,.219),breast,-.036)
    if duck: oval((0,-.324,.618),(.15,.152,.319),ivory,.361)
    if dove: oval((0,-.246,.601),(.185,.205,.248),'365A5A',.262)
    if swallow: oval((0,-.36,.636),(.125,.112,.128),rust)
    if not chick:
        for s in S:
            oval((s*.067,.526,.507),(.102,.364 if swallow else .23,.049),wing,.117,0,-s*.17)
    with part('dau',v((0,-.209,.499))):
        q=.26 if chick else .176
        oval((0,y,h),(q,q*1.109,q*1.034),body,n=16)
        if duck:
            oval((0,y-.211,h-.061),(.135,.173,.049),beak,.147)
            oval((0,y-.155,h+.056),(.065,.066,.08),red)
        else: r((0,y-q*.87,h-.047),(0,y-q-.12,h-.06),.068,.008,beak)
        for s in S:
            if duck: oval((s*.122,y-.081,h+.017),(.045,.109,.076),red)
            if k==2:
                oval((s*.116,y-.067,h-.015),(.065,.114,.093),ivory)
                oval((s*.166,y-.043,h-.019),(.026,.046,.037),coal)
            x=.166 if duck else q*.838
            oval((s*x,y-q*.564,h+.028),(.032,.033,.035),coal,n=9)
            if not far: oval((s*(x+.019),y-q*.666,h+.042),(.011,.011,.011),ivory,n=6)
    animate('dau',[(1,(0,0,0)),(9,(.201,0,-.09)),(17,(.01,0,.09)),(25,(0,0,0)),(37,(1.294 if duck else 1.409 if chick else .29,0,0)),(49,(0,0,0))])
    for s in S:
        name='canh_'+str(s)
        with part(name,v((s*.181,-.153,z+.081))):
            if k<2:
                oval((s*.223,.033,z+.025),(.089,.361 if duck else .246,.157),wing,.045)
                if not far:
                    for j in range(4): oval((s*.281,.136+j*.047,z+.081-j*.038),(.036,.192,.037),body,.091)
            else:
                oval((s*.441,-.065,z+.08),(.341,.231,.066),wing,0,0,.19*s)
                for j in range(4 if far else 8):
                    i=j*(2 if far else 1)
                    oval((s*(.74-.024*i),-.049+i*.043,z+.084),(.424-.026*i,.083,.034),wing if i%2 else body,0,0,s*(.103+.08*i),8)
        a=.079 if k<2 else .963
        animate(name,[(1+j*3,(0,a*s*sin(tau*j/4),0)) for j in range(17)])
        p='chan_'+str(s)
        with part(p,v((s*.115,0,.267))):
            r((s*.115,0,.286),(s*.115,.051,.032),.026,.022,beak)
            if duck: oval((s*.115,-.054,.027),(.108,.146,.027),beak,n=8)
            else:
                for j in [-1,0,1]: r((s*.115,.048,.025),(s*.115+j*.072,-.108,.015),.018,.008,orange)
        stride=[]
        for j in range(17):
            a=s*.541*sin(tau*j/8) if k<2 else -.63
            stride.append((1+j*3,(a,0,0),v((0,0,max(0,a)*(.099 if duck else .041)))))
        animate(p,stride)

def insect(k,far):
    dragon=k==0
    for i in range(7):
        ball((0,-.019+i*.008,.014),(.0041,.006,.0045),('217F98' if dragon else coal) if i%2 else '163F4A',n=8)
    for s in S:
        ball((.0038*s,-.026,.015),(.0048,.005,.0048),sea_eye if dragon else coal,n=9)
        for j in range(3): rod((.002*s,-.01+j*.006,.014),(.014*s,-.013+j*.008,.001),.00081,coal,5)
        if not dragon: rod((.002*s,-.026,.017),(.011*s,-.043,.024),.00062,coal,5)
        name='canh_'+str(s)
        with part(name,(s*.003,-.009,.018)):
            for j in range(2):
                x=.026*s; y=-.014+j*(.015 if dragon else .027)
                a=s*(j-.5)*.536
                r=(.026,.006 if dragon else .017,.0016)
                ball((x,y,.018),r,'A2D4D4' if dragon else coal,(0,0,a),n=12)
                if not far:
                    ball((x,y,.019),(.019,r[1]*.791,.0012),'D6EEEA' if dragon else orange,(0,0,a),n=10)
                    for i in range(3):
                        x1=x+.017*s
                        ball((x1,y+(j-.5)*.009+(i-1)*r[1]*.36,.0202),(.0012,.0012,.00055),ivory,n=6)
        animate(name,[(j*2+1,(0,s*.832*sin(j*pi/2),0)) for j in range(9)])

sea_eye='267374'
def reptile(k,far):
    frog=k==0
    c='6C9438' if frog else '9F8550'
    s2='C6C36A'; c2='475D2F'
    ball((0,0,.044),(.046 if frog else .029,.068 if frog else .091,.037 if frog else .023),c)
    ball((0,-.021,.026),(.041 if frog else .024,.054,.022),s2)
    ball((0,-.058,.057),(.052 if frog else .031,.043,.033 if frog else .021),c)
    if not frog:
        with part('duoi',(0,.057,.042)):
            rod((0,.056,.042),(.012,.15,.017),.022,c,8,.012)
            rod((.012,.15,.017),(.045,.238,.009),.012,c,8,.003)
        animate('duoi',[(1+j*6,(0,0,.486*sin(j*pi/2))) for j in range(5)])
    for s in S:
        x=.031 if frog else .021
        ball((s*x,-.074,.08 if frog else .066),(.014,.016,.016),gold,n=10)
        ball((s*x,-.086,.081 if frog else .067),(.009,.007,.009),coal,n=10)
        if not far:
            for j in range(5): ball((s*.014,.014*j-.028,.077 if frog else .061),(.005,.009,.004),c2,n=7)
        for d in S:
            m='chan_%s_%s'%(s,d)
            with part(m,(x*s,d*.038,.037)):
                p=(.067*s,.009 if d==1 else -.023,.03)
                q=(.062*s,.067 if d==1 else -.065,.007)
                rod((x*.62*s,.042*d,.041),p,.022 if frog and d==1 else .011,c,8,.012)
                rod(p,q,.011,c,8,.008)
                for i in [-1,0,1]: rod(q,(s*(.062+.012*i),q[1]-.021,.003),.0033,s2,5)
            animate(m,[(1+j*6,(0,0,d*s*.39*sin(j*pi/2))) for j in range(5)])

def fish(goby,far):
    c='8E7547' if goby else '4C89A3'; c2='C6B073' if goby else 'B3D9DE'
    r=.021 if goby else .011
    ball((0,0,.032),(r,.057,.021 if goby else .014),c,n=14)
    ball((0,-.006,.027),(r*.96,.052,.012),c2)
    if goby: ball((0,-.038,.033),(.024,.027,.021),c)
    for s in S:
        x,y,z,e=(.019,-.049,.041,.0048) if goby else (.0068,-.041,.035,.0033)
        ball((s*x,y,z),(e*.87,e,e),gold,n=10)
        ball((s*(x+.49*e),y-.23*e,z+.16*e),(e*.61,e*.69,e*.67),coal,n=10)
        if not far: ball((s*(x+.89*e),y-.44*e,z+.47*e),(.15*e,)*3,ivory,n=6)
        ball((s*r,-.007,.024),(.005,.019,.009),c2,(0,0,-s*.54),n=8)
        if goby and not far:
            for j in range(4): ball((s*(.021-.0013*j),-.018+.014*j,.037),(.002,.004,.005),'483D24',n=7)
    if not far:
        ball((0,-.064 if goby else -.056,.029),(.011 if goby else .004,.0018,.001),coal,n=10)
    ball((0,.003,.047 if goby else .044),(.002,.021,.011),c,(.28,0,0),n=8)
    with part('duoi',(0,.036,.031)):
        rod((0,.034,.031),(0,.065,.032),.012 if goby else .008,c,8,.004)
        for s in S: ball((0,.071,.032+s*.007),(.003,.015,.006),c,(s*.773,0,0),n=8)
    animate('duoi',[(1+j*4,(0,0,.588*sin(j*pi/2))) for j in range(5)])


def garden(k,far):
    rng=Random(471+k)
    if k==0:
        rod((0,0,0),(.271,0,6.573),.152,bark,12,.094)
        rod((.271,0,6.382),(.298,0,7.271),.122,leaf[1],10,.081)
        if not far:
            for i in range(20):
                z=.37+i*.299
                rod((z*.041,0,z),(z*.041,0,z+.023),.154-i*.0027,stone,8)
        for j in range(8 if far else 12):
            a=j*2.4; d=.431+j*.066
            def pos(t,b=0): return (.293+1.907*t*cos(a)-b*sin(a),1.907*t*sin(a)+b*cos(a),7.195+t*(2.814-1.767*d)-1.819*t*t-abs(b)*.89)
            for p in range(4): rod(pos(p/4),pos((p+1)/4),.042-.008*p,leaf[1],5)
            for s in S:
                for i in range(4 if far else 14):
                    n=4 if far else 14
                    t=.08+.85*i/n
                    tip=pos(t+.18,.421*s*sin(pi*t))
                    mesh([pos(t),pos(t+.104/n*8),tip,pos(t+.15,.315*s*sin(pi*t))],[(0,1,3),(0,3,2),(3,1,0),(2,3,0)],leaf[(j+i)%4])
            if not far and j<7:
                for i in range(5):
                    ball((.28+.183*cos(a),.18*sin(a),6.397-.089*i),(.061,.061,.084),leaf[1] if j%2 else orange,n=7)
        collider((.127,0,3.356),(.283,.283,6.71))
    elif k in [1,2]:
        rod((0,0,0),(.068,0,4.823),.292,bark,11,.118)
        for i in range(10 if far else 15):
            a=2.399*i
            z=2.539+i*.141
            r=2.364-.067*i if k==1 else 2.759-.052*i
            u=r*cos(a);v=r*sin(a)
            p=(u,v,z+.871)
            rod((0,0,z),(u*.627,v*.627,z+.284),.098,bark,6,.056)
            rod((u*.627,v*.627,z+.284),p,.061,bark,6,.026)
            ball(p,(1.362,1.246,.621 if k==1 else .826),leaf[i%5],(.144,.199,a),n=10)
            if not far:
                for t in range(5):
                    b=a+t*tau/5
                    q=(u+cos(b),v+sin(b),z+1.156+rng.uniform(-.34,.34))
                    ball(q,(.656,.442,.403),leaf[(i+t)%5],(0,.08,b),n=6)
                    if k==2 and t%2:
                        for j in range(2): ball((q[0]+.21*j,q[1]+.18*j,q[2]+.267),(.268,.252,.241),red if j%2 else 'DE4728',n=5)
            elif k==2: ball((u+.375,v-.416,z+1.353),(.716,.621,.413),red,n=7)
        collider((0,0,2.417),(.518,.518,4.83))
    elif k in (3,4):
        for i in range(8 if far else 21):
            a=2.399*i
            p=(rng.uniform(-.877,.877),.417*sin(a),rng.uniform(.573,1.883 if k==3 else 1.041))
            rod((p[0]*.734,0,0),p,.047,wood,6,.013)
            ball(p,(.512,.458,.478),leaf[i%5],n=9)
            for j in range(2 if far else 6):
                b=a+tau*j/6
                x,y,z=p[0]+.424*cos(b),p[1]+.447*sin(b),p[2]+rng.uniform(.072,.338)
                c=['C23365','E16C91','9F2257'][j%3] if k==3 else 'D9282B'
                if far: ball((x,y,z),(.164,.131,.124),c,n=6)
                else:
                    # Folded corolla, one ring shared by the top and underside.
                    petals=[(x,y,z-.012),(x,y,z-.068)]
                    for t in range(10):
                        q=t*tau/10+b
                        radius=.161 if t%2 else .092
                        petals.append((x+radius*cos(q),y+radius*sin(q),z+.046*(t%2)-.05*cos(q-b)))
                    faces=[]
                    for t in range(10):
                        u=2+t; v=2+(t+1)%10
                        faces.extend([(0,u,v),(1,v,u)])
                    mesh(petals,faces,c)
                    rod((x,y,z-.021),(x,y,z+.049),.023,gold,4,.019)
    elif k in (5,6,7):
        box((0,0,.035),(1.154,1.154,.07),'815738',bevel=.033)
        for x in [-.375,0,.375]:
            for y in [-.375,0,.375]:
                if k==7: ball((x,y,.117),(.126,.122,.111),ivory,n=10)
                for j in range(4 if far else 12):
                    a=j*2.399; h=rng.uniform(.681,1.081) if k==6 else rng.uniform(.321,.594)
                    u,v=cos(a),sin(a)
                    p=(x+u*.156,y+v*.156,h)
                    c=leaf[1+j%3] if k!=6 else [gold,'BBB138','DABB58'][j%3]
                    rod((x+u*.078,y+v*.078,.063),p,.017 if k!=7 else .026,c,4,.006)
                    if k==6:
                        q=(p[0]+u*.142,p[1]+v*.142,h-.096)
                        rod(p,q,.028,gold,5,.014)
                    elif not far:
                        rod((x+u*.123,y+v*.123,.54*h),(x+u*.227,y+v*.227,.771*h),.018,leaf[1],4,.001)
    elif k==8:
        for j in range(4):
            rod((0,0,.044+j*.446),(0,0,.511+j*.446),.876-.176*j,'CC9B46' if j%2 else 'D7AE5A',15,.847-.211*j)
            if not far:
                for i in range(26):
                    a=i*tau/26
                    r=.866-.176*j
                    rod((r*cos(a),r*sin(a),.077+j*.446),((r-.113)*cos(a),(r-.113)*sin(a),.534+j*.446),.032,rope,4,.013)
        rod((0,0,1.69),(0,0,2.11),.369,rope,12,.041)
        rod((0,0,1.883),(0,0,2.407),.047,wood,8)
        rod((0,0,0),(0,0,.047),.768,rope,12)
    elif k==9:
        for i in range(14):
            a=i*tau/14
            box((.663*cos(a),.663*sin(a),.439),(.179,.292,.878),stone if i%2 else 'AFADA2',(0,0,a))
            box((.663*cos(a),.663*sin(a),.906),(.244,.305,.078),'C2C2B3',(0,0,a))
        rod((0,0,.416),(0,0,.438),.588,'28555B',16)
        for s in S:
            rod((s*.653,0,.936),(s*.653,0,2.029),.057,wood,7)
            box((0,s*.319,2.195),(1.94,.754,.118),'A2472B',(-.484*s,0,0))
        rod((-.81,0,1.592),(.81,0,1.592),.071,wood)
        rod((0,0,1.592),(0,0,.788),.013,rope,6)
        rod((0,0,.618),(0,0,.814),.135,stone,10,.194)
    elif k==10:
        box((0,0,.101),(4.227,3.226,.202),stone)
        for s in S:
            for x in [-2,0,2]: rod((x,s*1.43,.166),(x,s*1.43,2.373),.089,wood,8)
            for j in range(4):
                box((s*1.988,0,.442+j*.278),(.118,2.912,.186),wood)
                box((0,s*1.429,.442+j*.278),(4,.116,.179),wood)
            box((0,s*.844,2.576),(4.781,1.939,.136),rope,(-s*.369,0,0))
            if not far:
                for j in range(29): box((-2.291+.164*j,s*.844,2.64),(.093,1.939,.059),'DBC378',(-s*.369,0,0))
            collider((s*1.988,0,1.144),(.17,2.89,2.289))
            collider((0,s*1.429,.81),(4,.116,1.43))
    else:
        box((0,0,.134),(1.572,.441,.106),stone)
        for s in S:
            box((s*.719,0,.218),(.12,.521,.436),stone)
            box((0,s*.22,.273),(1.462,.081,.301),'B0ADA4',(-s*.19,0,0))
        if not far:
            for i in range(18): ball((rng.uniform(-.598,.598),rng.uniform(-.113,.113),.195),(.076,.077,.043),rope,n=7)

def register():
    for fn,items in [
        (mammal,'bo:Bò vàng|be:Bê con|heo:Heo hồng|de:Dê'),
        (avian,'ngan:Ngan|ga-con:Gà con|se:Chim sẻ|en:Chim én|bo-cau:Bồ câu'),
        (insect,'chuon-chuon:Chuồn chuồn|buom:Bướm'),
        (reptile,'ech:Ếch đồng|than-lan:Thằn lằn'),
        (fish,'ca-com:Cá cơm|ca-bong:Cá bống'),
        (garden,'cau:Cây cau|bang:Cây bàng|phuong:Phượng vĩ|hoa-giay:Hoa giấy|dam-but:Bụi dâm bụt|lua-non:Lúa non|lua-chin:Lúa chín|toi:Luống tỏi|rom:Đụn rơm|gieng:Giếng nước|chuong:Chuồng nuôi|mang-an:Máng ăn')]:
        for i,item in enumerate(items.split('|')):
            slug,title=item.split(':')
            asset('nong-nghiep' if fn==garden else 'dong-vat',slug,title,lambda far,i=i,fn=fn:fn(i,far))

