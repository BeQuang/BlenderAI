"""Đạo cụ đời thường và nhân vật làm việc. Nhân vật đứng trung tính, vòng đi tại chỗ 24 khung."""
from kit import *
from math import sin, cos, tau, pi
S=(-1,1)
ink='24212A'; black='30383F'; grey='7A8286'; steel='ADBABA'; ivory='F1EDE3'
wood='that-go-mau.jpg'; red='B4282C'; orange='E8782B'; green='218466'
navy='213853'; blue='155F97'; sea='29878C'; gold='ECB348'; straw='DFCA94'

def street(k,far):
    if k==0:
        rod((0,0,0),(0,0,8.404),.166,'AAA99E',12,.104)
        for z in [6.27,7.749]:
            box((0,0,z),(1.788,.119,.108),black)
            for x in [-.743,-.341,.341,.743]:
                rod((x,0,z),(x,0,z+.296),.064,wood)
                if not far:
                    for j in range(3): rod((x,0,z+.079+j*.086),(x,0,z+.104+j*.086),.094,ivory,8)
                anchor('day_%s_%s'%(x,z),(x,0,z+.292))
            for s in S: rod((s*.747,0,z),(s*.094,0,z-.536),.034,grey,6)
        box((0,-.236,2.12),(.413,.288,.62),steel,bevel=.031)
        box((0,-.388,2.182),(.225,.021,.139),navy)
        if not far:
            for j in range(4): box((0,-.388,1.91+j*.044),(.304,.021,.017),grey)
            rod((0,-.167,2.282),(0,-.15,6.279),.033,black,7)
            for z in [.466,.871]: rod((0,0,z),(0,0,z+.213),.168,gold if z<.7 else black)
        collider((0,0,4.2),(.321,.321,8.4))
    elif k==1:
        for i in range(2 if far else 5):
            def p(t): return ((i-2)*.081,12*t-6,.067+.793*(2*t-1)**2+.064*sin(i+t*pi))
            n=4 if far else 14
            for j in range(n): rod(p(j/n),p((j+1)/n),.036 if i==0 else .024,black if i%2 else ink,6)
            anchor('dau_'+str(i),p(0)); anchor('cuoi_'+str(i),p(1))
    elif k==2:
        rod((0,0,0),(0,0,.047),.378,grey,24)
        rod((0,0,.046),(0,0,.061),.342,black,24)
        rod((0,0,.059),(0,0,.067),.314,'545C5D',24)
        if not far:
            for j in range(-5,6):
                for i in range(-5,6):
                    if i*i+j*j<31: box((i*.052,j*.052,.07),(.037,.014,.008),grey,(0,0,.558*(-1)**(i+j)))
            for s in S: box((s*.179,0,.07),(.034,.077,.012),ink)
    elif k==3:
        rod((0,0,0),(0,0,.171),.207,black,12)
        rod((0,0,.112),(0,0,.844),.135,red,16)
        ball((0,0,.841),(.174,.174,.147),red,n=14)
        rod((0,0,.963),(0,0,1.041),.049,gold,6)
        for z in [.189,.762]: rod((0,0,z),(0,0,z+.062),.188,red,16)
        for s in S:
            rod((0,0,.57),(.262*s,0,.57),.089,red)
            rod((.214*s,0,.57),(.286*s,0,.57),.106,gold,8)
            rod((.286*s,0,.57),(.329*s,0,.57),.041,black,6)
            if not far:
                for j in range(7):
                    ball((s*.257,0,.451-.042*j),(.014,.012,.023),grey,n=6)
        rod((0,0,.462),(0,-.159,.462),.09,red)
        rod((0,-.151,.462),(0,-.228,.462),.122,ivory,8)
    elif k==4:
        rod((0,0,0),(0,0,2.97),.052,steel,10)
        for i in range(4): rod((0,0,.389*i),(0,0,.195+.389*i),.053,red)
        box((0,-.072,2.683),(1.341,.076,.496),ivory,bevel=.024)
        box((0,-.115,2.683),(1.303,.018,.46),blue)
        text('ĐƯỜNG',(0,-.132,2.794),.079,ivory)
        text('VEN SÔNG',(0,-.132,2.619),.146,ivory)
        collider((0,0,1.476),(.106,.106,2.952))
    elif k==5:
        for s in S:
            rod((s*.789,-.191,.037),(s*.789,.157,.476),.034,black)
            rod((s*.789,.187,.037),(s*.789,-.142,.47),.034,black)
            rod((s*.789,.186,.368),(s*.789,.287,.935),.034,black)
            box((s*.789,0,.024),(.116,.503,.048),black)
            box((s*.789,-.029,.629),(.083,.48,.047),grey,bevel=.016)
            rod((s*.789,-.202,.465),(s*.789,-.202,.629),.024,black)
        for i in range(5):
            box((0,-.205+.101*i,.465),(1.864,.09,.051),wood,bevel=.009)
            if i<4: box((0,.203+.023*i,.59+.096*i),(1.864,.048,.085),wood,(-.211,0,0),.009)
        for x in [-.578,0,.578]: anchor('ngoi_'+str(x),(x,0,.493))
    elif k==6:
        box((0,0,.644),(.797,1.01,.711),green,bevel=.069)
        box((0,0,1.011),(.864,1.075,.084),green,bevel=.031)
        box((0,0,1.041),(.767,.986,.033),black)
        for s in S:
            rod((.368*s,0,.281),(.524*s,0,.281),.281,ink,16)
            rod((.504*s,0,.281),(.541*s,0,.281),.151,steel,12)
            rod((.411*s,.266,.688),(.411*s,.86,1.163),.023,grey,7)
            rod((.329*s,-.359,.318),(.329*s,-.423,.012),.022,grey,7)
            if not far:
                for j in range(4): box((.398*s,-.341+j*.224,.669),(.041,.04,.507),green)
        rod((-.441,.86,1.163),(.441,.86,1.163),.027,black,8)
        box((0,-.514,.68),(.477,.031,.234),ivory)
        text('VỆ SINH',(0,-.536,.675),.079,green)
    elif k==7:
        box((0,0,.033),(.373,.346,.066),black)
        rod((0,0,.03),(0,0,.431),.039,grey,7)
        with part('loa',(0,0,.395)):
            rod((0,.216,.395),(0,-.291,.395),.064,steel,16,.254)
            rod((0,.084,.395),(0,.284,.395),.098,grey)
            rod((0,-.286,.395),(0,-.305,.395),.227,'596463',16)
            rod((0,-.301,.395),(0,-.373,.395),.062,steel,10,.043)
    elif k==8:
        for s in S:
            for d in S:
                rod((1.408*s,1.419*d,0),(1.408*s,1.419*d,2.237),.034,steel,7)
                collider((1.408*s,1.419*d,1.12),(.077,.077,2.24))
            rod((1.408*s,-1.419,2.237),(1.408*s,1.419,2.237),.032,steel,6)
            for j in range(8):
                c=blue if j%2 else ivory
                x=-1.4+.40*j
                box((x,s*.783,2.501),(.404,1.687,.052),c,(-s*.33,0,0))
                box((x,s*1.567,2.102),(.402,.034,.279),c)
                if not far: ball((x,s*1.567,1.971),(.2,.024,.084),c,n=10)
    elif k==9:
        ball((0,0,.551),(.258,.258,.314),red,n=20)
        for z in [.251,.842]: rod((0,0,z),(0,0,z+.044),.119,gold,14)
        rod((0,0,.881),(0,0,1.043),.006,ink,6)
        rod((0,0,.226),(0,0,.26),.049,red,8)
        rod((0,0,0),(0,0,.233),.044,gold,9,.014)
        if not far:
            for j in range(10):
                a=tau*j/10
                def p(t): return (.261*cos(a)*cos(t),.261*sin(a)*cos(t),.551+.317*sin(t))
                for i in range(10): rod(p(-1.22+.244*i),p(-.976+.244*i),.0047,gold,5)
    else:
        for s in S:
            for y in range(-4,5,2):
                rod((2.889*s,y,0),(2.889*s,y,3.042),.096,ivory,8)
                ball((2.889*s,y,1.739),(.17,.18,.147),red,n=8)
                rod((2.889*s,y,1.798),(2.889*s,y,3.026),.12,'DC6E70',9,.271)
                collider((2.889*s,y,1.501),(.221,.221,3.002))
            box((s*1.554,0,3.519),(3.273,8.401,.115),ivory,(0,s*.312,0))
            box((s*3.06,0,2.86),(.067,8.414,.366),red)
            for j in range(8): ball((s*3.064,-3.649+j*1.043,2.682),(.052,.533,.199),red,n=8)
            box((s*1.489,-4.191,3.155),(3.189,.143,.473),red)
            for j in range(3): ball((s*(.517+j),-4.196,2.965),(.523,.077,.234),red,n=9)
            if not far:
                for j in range(21):
                    a=pi*j/20
                    x=s*(1.93+.348*cos(a));z=2.142+.804*sin(a)
                    ball((x,-4.278,z),(.173,.159,.159),ivory if j%3 else 'EB9A9D',n=7)
                    rod((x,-4.269,z),(s*1.93,-4.224,z),.015,green,5)
                box((s*1.93,-4.196,1.662),(.249,.31,1.682),ivory)
        box((0,-4.316,3.251),(2.922,.105,.628),ivory,bevel=.047)
        text('LỄ THÀNH HÔN',(0,-4.383,3.234),.244,red)
        box((0,0,.014),(1.577,8.68,.027),red)

