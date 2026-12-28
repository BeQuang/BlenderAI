"""Street-front units with recessed shop floor, independent fascia and merchandise."""
from kit import *
from goods import cup,b,dot,ring,cream,blue,steel,leaf,herb,orange,red,brown,black,gold,tan,tea,cyan
from random import Random

wood,wall,tile='that-go-mau.jpg','that-voi-mau.jpg','that-san-mau.jpg'
glass='#345261'
palette=[red,leaf,orange,cyan,blue,cream,tan]
fronts=[
('tiem-dien-thoai','Điện thoại','mach-dong','#213a60',5),
('dien-may','Điện máy','dong-sang','#176a91',7),
('nha-sach','Nhà sách','ben-chu','#763b39',5),
('tiem-hoa','Tiệm hoa','hop-sac-mau','#3e7168',4),
('vat-lieu-xay-dung','Vật liệu xây dựng','ngan-keo','#ac4c29',6),
('thu-cung','Thú cưng','goc-xinh-xan','#865675',5),
('tiem-toc','Tiệm tóc','mai-ngoi','#413137',4),
('giat-say','Giặt sấy','tu-dau-ngo','#23879d',5),
('in-an','In ấn','net-muc','#364361',4),
('sua-dien-thoai','Sửa điện thoại','o-cam-vui','#285065',4),
('giao-nhan','Giao nhận','canh-kien','#d86824',5),
('lo-banh','Lò bánh','lo-nang','#873d24',5),
('quan-com','Quán cơm','san-gach','#ab4835',5),
('quan-hai-san','Hải sản','vi-bai','#126371',7)]
def unit(far,k,extra_depth=0):
    _,name,brand,c,w=fronts[k];u=w*.5
    d=6+(k%3)+extra_depth;v=d*.5
    h=4.45 if k in [1,4,13] else 4.05
    aw=k in [2,3,5,8,11,12,13]
    rng=Random(308+k)
    def panel(x,y,z,l,m,a,col,r=0):
        b(x,y,z,l,m,a,col,r);collider((x,y,z),(l,m,a))
    b(0,0,.075,w+.12,d+.12,.15,tile)
    panel(0,v-.075,h/2,w,.15,h,wall)
    for s in [-1,1]:
        panel(s*(u-.088),0,h/2,.176,d,h,wall)
        b(s*(u-.07),-v,h*.4,.224,.22,h*.8,c)
        b(s*(u-.07),-v,.28,.26,.25,.42,black)
        b(s*(u-.07),-v,2.84,.26,.25,.1,tan)
        b(s*u,0,.43,.03,d,.48,'#a39b8b')
        if not far:
            for y in [0,v-.66]:
                b(s*u,y,2.58,.08,1.14,.66,glass)
                for j in range(4):b(s*(u+.05),y,2.34+j*.16,.065,1.17,.04,steel)
            rod((s*(u+.06),v-.25,.15),(s*(u+.06),v-.25,h),.043,steel,8)
    b(0,0,h-.084,w+.31,d+.28,.17,black)
    b(0,0,h+.015,w+.09,d+.16,.06,'#697976')
    if not far:
        for i in range(w*3):b(-u+.16+i/3,0,h+.046,.048,d+.13,.065,'#889995')
        for y in [-v+1,1]:
            for x in [-u*.46,u*.46]:
                rod((x,y,h-.12),(x,y,2.83),.009,black,5)
                cup(x,y,2.73,2.88,.153,.054,c,12)
                dot(x,y,2.727,.099,.099,.058,cream)
    z=(h+3.02)/2
    b(0,-v-.137,z,w+.17,.25,h-2.93,c,.037)
    b(0,-v-.27,h+.01,w+.27,.12,.096,black)
    b(0,-v-.27,3,w+.27,.12,.086,tan)
    q=min(w*.56,(h-3.11)*4)
    logo(brand,(-w*.18,-v-.273,z),q)
    if not far:text(name.upper(),(w*.288,-v-.277,z),min(.26,.52*w/len(name)),cream)
    else:b(0,-v-.275,z,w*.67,.016,.12,cream)
    if aw:
        cnt=2*w+1 if not far else 1
        for j in range(cnt):
            x=(j+.5)*w/cnt-u;shade=c if j%2==0 else cream
            box((x,-v-.651,2.768),(w/cnt,1.293,.064),shade,(.306,0,0))
            b(x,-v-1.25,2.494,w/cnt,.044,.179,shade)
        for s in [-1,1]:rod((s*(u-.07),-v,2.13),(s*(u-.07),-v-1.23,2.53),.027,black,6)
    else:
        b(0,-v-.359,2.92,w+.066,.84,.105,steel)
        for i in [-1,1]:
            x=i*(.58+u)*.5
            b(x,-v+.058,2.574,u-.58,.045,.55,glass)
            b(x,-v+.058,2.29,u-.58,.064,.061,steel)
        for x in [-.58,.58]:b(x,-v+.058,1.55,.045,.065,2.8,steel)
        if not far:
            with part('Cua',(-.58,-v+.058,.15)):
                for z0 in [.2,2.26]:b(0,-v+.058,z0,1.16,.047,.07,steel)
                b(.52,-v+.058,1.23,.049,.047,2.06,steel)
                b(.4,-v+.01,1.2,.039,.048,.41,tan)
    # Display cabinets flank a clear passage down the middle.
    for s in [-1,1]:
        x=s*(u+.48)*.5;m=u-.82;y=-v+.502
        if k in [7,1]:
            panel(x,y,.686,m,.748,1.06,cream,.047)
            b(x,y-.38,.996,m*.97,.034,.204,steel)
            for j in range(1 if m<1.42 else 2):
                xx=x if m<1.42 else x+(j-.5)*m*.5
                rod((xx,y-.39,.627),(xx,y-.431,.627),.317,black,16)
                rod((xx,y-.435,.627),(xx,y-.45,.627),.256,cyan,16)
                rod((xx,y-.45,.627),(xx,y-.464,.627),.216,glass,16)
                if not far:b(xx,y-.412,1,.244,.022,.102,black)
            if k==1:
                panel(x,y+.17,1.767,m,.29,1.069,black)
                b(x,y+.01,1.77,m-.12,.04,.92,glass)
        elif k in [6,12]:
            panel(x,y,.59,.114,.114,.88,steel)
            cup(x,y,.151,.211,.311,.312,black,14)
            b(x,y,.995,m,.654,.092,wood,.025)
            if k==6:
                b(x,y+.302,1.645,m,.071,1.24,tan,.048)
                b(x,y+.259,1.646,m-.092,.033,1.139,'#88b1bb')
                for i in [-1,1]:
                    cup(x+i*.19,y,1.04,1.228,.05,.05,red if i==1 else cyan,9)
                    cup(x+i*.19,y,1.228,1.275,.025,.025,black,9)
            else:
                for i in [-1,1]:
                    cup(x+.26*i,y,1.046,1.129,.071,.128,cream,14)
                    b(x+.37*i,y-.5,.366,.326,.326,.423,red,.023)
        elif k==3:
            panel(x,y,.326,m,.647,.35,wood)
            for j in range(3):
                xx=x+(j-1)*.346
                cup(xx,y,.5,.844,.114,.155,tan,10)
                for t in range(3 if far else 8):
                    a=t*2.4;px=xx+.142*cos(a);py=y+.131*sin(a);pz=1+rng.random()*.39
                    rod((xx,y,.66),(px,py,pz),.012,leaf,5)
                    dot(px,py,pz,.082,.082,.082,[cream,'#ec6783',gold][j],n=7)
                    if not far:dot(px,py,pz+.073,.035,.035,.022,orange,n=5)
        else:
            panel(x,y,.42,m,.59,.54,wood if aw else c,.028)
            if k==13:
                b(x,y,.892,m,.59,.412,cyan)
                for j in range(4):
                    xx=x+(j-1.5)*.27
                    dot(xx,y-.31,.894,.107,.025,.047,red if j%2 else blue)
                    dot(xx+.098,y-.31,.894,.048,.022,.051,gold)
            for i in range(2 if k in [13,4,5] else 3):
                z0=.711+i*.463
                if k==13 and i==0:continue
                b(x,y,z0,m+.028,.624,.056,tan if aw else steel)
                if k==5:
                    dot(x,y,z0+.21,.203,.157,.17,tan)
                    for t in [-1,1]:
                        cup(x+t*.125,y,z0+.31,z0+.429,.073,.01,brown,6)
                        dot(x+t*.081,y-.146,z0+.247,.023,.014,.031,black)
                    dot(x,y-.161,z0+.171,.025,.02,.018,black)
                    continue
                if far:
                    b(x,y,z0+.15,m*.89,.29,.24,palette[(i+k)%7])
                    continue
                count={2:13,4:5,8:3,10:3,11:4,13:4}.get(k,5)
                for j in range(count):
                    xx=x+m*((j+.5)/count-.5)*.93
                    col=palette[(j+i*2+k)%7]
                    if k in [0,9]:
                        box((xx,y,z0+.147),(.117,.026,.224),black,(-.203,0,0))
                        box((xx,y-.016,z0+.148),(.099,.008,.192),col,(-.203,0,0))
                    elif k==11:
                        dot(xx,y,z0+.127,.104,.242,.093,orange,.16)
                        for t in [-1,0,1]:dot(xx,y+.091*t,z0+.216,.07,.014,.009,cream,.34)
                    elif k==13:
                        cup(xx,y,z0+.029,z0+.24,.096,.083,cream if j%2 else blue,9)
                    else:
                        a={2:.086,4:.285,8:.287,10:.411}[k]
                        hh=.22+rng.random()*.13
                        b(xx,y,z0+.03+hh*.5,a,.309,hh,col if k==2 else {4:'#b65738',8:cream,10:tan}[k])
                        b(xx,y-.159,z0+.079,a*.72,.01,.029,cream if k!=8 else cyan)
            for i in [-1,1]:b(x+i*m*.47,y+.256,1.084,.039,.042,1.855,black)
    panel(0,v-1.44,.552,w*.548,.681,.798,c)
    b(0,v-1.44,.973,w*.578,.733,.061,wood)
    if not far:
        for i in [-1,1]:
            x=i*(u+.178)
            if k==6:
                for j in range(9):cup(x,-v-.26,1.3+j*.118,1.419+j*.118,.108,.108,[cream,blue,red][j%3],12)
                for z0 in [1.282,2.39]:dot(x,-v-.26,z0,.124,.124,.096,steel)
            else:
                cup(x,-v-.49,.004,.464,.155,.229,brown,10)
                for j in range(9):ball((x+.124*sin(j),-v-.49+.147*cos(j),.562+rng.random()*.22),(.107,.074,.281),leaf if j%2 else herb,(.56*cos(j),-.48*sin(j),j),8)
        if k in [12,13]:
            for j in range(5):
                x=(j-2)*.58
                dot(x,-v-.6,2.392,.135,.134,.183,red)
                cup(x,-v-.6,2.128,2.241,.026,.026,gold,6)
                cup(x,-v-.6,2.535,2.777,.015,.015,black,5)
    if k in (2,11,12,13):
        # Tile gables with projecting ridge, bargeboards and two ventilators.
        rise=w*(.214 if k in (2,11) else .157)
        for j in [-1,1]:
            mesh([(-u,j*v,h),(u,j*v,h),(0,j*v,h+rise)],[(0,1,2) if j<0 else (2,1,0)],wood)
            if not far:
                for row in range(4):
                    b(0,j*(v+.022),h+.139+row*rise*.15,w*(.49-.081*row),.078,.064,tan)
            angle=j*atan2(rise,u)
            box((j*u*.5,0,h+.122+rise*.5),(hypot(u,rise)+.33,d+.861,.112),brown,(0,angle,0))
            rod((j*(u+.148),-v-.439,h+.094),(0,-v-.439,h+.183+rise),.071,tan,7)
            if not far:
                for row in range(29):
                    y=(row/28-.5)*(d+.757)
                    rod((j*(u+.113),y,h+.156),(0,y,h+rise+.204),.056,red if k!=13 else tea,7)
        rod((0,-v-.54,h+rise+.248),(0,v+.54,h+rise+.248),.095,brown,9)
    elif k in (0,1,7,9):
        b(0,0,h+.221,w+.162,d+.108,.332,cream)
        b(0,-v-.121,h+.25,w+.116,.15,.295,c)
        for s in [-1,1]:
            b(s*u,0,h+.518,.192,d+.257,.277,c)
            b(s*u,-v-.142,1.68,.264,.352,2.705,steel)
        if not far:
            for j in range(2):
                y=v-1.04-j*1.57
                b(u+.236,y,1.97,.519,1.138,.804,steel,.036)
                rod((u+.483,y,1.97),(u+.532,y,1.97),.321,black,14)
                for i in range(7):
                    t=(i-3)*.085
                    b(u+.543,y+t,1.97,.021,.024,.599,steel)
                rod((u+.248,y-.359,1.59),(u+.248,y-.359,.19),.028,cream,6)
            for i in range(12):
                y=-v+.179+i*.173
                b(u+.037,y,1.572,.073,.059,2.686,c)
    elif k in (3,5,6):
        for s in [-1,1]:
            x=s*(u-.213)
            b(x,-v-1.257,1.277,.113,.115,2.553,wood)
            b(x,-v-.839,2.462,.128,1.815,.139,wood)
        b(0,-v-1.679,2.47,w,.105,.116,wood)
        if not far:
            for i in range(18):
                x=(i/17-.5)*(w-.144)
                b(x,-v-1.531,2.578,.061,.712,.089,wood)
                if k==3 or i%3==0:
                    dot(x,-v-1.788,2.599,.175,.173,.154,leaf if i%2 else herb)
                    dot(x,-v-1.816,2.481,.091,.087,.094,'#d15e89')
            b(u+.114,0,1.65,.236,d*.58,.272,wood)
            for j in range(18):
                dot(u+.131,d*.533*(j/17-.5),1.861,.162,.166,.162,leaf if j%2 else herb)
    else:
        for s in [-1,1]:
            b(s*(u+.033),0,1.487,.074,d,1.945,'#a27c64')
            b(s*(u+.033),0,2.438,.115,d,.157,c)
        if not far:
            for j in range(5):
                b(u+.097,0,.611+j*.353,.062,d,.051,tan)
    anchor('Loi_vao',(0,-v,.15));anchor('Thu_ngan',(0,v-.77,.15))

