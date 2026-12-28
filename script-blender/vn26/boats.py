"""Tàu thuyền và nghề cá. Mốc z=0 là vạch mớn nước."""
from kit import *
from math import sin, cos, tau, pi
S=(-1,1)
navy='173250'; sea='118984'; red='BA3726'; clay='81352B'; blue='1869AB'
milk='F1ECDA'; gold='EDAB35'; wood='that-go-mau.jpg'; teak='BE9053'; ash='6E8287'
ink='25303A'; window='244A5D'; ice='B8E2EC'; orange='F36E26'; net='20585A'

def hull(k,l,w,h,far):
    # x = demi-largeur, y = demi-longueur. La proue remonte sur les bateaux de pêche.
    flat=k in (3,4)
    stations=[(-1,.9 if flat else .042),(-.88,.98 if flat else .45),(-.69,1 if flat else .819),(-.395,1),(.454,1),(.798,1 if flat else .923),(1,.935 if flat else .804)]
    def section(y,d,z,s):
        rise=0 if flat else max(0,-.43-y)**2*1.52+max(0,y-.54)**2*.61
        return (w*d*s,y*l*(1+.061*min(0,z)),h*(z+rise*(.53+.47*z)))
    layers=[(-.71,.612),(-.029,.894),(.069,.914),(.858,.997),(.955,1.012),(1,1)]
    for i,((a,b),(c,d)) in enumerate(zip(layers,layers[1:])):
        verts=[]; faces=[]
        for y,e in stations:
            verts.extend([section(y,e,a,-b),section(y,e,a,b),section(y,e,c,d),section(y,e,c,-d)])
        for t in range(0,len(verts)-4,4):
            for j in ([1,3]+([0] if i==0 else [])+([2] if i==4 else [])):
                f=t+j;g=t+(j+1)%4
                faces.append((f,f+4,g+4,g))
        mesh(verts,faces+[(0,1,2,3),tuple(range(len(verts)-1,len(verts)-5,-1))],
             [clay,milk,[blue,sea,'27765B',navy,ink,milk][k],red if k!=5 else blue,teak if k<3 else ash][i])
    for s in S:
        for (y,d),(yy,e) in zip(stations,stations[1:]):
            a=section(y,d,1.022,s);b=section(yy,e,1.022,s)
            rod(a,b,.033*w,red if k<3 else navy,6)
            if not far and k in (0,1,3,5):
                p=(a[0],a[1],a[2]+.58)
                rod(a,p,.029,ash,5)
                rod(p,(b[0],b[1],b[2]+.58),.032,milk,6)
        if not far and k!=5:
            for y in [-.35,0,.35]:
                rod((s*w*.978,y*l,.621*h),(s*w*1.066,y*l,.621*h),w*.125,ink,14)
                rod((s*w*1.07,y*l,.621*h),(s*w*1.08,y*l,.621*h),w*.064,sea if k==1 else blue,10)
                rod((s*w,y*l,h),(s*w,y*l,.61*h),.019,teak,5)
    collider((0,0,h*.22),(w*1.72,l*1.88,h*1.46))

def propulsion(l,w,h,far):
    rod((0,.83*l,-.27*h),(0,l,-.535*h),.052*w,ash)
    with part('chan_vit',(0,l,-.535*h)):
        rod((0,l*.99,-.535*h),(0,l*1.032,-.535*h),.073*w,gold)
        for j in range(3):
            a=j*tau/3
            ball((.118*w*sin(a),l*1.017,-.535*h+.118*w*cos(a)),(.066*w,.027*w,.145*w),(gold),(.18,a,0),n=8)
    with part('banh_lai',(0,l*1.054,.036*h)):
        rod((0,l*1.054,-.75*h),(0,l*1.054,.491*h),w*.033,ash)
        box((0,l*1.079,-.401*h),(.066*w,.098*l,.75*h),clay)
    rod((0,.898*l,.413*h),(0,l*1.054,.413*h),.041*w,ink)
    with part('neo',(.714*w,-.709*l,.93*h)):
        a=(.714*w,-.709*l,.93*h);b=(.714*w,-.767*l,.224*h)
        rod(a,b,.036*w,ash,6)
        for s in S: rod(b,(a[0]+.125*w*s,b[1],.38*h),.024*w,ash,6)