def npc(k,far):
    vendor=k==0; fisher=k==1; pupil=k==2; nurse=k==3; driver=k==4
    female=vendor or nurse or pupil
    uniform=['903955','296586','F0EFE9','48A4A8','517A96'][k]
    pants=[ink,'2A4657',navy,'4D9CA3',navy][k]
    skin=['C98D61','B6794C','E8B78C','E6AF86','BC8059'][k]
    shade=['A96D49','985D39','C89170','C88C6D','A46741'][k]
    sc=[.949,1.033,.847,.977,1.014][k]
    def v(p):return tuple(a*sc for a in p)
    def ov(p,r,c,rot=(0,0,0),n=12): ball(v(p),v(r),c,rot,n=n)
    def line(a,b,r,c,t=None,n=8): rod(v(a),v(b),r*sc,c,n,None if t is None else t*sc)
    def block(p,r,c,rot=(0,0,0),bevel=0): box(v(p),v(r),c,rot,bevel*sc)
    # Continuité torse / bassin, section elliptique façonnée.
    def suit(rows,c):
        verts=[]; faces=[]
        n=8 if far else 16
        for i,(z,w,d) in enumerate(rows):
            for j in range(n):
                a=j*tau/n
                verts.append(v((w*cos(a),d*sin(a),z)))
                if i:
                    u=i*n+j;t=i*n+(j+1)%n
                    faces.append((u-n,t-n,t,u))
        faces.extend([tuple(reversed(range(n))),tuple(range(len(verts)-n,len(verts)))])
        mesh(verts,faces,c,smooth=len(faces)-2)
    suit([(.747,.158,.099),(.828,.171,.124),(.926,.148,.102)],pants)
    with part('ao',v((0,0,.903))):
        suit([(.863,.168,.121),(.987,.153,.117),(1.169,.184,.132),(1.282,.186,.108),(1.327,.162,.088),(1.372,.073,.061)],uniform)
        if fisher:
            for s in S:
                block((s*.093,-.079,1.146),(.157,.161,.419),orange,(0,s*.033,0),.044)
                block((s*.096,-.16,1.249),(.108,.012,.06),straw)
            for z in [1.03,1.146]: block((0,-.164,z),(.316,.014,.034),ink)
        if pupil:
            block((0,.129,1.108),(.33,.21,.408),blue,bevel=.059)
            block((0,.232,1.062),(.264,.076,.181),navy,bevel=.031)
        if vendor:
            block((0,-.107,1.029),(.277,.068,.35),green,bevel=.031)
            block((0,-.103,.832),(.321,.073,.221),green,bevel=.033)
            block((0,-.148,.972),(.169,.021,.104),sea,bevel=.009)
        for s in S:
            if vendor or pupil:
                line((s*.133,.079,1.315),(s*.112,-.057,1.337),.023,green if vendor else navy)
                line((s*.112,-.057,1.337),(s*.112,-.129,1.019),.022,green if vendor else navy)
            if pupil:
                line((s*.084,-.053,1.341),(0,-.137,1.229),.023,red)
                line((0,-.137,1.229),(s*.038,-.138,1.106),.014,red,.025)
            if driver or nurse:
                block((s*.047,-.092,1.301),(.062,.032,.129),ivory if driver else sea,(0,-s*.437,0),.011)
        if nurse or driver:
            block((.095,-.126,1.196),(.092,.012,.068),ivory,bevel=.003)
            block((.095,-.135,1.211),(.078,.008,.014),blue)
            if not far:
                for i in range(5): ov((0,-.132,1.2-i*.066),(.009,.008,.009),ivory,n=6)
    line((0,0,1.29),(0,-.004,1.478),.072,skin,.061)
    ov((0,-.008,1.542),(.113,.122,.152),skin,n=18)
    ov((0,-.031,1.484),(.091,.092,.088),skin,n=14)
    ov((0,.011,1.601),(.121,.127,.113),ink,n=16)
    ov((0,.071,1.543),(.112,.084,.132),ink)
    if female:
        ov((0,.139,1.541),(.083,.078,.083),ink)
        if pupil: ov((0,.152,1.425),(.061,.05,.154),ink,(-.24,0,0))
    for s in S:
        ov((s*.107,-.008,1.514),(.022,.024,.041),skin,n=9)
        ov((s*.043,-.122,1.542),(.021,.009,.011),ivory,n=9)
        ov((s*.042,-.13,1.542),(.009,.005,.01),ink,n=9)
        line((s*.022,-.127,1.566),(s*.067,-.11,1.571),.006,ink,.003)
        ov((s*.095,-.044,1.59),(.023,.043,.071),ink,(.126,0,0),n=9)
        if not far: ov((s*.042,-.135,1.546),(.003,.002,.003),ivory,n=6)
    ov((0,-.126,1.51),(.015,.018,.027),skin,(-.172,0,0),n=9)
    ov((0,-.119,1.464),(.031,.006,.007),shade,n=9)
    if vendor:
        line((0,0,1.622),(0,0,1.812),.256,straw,.003,24)
        line((0,0,1.616),(0,0,1.628),.259,'A88143',n=24)
        for s in S:
            line((s*.165,0,1.622),(s*.067,-.043,1.414),.005,red)
            line((s*.067,-.043,1.414),(0,-.069,1.394),.005,red)
    elif fisher or driver:
        c=navy if driver else '5E7941'
        ov((0,-.002,1.658),(.132,.143,.083),c)
        ov((0,-.126,1.624),(.129,.104,.014),c,(.084,0,0))
        if fisher: ov((0,0,1.623),(.189,.199,.014),c)
    elif nurse:
        block((0,-.039,1.689),(.207,.122,.08),ivory,(-.098,0,0),.018)
        block((0,-.099,1.689),(.186,.009,.023),sea)
    for s in S:
        x=s*.088
        leg='chan_'+str(s); arm='tay_'+str(s)
        with part(leg,v((x,0,.836))):
            line((x,0,.82),(x,-.024,.477),.085,pants,.067,12)
            ov((x,-.024,.473),(.068,.07,.077),pants,n=10)
            line((x,-.024,.477),(x,.006,.084),.068,pants,.058,12)
            ov((x,-.047,.069),(.07,.139,.062),ivory if nurse or pupil else ink,n=12)
            block((x,-.041,.022),(.139,.262,.044),black,bevel=.02)
            if fisher: line((x,.001,.059),(x,-.007,.318),.073,ink,.084)
        with part(arm,v((s*.18,0,1.285))):
            p=(s*.184,0,1.277); q=(s*.225,.017,1.002); t=(s*.23,-.072,.784)
            ov(p,(.069,.074,.07),uniform)
            line(p,q,.068,uniform,.048,10)
            ov(q,(.049,.052,.056),skin if pupil or nurse else uniform,n=9)
            line(q,t,.051,uniform if vendor or fisher else skin,.035,10)
            ov((s*.231,-.085,.739),(.039,.047,.069),skin,(.263,0,0),n=9)
            ov((s*.211,-.115,.744),(.018,.024,.046),skin,n=8)
            if not far: line((s*.19,0,1.245),(s*.212,.011,1.09),.068,uniform,.062)
        anchor('cam_'+str(s),v((s*.218,-.107,.729)))
        animate(leg,[(1+j*3,(s*.328*sin(j*pi/4),0,0),v((0,0,.023*max(0,s*sin(j*pi/4))))) for j in range(9)])
        animate(arm,[(1+j*6,(-s*.299*sin(j*pi/2),0,0)) for j in range(5)])
    collider(v((0,0,.824)),v((.443,.361,1.648)))

def register():
    for i,item in enumerate(['cot-dien:Cột điện','bo-day:Bó dây điện','nap-cong:Nắp cống','tru-nuoc:Trụ nước','bien-duong:Biển tên đường','ghe-cho:Ghế chờ','xe-day-rac:Xe rác đẩy tay','loa:Loa phát thanh','bat-cho:Bạt chợ','den-long:Đèn lồng','rap-cuoi:Rạp cưới']):
        slug,title=item.split(':')
        asset('ha-tang',slug,title,lambda far,i=i:street(i,far))
    for i,item in enumerate(['nguoi-ban-hang:Người bán hàng','ngu-dan:Ngư dân','hoc-sinh:Học sinh','dieu-duong:Điều dưỡng','tai-xe:Tài xế']):
        slug,title=item.split(':')
        asset('nhan-vat',slug,title,lambda far,i=i:npc(i,far))