def fixture(far,k):
    n=12 if far else 20
    if k==0:
        b(0,0,.44,1.63,.644,.88,wood,.032)
        b(0,0,.9,1.72,.711,.052,cream,.019)
        b(0,-.328,.514,1.35,.032,.486,leaf)
        logo('gio-coi',(0,-.35,.514),1.15)
        b(.47,0,1.06,.064,.062,.277,black)
        box((.47,0,1.253),(.43,.061,.275),black,(-.17,0,0),.017)
        box((.47,-.034,1.253),(.394,.016,.228),glass,(-.17,0,0))
        b(.225,.182,.946,.362,.15,.037,black)
        anchor('Thu_ngan',(0,.697,0))
    elif k in [1,3,6]:
        m=[0,1.23,0,.83,0,0,1.31][k];h=1.86 if k!=6 else 1.57
        z=.77 if k==6 else .146
        for s in [-1,1]:
            for j in [-1,1]:b(s*m*.5,j*.281,h/2,.043,.044,h,steel if k!=6 else red)
        b(0,0,z*.5,m,.593,z,red if k==6 else blue)
        if k!=6:b(0,.28,h*.5,m,.046,h,cream)
        b(0,0,h,m+.078,.663,.159,red if k==6 else blue)
        if k!=1:logo('lo-nang' if k==6 else 'giot-deo',(0,-.337,h),.585)
        for j in range(2 if k==6 else 4):
            a=z+j*.402
            b(0,0,a,m,.596,.048,steel)
            if far:
                b(0,0,a+.148,m*.81,.312,.253,tan if k==6 else palette[j])
                continue
            for i in range(6):
                x=m*((i+.5)/6-.5)*.947
                if k==6:
                    dot(x,0,a+.096,.09,.238,.074,tan,.12)
                    for t in [-1,0,1]:dot(x,.098*t,a+.167,.058,.012,.008,cream,.44)
                elif k==1:
                    b(x,0,a+.16,m/7,.32,.261,palette[(i+j)%7])
                    b(x,-.163,a+.18,m/8,.012,.072,cream)
                else:
                    cup(x,-.087,a+.024,a+.224,.052,.052,palette[(i+j)%7],10)
                    cup(x,-.087,a+.224,a+.271,.052,.022,steel,10)
                    cup(x,-.087,a+.271,a+.299,.022,.022,red,10)
        if k==3:
            with part('Cua',(-.417,-.319,.102)):
                for s in [-1,1]:b(.391*s,-.319,.949,.042,.044,1.667,black)
                for a in [.122,1.779]:b(0,-.319,a,.789,.047,.044,black)
                b(.34,-.364,.929,.036,.049,.542,steel)
    elif k==2:
        b(0,0,.032,.337,.299,.064,leaf,.023)
        cup(0,0,.062,.282,.118,.075,leaf,n)
        rod((0,-.042,.177),(0,-.145,.177),.129,leaf,n)
        rod((0,-.146,.177),(0,-.15,.177),.112,cream,n)
        rod((0,-.153,.177),(.064,-.153,.238),.005,red,6)
        if not far:
            for i in range(24):
                a=i*pi/12
                rod((.088*cos(a),-.152,.177+.088*sin(a)),(.104*cos(a),-.152,.177+.104*sin(a)),.002,black,5)
        cup(0,0,.287,.322,.079,.207,steel,n)
        cup(0,0,.322,.33,.206,.206,cream,n)
    elif k in [4,5]:
        ev=k==4;h=1.61 if ev else .824;c=cyan if ev else red
        b(0,0,.048,.611,.449,.096,black)
        b(0,0,h*.5,.478,.317,h,c,.041)
        b(0,-.16,h-.244,.439,.047,.409,black,.022)
        b(0,-.187,h-.201,.294,.021,.164,glass)
        for i in range(3):b(.094*(i-1),-.2,h-.36,.054,.022,.034,palette[i])
        logo('tru-gio' if ev else 'van-lop',(0,-.165,h-.578),.41)
        for i in [-1,1]:
            def cable(t):return (i*(.222+.23*sin(pi*t)),-.067*t,h*.73-(h*.73-.145)*sin(pi*t)+t*.119)
            for j in range(14):rod(cable(j/14),cable((j+1)/14),.017,black,6)
            rod(cable(1),(i*.296,-.095,h*.73+.177),.029,steel,7)
    elif k==7:
        cup(0,0,0,.239,.158,.217,brown,n)
        cup(0,0,.24,.253,.213,.213,black,n)
        for i in range(8):
            a=i*pi/4;dot(.115*cos(a),.115*sin(a),.251,.047,.043,.032,red if i%3 else orange)
        for i in range(-5,6):
            x=i*.036;y=sqrt(.214**2-x*x)
            rod((x,-y,.281),(x,y,.281),.005,steel,6)
        ring(0,0,.277,.213,.213,.011,black,n,True)
        b(0,-.177,.094,.104,.019,.081,black)
    elif k==8:
        for s in [-1,1]:
            for t in [-1,1]:
                rod((s*.315,t*.315,.02),(s*.522,t*.315,.718),.021,steel,8)
                cup(s*.315,t*.315,0,.043,.026,.026,black,8)
            rod((s*.41,-.315,.34),(s*.41,.315,.34),.013,steel,8)
        b(0,0,.74,1.24,.772,.059,steel,.022)
        b(0,0,.757,1.18,.724,.033,'#dce2e2',.014)
    elif k==9:
        cup(0,0,0,.331,.176,.254,tan,n)
        for i in range(6):
            r=.185+i*.013;cup(0,0,.049+i*.055,.064+i*.055,r+.01,r+.01,brown,n)
        for i in range(6 if far else 16):
            a=i*2.4;x=.174*cos(a);y=.174*sin(a)
            ball((x,y,.394),(.067,.049,.143),leaf if i%2 else herb,(.39*cos(a),-.4*sin(a),a),8)
        for i in range(4):dot(.066*cos(i*1.57),.066*sin(i*1.57),.424,.074,.074,.071,red if i%2 else orange)
def register():
    for k,(slug,name,*_) in enumerate(fronts):asset('ban-le' if k<6 else 'dich-vu' if k<11 else 'an-uong',slug,name,lambda far,k=k:unit(far,k))
    for k,(slug,name) in enumerate(zip('quay-tinh-tien ke-hang can tu-mat tru-sac bom-lop tu-banh-mi bep-than ban-inox sot-rau'.split(),'Quầy tính tiền|Kệ hàng|Cân đồng hồ|Tủ mát|Trụ sạc|Máy bơm lốp|Tủ bánh mì|Bếp than|Bàn inox|Sọt rau'.split('|'))):
        asset('ban-le' if k<4 else 'dich-vu' if k<6 else 'an-uong',slug,name,lambda far,k=k:fixture(far,k))