def cabin(y,w,d,z,h,c,far):
    box((0,y,z+h/2),(w,d,h),c,bevel=.081)
    box((0,y,z+h*.693),(w+.046,d+.046,h*.401),window,bevel=.059)
    box((0,y,z+h),(w+.316,d+.325,.137),navy,bevel=.041)
    box((0,y,z+h*.43),(w+.092,d+.083,.107),red)
    for s in S:
        box((s*w*.5,y-d*.494,z+h*.692),(.098,.097,h*.60),c)
        if not far:
            for i in range(1+int(d/.934)):
                box((s*(w*.5+.022),y-d*.48+.96*d*i/max(1,int(d/.934)),z+h*.699),(.06,.096,h*.548),c)
            for i in range(4):
                box((w*(i/3-.50),y+s*(d*.5+.025),z+h*.698),(.083,.053,h*.497),c)
    anchor('buong_lai',(0,y-d*.34,z+.51))

def boat(k,far):
    l,w,h=[(7.6,1.94,1.47),(8.42,2.19,1.76),(3.94,.77,.55),(9.5,3.566,1.273),(10.4,3.128,1.57),(8.61,1.888,1.206)][k]
    hull(k,l,w,h,far)
    propulsion(l,w,h,far)
    if k in (0,1):
        cabin(l*.34,w*1.529,l*.51,h,2.017,milk,far)
        cabin(l*.262,w*1.335,l*.31,h+2.037,1.54,blue if not k else sea,far)
        logo('neo-cat',(0,l*.085-.036,h+.677),1.198)
        for x in [-.74,.74]:
            box((x,-.259*l,h+.134),(1.31,1.93,.266),wood)
            box((x,-.259*l,h+.297),(1.397,2.011,.097),teak)
        rod((0,-.48*l,h),(0,-.48*l,h+5.12),.103,wood,8,.051)
        rod((0,l*.305,h+3.586),(0,l*.305,h+5.887),.067,milk,8,.041)
        rod((-.74,l*.305,h+4.301),(.74,l*.305,h+4.301),.071,ash)
        box((.383,l*.305,h+5.538),(.773,.042,.55),red)
        if not far:
            rod((0,-l,h*1.48),(0,-.48*l,h+5.1),.016,ink,4)
            rod((0,-.48*l,h+5.1),(0,l*.305,h+5.674),.016,ink,4)
            for s in S:
                rod((0,-.48*l,h+4.92),(s*w,-.19*l,h),.018,ash,4)
                for j in range(5): box((s*w*.779,l*.117+j*.627,h+.509),(.104,.087,1.02),blue)
        if k==0:
            for s in S:
                with part('gian_den_'+str(s),(s*1.67,0,h+1.508)):
                    for y in [-3.931,3.14]:
                        rod((1.67*s,y,h+.064),(1.67*s,y,h+1.508),.06,wood,6)
                        rod((1.67*s,y,h+1.508),(5.317*s,y,h+1.896),.068,teak,6)
                        rod((1.67*s,y,h+.064),(3.048*s,y,h+1.66),.057,wood,6)
                    for x in (3.777,5.206):
                        rod((x*s,-4.59,h+1.818),(x*s,4.044,h+1.818),.052,teak,6)
                        if not far:
                            for j in range(11):
                                y=-4.349+j*.784
                                rod((x*s,y,h+1.818),(x*s,y,h+1.698),.045,ink,5)
                                rod((x*s,y,h+1.698),(x*s,y,h+1.48),.067,milk,7,.112)
                rod((0,-.48*l,h+4.805),(5.317*s,-3.931,h+1.896),.017,ink,4)
                rod((0,l*.305,h+4.98),(5.317*s,3.14,h+1.896),.017,ink,4)
        else:
            for j in range(4):
                ball((0,l*.718,h+.157+j*.172),(1.723,1.029,.224),net if j%2 else '407C71',n=10)
                if not far:
                    for x in range(8): ball((-1.32+x*.363,l*.79,h+.231+j*.17),(.139,.134,.124),orange,n=7)
            rod((1.404,l*.533,h),(1.404,l*.533,h+3.729),.119,gold)
            rod((1.404,l*.533,h+3.729),(2.926,l*.764,h+4.121),.102,gold)
            rod((2.926,l*.764,h+4.121),(2.926,l*.764,h+3.104),.032,ink)
            rod((2.706,l*.764,h+3.104),(3.149,l*.764,h+3.104),.437,red)
    elif k==2:
        for y in [-1.482,-.396,.781,1.877]:
            box((0,y,h+.104),(1.47,.304,.118),wood)
        box((0,2.618,h+.38),(.604,.887,.59),red,bevel=.124)
        rod((0,2.99,h+.38),(0,4.127,-.298),.046,steel_color)
        if not far:
            for x in [-.34,.34]: box((x,.09,h+.026),(.045,4.22,.045),teak)
        anchor('ngoi',(0,1.877,h+.161))
    elif k in (3,4):
        if k==3:
            for s in S:
                for y in [-5.78,0,5.78]:
                    box((2.936*s,y,h+1.524),(.26,.369,3.097),milk)
                    collider((2.936*s,y,h+1.524),(.26,.369,3.097))
                box((s*2.927,0,h+2.997),(.649,12.019,.245),blue)
                with part('cau_dan_'+str(s),(0,s*l,h)):
                    box((0,s*(l+1.298),h-.069),(5.71,2.636,.204),ash)
                    if not far:
                        for i in range(10): box((0,s*(l+.14+i*.259),h+.061),(5.665,.083,.079),gold)
            box((0,3.854,h+3.146),(6.315,3.344,.188),milk)
            cabin(3.854,3.977,2.928,h+3.212,2.141,milk,far)
        else:
            cabin(7.208,4.296,3.458,h,2.16,milk,far)
            for s in S:
                box((2.744*s,-1.657,h+.592),(.211,13.861,1.163),navy)
                if not far:
                    for j in range(17): box((2.875*s,-8.355+j*.824,h+.592),(.078,.129,1.18),clay)
            for j in range(3): ball((0,-6.09+4.499*j,h+.2),(2.595,2.671,1.538),'A58A68',n=14)
    else:
        cabin(.884,3.183,10.433,h,1.89,milk,far)
        cabin(-1.696,2.839,3.748,h+1.986,1.662,milk,far)
        rod((0,-1.699,h+3.697),(0,-1.699,h+5.417),.059,ash)
        for s in S:
            box((1.614*s,.894,h+.352),(.091,10.43,.272),blue)
            rod((s*.929,2.736,h+1.895),(s*.929,3.185,h+2.628),.242,navy)

steel_color='A7AAAB'

def pier(k,far):
    if k==0:
        rod((0,0,-.172),(0,0,.196),.226,orange,16,.261)
        rod((0,0,.195),(0,0,.392),.261,orange,16,.134)
        rod((0,0,.015),(0,0,.101),.264,milk,16)
        rod((0,0,.379),(0,0,.498),.051,navy)
    elif k==1:
        for j in range(4 if far else 7):
            a=j*.078; r=.338+.037*sin(j)
            for i in range(7 if far else 16):
                x=tau*i/(7 if far else 16); y=tau*(i+1)/(7 if far else 16)
                rod((r*cos(x),r*sin(x),.042+a),(r*cos(y),r*sin(y),.042+a),.041,teak if j%2 else wood,6)
        rod((.338,0,.041),(.514,-.882,.041),.041,teak)
    elif k in (2,3):
        if k==2:
            for i in range(6):
                ball((0,0,.198+i*.119),(1.097,.736,.198),net if i%2 else sea,n=12)
                if not far:
                    for j in range(8):
                        a=j*tau/8+i*.27
                        ball((cos(a),.68*sin(a),.217+i*.117),(.105,.105,.093),orange if j%3 else milk,n=8)
            for x in [-.53,.53]: box((x,0,.493),(.06,1.342,.977),teak,bevel=.022)
        else:
            for y in [-.362,0,.362]:
                for j in range(12):
                    a=tau*j/12;b=tau*(j+1)/12
                    p=(.243*cos(a),y,.254+.243*sin(a))
                    rod(p,(.243*cos(b),y,.254+.243*sin(b)),.011,teak,6)
                    if not y:
                        rod((p[0],-.362,p[2]),(p[0],.362,p[2]),.009,net,5)
                    elif not far:
                        rod(p,(p[0]*.284,y*.57,.254+.069*sin(a)),.005,net,4)
                        rod(p,(.243*cos(a+.53),0,.254+.243*sin(a+.53)),.005,net,4)
    elif k==4:
        box((0,0,.098),(.279,.937,.196),ice,bevel=.027)
        box((0,0,.184),(.231,.894,.035),'DEF9F9',bevel=.014)
    elif k==5:
        box((0,0,.155),(.577,.421,.31),milk,bevel=.017)
        with part('nap',(0,.209,.311)): box((0,0,.338),(.596,.442,.058),milk,bevel=.008)
        for x in [-.201,.201]: box((x,0,.184),(.031,.446,.369),gold)
        logo('vi-bai',(0,-.213,.172),.32)
    elif k==6:
        for i in [-4,0,4]:
            for j in [-4,0,4]:
                rod((i,j-.468,0),(i,j+.468,0),.33,blue,12)
            for s in S:
                box((i+.136*s,0,.389),(.244,8.59,.119),wood)
                box((0,i+.136*s,.514),(8.611,.239,.132),teak)
            collider((i,0,.261),(.511,8.59,.51))
            collider((0,i,.306),(8.59,.52,.612))
        for x in [-2,2]:
            for y in [-2,2]:
                for s in S:
                    box((x+s*1.83,y,.115),(.053,3.66,1.19),net)
                    box((x,y+s*1.83,.115),(3.66,.053,1.19),net)
                if not far:
                    for s in S:
                        for j in range(7): ball((x+1.8*s,y-1.61+j*.529,.71),(.114,.114,.112),orange,n=7)
    elif k==7:
        box((0,0,.156),(6.483,15.332,.31),'80888A')
        for s in S:
            box((s*2.275,0,.426),(.166,15.32,.211),ink)
            for y in [-5,-2,1,4,5.5]:
                rod((s*2.483,y,.338),(s*1.181,y,1.886),.139,red,6)
                box((s*1.168,y,1.869),(.32,.561,.695),wood,(0,-.56*s,0))
            box((s*2.901,1,3.392),(.344,.614,6.216),gold)
            collider((s*2.901,1,3.392),(.344,.614,6.216))
        box((0,1,6.498),(6.371,.715,.477),gold)
        box((0,1,6.045),(.822,.893,.481),ink)
        rod((0,1,6.0),(0,1,4.259),.041,steel_color)
        ball((0,1,4.201),(.16,.144,.22),red)
        logo('neo-cat',(0,.628,6.494),1.652)
    else:
        frost=k==8
        c=sea if frost else red
        box((0,0,.118),(11.886,14.29,.236),'80888A')
        for s in S:
            box((s*5.733,0,2.547),(.174,13.962,5.078),chrome_color)
            collider((s*5.733,0,2.547),(.174,13.962,5.078))
            box((s*2.984,0,5.739),(6.223,14.607,.214),c,(0,.248*s,0))
            for y in range(-7,8,2): box((s*5.81,y,2.523),(.159,.224,5.041),navy)
            box((s*4.619,-6.936,2.542),(2.113,.19,5.084),chrome_color)
            collider((s*4.619,-6.936,2.542),(2.113,.19,5.084))
        box((0,6.927,2.523),(11.551,.178,5.05),chrome_color)
        collider((0,6.927,2.523),(11.551,.178,5.05))
        box((0,-6.947,4.743),(11.585,.221,.954),navy)
        logo('vi-bai' if frost else 'neo-cat',(0,-7.069,4.724),3.422)
        if frost:
            box((0,-6.884,2.254),(7.285,.254,4.112),steel_color)
            collider((0,-6.884,2.254),(7.285,.254,4.112))
            for s in S:
                box((s*1.829,-7.036,2.254),(3.576,.076,4.081),milk)
                box((s*.336,-7.106,1.75),(.143,.172,.745),navy)
                box((s*4.486,-7.181,2.742),(1.558,.668,1.119),milk)
                rod((s*4.486,-7.49,2.742),(s*4.486,-7.539,2.742),.436,ink,14)
                if not far:
                    for i in range(7): box((s*4.486,-7.556,2.443+i*.1),(.72,.041,.022),ash)
        else:
            for x in [-2,2]:
                box((x,-.714,1.182),(.429,.518,1.897),blue)
                box((x,-.714,2.221),(1.638,.78,.256),gold)
            for s in S:
                box((s*4.667,-2.946,.692),(1.213,5.612,.978),navy)
                box((s*4.667,-2.946,1.185),(1.293,5.612,.129),wood)
                for j in range(4): box((s*4.667,-4.991+j*.812,1.565),(.677,.689,.713),red if j%2 else blue)

chrome_color='CED7D6'
def register():
    for i,item in enumerate(['tau-cau-muc:Tàu câu mực','tau-luoi-vay:Tàu lưới vây','ghe-may:Ghe máy','pha:Phà chở xe','sa-lan:Sà lan cát','tau-cao-toc:Tàu cao tốc']):
        slug,title=item.split(':')
        asset('tau-thuyen',slug,title,lambda far,i=i:boat(i,far))
    for i,item in enumerate(['phao:Phao đánh dấu','day-neo:Cuộn dây neo','luoi:Chồng lưới cá','bay-cua:Lờ bắt cua','da-cay:Đá cây','thung-xop:Thùng xốp ướp cá','be-nuoi:Bè nuôi cá','u-sua-tau:Ụ sửa tàu','kho-lanh:Kho lạnh','xuong-co-khi:Xưởng cơ khí']):
        slug,title=item.split(':')
        asset('ben-cang',slug,title,lambda far,i=i:pier(i,far))

