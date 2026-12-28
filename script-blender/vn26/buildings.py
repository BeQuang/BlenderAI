"""Nhà, đồ gia dụng và công trình công cộng. Đơn vị mét, nhìn từ -Y."""
from math import pi, sin, cos, atan2, hypot
from itertools import product
from random import Random
from contextlib import nullcontext

GROUPS = {
'nha-o': 'nha-ton-hien nha-ong-2-tang nha-ong-3-tang nha-ong-4-tang nha-goc-pho day-tro chung-cu-ban-cong',
'nha-vung-mien': 'nha-ruong nha-vuon-nam-bo nha-san-phoi nha-noi-mien-tay',
'lap-ghep': 'nhip-tuong cua-xep cua-cuon mai-ngoi mai-ton o-thoang cong-sat hang-rao bon-nuoc may-lanh dong-ho-dien bien-ngang bien-vuong so-nha',
'noi-that': 'ban-nhua ghe-nhua phan-go vong-xep quat-dung noi-com bep-gas tu-lanh ke-tivi chau-rua gian-phoi',
'thuong-mai': 'trung-tam-thuong-mai sanh-thong-tang gian-ghep thang-cuon thang-may rap-phim khu-an-uong bai-xe loi-nhap-hang bien-tang',
'giao-duc': 'mam-non tieu-hoc thcs thpt dai-hoc thu-vien phong-hoc ban-ghe-hoc-sinh trong-truong cot-co san-the-thao nha-xe',
'y-te': 'phong-kham khoa-cap-cuu sanh-cho giuong-benh xe-lan cang-cuu-thuong quay-thuoc ban-kham bang-huong-dan',
'cong-cong': 'nha-van-hoa ben-xe nha-ve-sinh san-choi tram-cuu-hoa nha-cho ghe-da-cong-vien'
}
D=(-1,1)
cream,white,ink,slate,steel='EBDCBF','FFF7E9','21313B','43606F','A6B9BC'
teal,glass,sky,blue='197977','437585','93C7C7','215887'
ruby,red,clay,ochre,gold='8B3535','CE4236','BA6040','E5B664','F7CB60'
wood,dark,oaky,leaf,lime='91512E','56382B','B77B4A','397354','8DB251'

def line(n,width,x=0):
    return [x+width*((i+.5)/n-.5) for i in range(n)]


from kit import asset,box,ball,rod,mesh,text,part,anchor,logo,collider
NAMES = '''
Nhà mái tôn có hiên|Nhà ống hai tầng|Nhà ống ba tầng|Nhà ống bốn tầng|Nhà góc hai mặt tiền|Dãy trọ năm phòng|Chung cư ban công phơi đồ
Nhà rường|Nhà vườn Nam Bộ|Nhà ven biển sân phơi|Nhà nổi miền Tây
Nhịp tường|Cửa xếp|Cửa cuốn|Mái ngói|Mái tôn|Ô thoáng|Cổng sắt|Hàng rào|Bồn nước inox|Máy lạnh|Đồng hồ điện|Biển ngang 4:1|Biển vuông|Số nhà
Bàn nhựa|Ghế nhựa|Phản gỗ|Võng xếp|Quạt đứng|Nồi cơm|Bếp gas|Tủ lạnh|Kệ tivi|Chậu rửa|Giàn phơi
Trung tâm thương mại Sân Mây|Sảnh thông tầng|Gian ghép|Thang cuốn|Thang máy|Rạp phim Đèn Bắp|Khu ăn uống|Bãi xe|Lối nhập hàng|Biển tầng
Mầm non Mầm Khơi|Trường tiểu học|Trường THCS|Trường THPT|Đại học|Thư viện|Phòng học|Bàn ghế học sinh|Trống trường|Cột cờ|Sân thể thao|Nhà xe
Phòng khám Nhịp Vườn|Khoa cấp cứu|Sảnh chờ|Giường bệnh|Xe lăn|Cáng cứu thương|Quầy thuốc Lá Hiền|Bàn khám|Bảng hướng dẫn
Nhà văn hóa|Bến xe|Nhà vệ sinh|Sân chơi|Trạm cứu hỏa|Nhà chờ|Ghế đá công viên
'''.strip()
tile,grain,plaster,pave='that-ngoi-mau.jpg','that-go-mau.jpg','that-tuong-mau.jpg','that-san-mau.jpg'

def register():
    for (group,keys),names in zip(GROUPS.items(),NAMES.splitlines()):
        assert len(keys.split())==len(names.split('|'))
        for key,name in zip(keys.split(),names.split('|')):
            asset(group,key,name,lambda far,k=key,g=group,n=name: build(k,g,n,far))

def b(x,y,z,w,d,h,c,r=0,rot=(0,0,0)):
    box((x,y,z),(w,d,h),c,rot,0 if far else r)

def post(x,y,z,h,r,c):
    rod((x,y,z),(x,y,z+h),r,c,8 if far else 14)

def disk(x,y,z,r,d,c):
    rod((x,y-d/2,z),(x,y+d/2,z),r,c,10 if far else 24)

def sign(x,y,z,w,h,c,label,fg=white):
    b(x,y,z,w,.12,h,c,.025)
    if not far: text(label,(x,y-.068,z),min(h*.56,1.26*w/len(label)),fg)

def plant(x,y,z,s=1):
    rod((x,y,z),(x,y,z+.46*s),s*.22,clay,8,s*.3)
    if far: ball((x,y,z+.64*s),(.34*s,.33*s,.42*s),leaf,n=6)
    else:
        post(x,y,z+.42*s,.06*s,.32*s,ochre)
        for i in range(9):
            t=i*2.4
            a=.3 if i%3 else .1
            ball((x+a*s*cos(t),y+a*s*sin(t),z+s*(.75 if a>.2 else .92)),(.12*s,.07*s,.42*s),[leaf,lime,'4D9256'][i%3],(0,2.6*a,t),n=6)

def roof(w,d,z,tin=False,y=0):
    dz=d*(.13 if tin else .22)
    a=atan2(dz,d/2)
    length=hypot(d/2,dz)
    for j in D:
        b(0,y+j*d/4,z+dz/2,w,length,.12,teal if tin else tile,rot=(-j*a,0,0))
        b(0,y+j*d/2,z-.04,w,.13,.2,ink if tin else dark)
        if not far:
            for x in line(int(w/(.28 if tin else .88)),w):
                b(x,y+j*d/4,z+dz/2+(.07 if tin else -.1),.044 if tin else .09,length,.05 if tin else .11,sky if tin else grain,rot=(-j*a,0,0))
            if not tin:
                for k in range(1,int(length/.27)):
                    u=k*.27/length
                    b(0,y+j*d*u/2,z+dz*(1-u)+.064,w,.023,.024,ruby)
            for i in D: b(i*w/2,y+j*d/4,z+dz/2,.13,length+.12,.21,cream,rot=(-j*a,0,0))
    b(0,y,z+dz+.05,w+.21,.26,.25,slate if tin else clay,.045)
    for i in D:
        x=i*(w/2-.44)
        verts=[(x,y-d/2,z-.09),(x,y+d/2,z-.09),(x,y,z+dz)]
        mesh(verts,[(0,1,2) if i>0 else (2,1,0)],cream)

def window(x,y,z,w,h=1.55,c=dark):
    b(x,y-.044,z,w,.09,h,c)
    b(x,y-.1,z,w-.11,.04,h-.12,glass)
    if not far:
        for a in line(max(2,round(w/.55)),w):
            b(a,y-.135,z,.044,.042,h,c)
        b(x,y-.14,z+.24*h,w,.055,.055,c)
        b(x,y-.16,z-.5*h,w+.24,.27,.1,cream)
        b(x,y-.06,z+h/2+.05,w+.18,.34,.09,cream)

def door(x,y,z,w,h,c,open_door=True):
    for i in D:
        a=x+i*w/2
        b(a,y,z+h/2,.107,.19,h,c)
        with (nullcontext() if far else part(('Trai' if i<0 else 'Phai')+f'_{x}_{z}',(a,y,z))):
            width=w*.49
            px=a if open_door else a-i*width/2
            py=y-width/2 if open_door else y
            b(px,py,z+h/2,.08 if open_door else width,width if open_door else .08,h,c,.02)
            if not far:
                for t in D:
                    b(px-i*.043 if open_door else px,py if open_door else py-.043,z+h*(.5+t*.21),.018 if open_door else width*.78,width*.78 if open_door else .018,h*.35,oaky if open_door else glass)
                post(px-i*(.07 if open_door else width*.35),py-(width*.37 if open_door else .075),z+.86,.29,.027,gold)
    b(x,y,z+h,w+.23,.21,.11,c)

def tank(x,y,z):
    for i,j in product(D,repeat=2): b(x+.37*i,y+.37*j,z+.19,.054,.054,.38,slate)
    b(x,y,z+.35,.96,.96,.06,ink)
    post(x,y,z+.38,1.43,.54,steel)
    post(x,y,z+1.81,.1,.245,slate)
    post(x,y,z+1.01,.18,.551,blue)
    if not far:
        for a in (.47,.64,.83,1.37,1.52,1.72): post(x,y,z+a,.035,.554,white)
        rod((x+.58,y,z),(x+.58,y,z+1.56),.027,slate)
        rod((x+.58,y,z+1.56),(x+.49,y,z+1.56),.027,slate)

def laundry(x,y,z):
    rod((x-.85,y,z),(x+.85,y,z),.024,slate)
    for i,col in enumerate([gold,teal,white,ruby]):
        a=x+(i-1.5)*.41
        b(a,y,z-.31,.36,.07,.62,col,.025)
        if not far:
            for j in D: b(a+j*.115,y,z,.022,.09,.095,wood)
            b(a,y-.036,z-.46,.36,.008,.055,sky)

def hip_roof(w,d,z,y):
    # Four sloping planes with raised coping and timber soffit. Hip corners
    # meet at the exact ridge endpoints, interpolated ribs follow each slope.
    a=w/2
    b0=d/2
    r=a-b0*.78
    rise=2.31
    b(0,y,z-.042,w,d,.138,grain)
    b(0,y,z-.144,w-.189,d-.202,.091,wood)
    for i in D:
        A=(-a,y+i*b0,z)
        B=(a,y+i*b0,z)
        C=(r,y,z+rise)
        E=(-r,y,z+rise)
        mesh([A,B,C,E],[(0,1,2,3) if i<0 else (3,2,1,0)],tile)
        mesh([(i*a,y-b0,z),(i*a,y+b0,z),(i*r,y,z+rise)],
             [(0,1,2) if i>0 else (2,1,0)],tile)
        for j in D:
            rod((i*a,y+j*b0,z+.04),(i*r,y,z+rise+.04),.119,ochre,8)
            rod((i*(a-.344),y+j*(b0-.447),z+.302),
                (i*(a+.138),y+j*(b0+.148),z+.277),.096,clay,8,.061)
        if not far:
            for n in range(1,14):
                t=n/14
                h=z+rise*t+.009
                l=a*(1-t)+r*t
                q=b0*(1-t)
                b(0,y+i*q,h,2*l,.047,.041,ruby)
                b(i*l,y,h,.048,2*q,.042,ruby)
            for x in line(24,w-.279):
                rod((x,y+i*b0,z-.126),(x,y+i*(b0-.49),z-.126),.062,dark,6)
        b(i*(r+.121),y,z+rise+.23,.147,.331,.55,ochre,.035,(0,i*.3,0))
    b(0,y,z+rise+.11,r*2+.33,.31,.34,clay,.038)
    b(0,y,z+rise+.27,r*2+.42,.341,.097,ochre)

def palm(x,y,s):
    rod((x,y,.0093*s),(x-.24*s,y,s*2.92),.113*s,oaky,9,.081*s)
    if not far:
        for t in range(11):
            u=.238*(t+1)
            post(x-.24*s*u/2.92,y,s*u,s*.041,.107*s,dark)
    for j in range(8 if far else 13):
        a=j*2.4
        dx,dy=cos(a),sin(a)
        arc=.36+(j%4)*.26
        p=(x-.24*s,y,s*2.92)
        q=(x-.24*s+.68*s*dx,y+.68*s*dy,s*(2.92+arc))
        e=(x-.24*s+1.33*s*dx,y+1.33*s*dy,s*(2.13+arc*1.69))
        for m in D:
            f=(q[0]+dy*m*s*.218,q[1]-dx*m*s*.218,q[2]-.17*s)
            mesh([p,q,e,f],[(0,1,3),(1,2,3)] if m<0 else [(3,1,0),(3,2,1)],leaf if j%2 else lime)

def rural(k):
    floating=k=='nha-noi-mien-tay'
    sea=k=='nha-san-phoi'
    ruong=k=='nha-ruong'
    garden=k=='nha-vuon-nam-bo'
    w=11 if ruong or garden else 7.8
    d=6
    h=.56 if floating or ruong else .32
    c=grain if ruong or floating else sky if sea else plaster
    if floating:
        for x in line(8,w+1.4): rod((x,-4.95,.12),(x,3.5,.12),.315,blue,10)
    else:
        b(0,-.72,h/2,w+1,8.3,h,clay)
        for i in range(2): b(0,-5.04-i*.3,h*(2-i)/6,3.2,.34,h*(2-i)/3,pave)
    b(0,-.72,h-.02,w+1,8.3,.09,grain if floating else pave)
    collider((0,-.72,h*.5),(w+1,8.3,h))
    for i in D:
        x=i*w/2
        b(x,0,h+1.5,.2,d,3,c)
        collider((x,0,h+1.5),(.2,d,3))
        b(i*(w/4+.5),-3,h+1.5,w/2-1,.2,3,c)
        collider((i*(w/4+.5),-3,h+1.5),(w/2-1,.2,3))
        if ruong:
            for j in range(6):
                a=i*(1.384+j*.663)
                b(a,-3.131,h+1.398,.639,.107,2.601,dark)
                b(a,-3.196,h+1.699,.522,.033,1.583,ink)
                b(a,-3.193,h+.54,.503,.036,.579,wood)
                if not far:
                    for t in line(5,.47,a): b(t,-3.233,h+1.702,.037,.045,1.582,oaky)
                    for t in [1.056,2.346]: b(a,-3.246,h+t,.49,.049,.048,wood)
                    b(a,-3.23,h+.54,.274,.039,.274,oaky,rot=(0,.7854,0))
        else: window(i*w*.31,-3.1,h+1.52,1.8)
        if not far:
            b(x+i*.105,0,h+1.66,.08,1.48,1.38,dark)
            for a in line(9,1.38): b(x+i*.171,a,h+1.66,.07,.11,1.3,grain)
            plant(i*(w/2-.1),-4.28,h+.03)
            b(i*(w/4+.5),-3.12,h+.18,w/2-1,.08,.34,slate if not ruong else dark)
    b(0,3,h+1.5,w,.2,3,c)
    collider((0,3,h+1.5),(w,.2,3))
    b(0,-3,h+2.62,2,.18,.76,c)
    door(0,-3,h+.03,2,2.23,dark)
    b(0,-3.14,h+2.57,2.21,.16,.44,wood)
    if not far:
        for x in line(12,2.05): b(x,-3.231,h+2.57,.115,.02,.31,dark)
        b(0,-.25,h+2.97,w,6.7,.11,grain)
    for x in ([-5.17,-3.21,-1.268,1.268,3.21,5.17] if ruong else [-w*.47,-1.55,1.55,w*.47]):
        post(x,-4.35,h,2.99,.127,grain if ruong or garden else cream)
        post(x,-4.35,h,.23,.18,slate)
        b(x,-4.35,h+2.85,.38,.36,.24,dark)
        if not far and ruong:
            for j in D: rod((x,-4.35,h+2.29),(x+.74*j,-4.35,h+2.95),.068,wood,6)
    b(0,-4.35,h+2.94,w,.24,.24,dark)
    if ruong:
        hip_roof(w+1.31,8.74,h+3.11,-.72)
        for i in D:
            for a in (2.28,4.26):
                ball((a*i,-4.35,h+2.284),(.21,.21,.297),ruby,n=9)
                post(a*i,-4.35,h+2.536,.326,.023,wood)
                post(a*i,-4.35,h+1.759,.282,.03,gold)
    else: roof(w+1.08,8.5,h+3,not garden,-.72)
    if garden:
        b(0,-6.21,h*.5,11.98,2.68,h,clay)
        b(0,-6.21,h,11.98,2.68,.067,pave)
        collider((0,-6.21,h*.5),(11.98,2.68,h))
        for j in range(2): b(0,-7.7-j*.31,h*(2-j)/6,3.5,.342,h*(2-j)/3,pave)
        for a in line(6,11.92):
            b(a,-5.66,h+2.629,.104,3.287,.147,teal,rot=(.148,0,0))
        for a in line(11,3.22,-5.69):
            b(0,a,h+2.759+(a+5.69)*.15,11.84,.132,.115,wood)
        for a in [-4.976,-1.57,1.57,4.976]:
            b(a,-7.074,h+1.259,.174,.174,2.518,teal)
            b(a,-7.074,h+.356,.29,.29,.712,cream)
        for i in D:
            palm(i*6.63,-5.187,1.14 if i>0 else 1.39)
            for j in range(3): plant(i*(4.4-.71*j),-6.811,h+.034,1.38-j*.26)
            b(3.325*i,-7.084,h+.531,3.31,.092,.106,cream)
            for t in line(10,3.25,3.325*i): b(t,-7.084,h+.262,.069,.08,.524,teal)
    if sea:
        b(0,-7,.04,w+1,4.3,.08,pave)
        for x in D:
            for i,j in product(D,repeat=2): b(2.5*x+i*1.09,-7+j*.58,.52,.08,.08,.88,dark)
            b(2.5*x,-7,.94,2.34,1.31,.1,oaky)
            for a in line(7 if not far else 3,2.08):
                ball((2.5*x+a,-7,.998),(.109,.435,.045),steel,n=6)

def urban(k,extra_width=0,extra_depth=0):
    apt=k=='chung-cu-ban-cong'
    corner=k=='nha-goc-pho'
    motel=k=='day-tro'
    floors=5 if apt else 3 if corner else 1 if motel else int(k.split('-')[2])
    bays=5 if motel else 4 if apt else 2 if corner else 1
    span=3.7 if motel else 4.8
    span+=extra_width
    w,d=bays*span,(6 if motel else 10)+extra_depth
    y=-d/2
    accent=[slate,sky,clay,teal,oaky,ochre][floors]
    for i in D:
        b(i*w/2,0,1.65*floors,.18,d,3.3*floors,cream)
        collider((i*w/2,0,1.65*floors),(.18,d,3.3*floors))
    b(0,-y,1.65*floors,w,.17,3.3*floors,cream)
    collider((0,-y,1.65*floors),(w,.17,3.3*floors))
    for f in range(floors):
        z=f*3.3
        b(0,-.68,z+.11,w+.3,d+1.52,.22,white)
        collider((0,-.68,z+.11),(w+.3,d+1.52,.22))
        b(0,y-1.45,z+.12,w+.32,.05,.1,accent)
        if corner:
            for a in line(3,d):
                b(w/2+.096,a,z+1.69,.09,2.34,2.13,glass)
                if not far:
                    for t in line(4,2.34,a): b(w/2+.16,t,z+1.69,.05,.06,2.13,ink)
                    b(w/2+.22,a,z+2.78,.48,2.58,.12,white)
        for n,x in enumerate(line(bays,w)):
            b(x,y,z+2.92,span,.18,.76,cream)
            for i in D:
                a=x+((span/2-.05)/2 if i>0 else (-span/2-1.55)/2)
                width=span/2+.05 if i>0 else span/2-1.55
                b(a,y,z+1.38,width,.18,2.32,cream)
                collider((a,y,z+1.38),(width,.18,2.32))
            door(x-.8,y,z+.22,1.5,2.32,ink,f==0)
            window(x+.94,y-.09,z+1.64,1.38,1.55,slate)
            b(x-span/2+.12,y-.21,z+1.76,.25,.41,3.08,accent)
            if f:
                b(x,y-1.33,z+.68,span-.14,.085,.92,sky if not apt else slate)
                b(x,y-1.33,z+1.17,span,.11,.09,ink)
                for i in D: b(x+i*(span/2-.06),y-.68,z+.68,.11,1.35,.92,white)
                if not far:
                    for a in line(7,span,x): b(a,y-1.396,z+.68,.038,.044,.92,white)
                    if apt and (n+f)%2==1: laundry(x,y-1.45,z+1.18)
                    else: plant(x+1.45,y-.94,z+.22,1.34)
            else:
                plant(x+1.3,y-.76,.22)
                sign(x-1.22,y-.19,2.85,.51,.26,blue,str(10+2*n))
            if not far:
                b(x,-y+.102,z+1.61,1.74,.076,1.61,slate)
                b(x,-y+.146,z+1.61,1.61,.036,1.48,glass)
                b(x,-y+.17,z+1.61,.062,.044,1.48,white)
                for i in range(3): b(x+span/2-.21-i*.135,y-.34,z+1.78,.065,.49,3,accent)
    z=floors*3.3
    if motel: roof(w+1.1,d+2,z,True,-.7)
    else:
        b(0,-.7,z+.15,w+.53,d+1.81,.3,white)
        b(0,2,z+1.21,w*.48,3.42,1.82,cream)
        b(0,2,z+2.18,w*.48+.34,3.73,.12,slate)
        tank(-w*.29,-1.3,z+.3)
        for i in D: b(i*w/2,0,z+.57,.16,d,.55,white)
        b(0,y,z+.57,w,.17,.55,white)
        if not far:
            for x in line(6,w): b(x,y-.45,z+.41,.085,1.93,.2,wood)


def component(k):
    if k.startswith('mai-'):
        roof(4.8,5,.15,k=='mai-ton')
    elif k=='nhip-tuong':
        b(0,0,1.5,3,.18,3,plaster)
        b(0,0,.18,3,.225,.36,slate)
        for j in D:
            b(1.4*j,0,1.5,.2,.25,3,cream)
            if not far: b(1.4*j,0,2.77,.24,.285,.12,white)
        b(0,0,2.95,3,.3,.1,white)
    elif k in ('cua-xep','cua-cuon'):
        for i in D:
            b(1.52*i,0,1.35,.108,.13,2.7,slate)
            collider((1.52*i,0,1.35),(.108,.13,2.7))
        b(0,0,2.72,3.22,.32,.29,slate,.045)
        if k=='cua-cuon':
            with part('La cuon',(0,0,2.63)):
                b(0,0,1.57,2.96,.046,2.17,steel)
                b(0,0,.48,2.99,.11,.08,ink)
                if not far:
                    for z in line(20,2.15,1.57): b(0,-.03,z,2.96,.023,.021,slate)
                    for x in D: b(x,-.065,.61,.21,.042,.05,ink)
        else:
            for i in D:
                with part('Canh '+str(i),(1.49*i,0,1.34)):
                    for x in line(6 if far else 10,1.48,.75*i):
                        b(x,0,1.29,.089,.092,2.58,teal)
                        if not far:
                            for j in D:
                                for t in range(4):
                                    b(x,-.062,.36+t*.61,.031,.02,.71,steel,rot=(0,.43*j,0))
                    b(.053*i,-.076,1.3,.094,.06,2.6,slate)
                    post(.06*i,-.138,.89,.34,.024,steel)
    elif k=='o-thoang':
        for z in [.038,.76]: b(0,0,z,2.1,.14,.076,cream)
        if far:
            for x in line(9,2.34): b(x,0,.399,.064,.119,.687,clay)
            return
        for x in line(8,2.08):
            for j in D:
                b(x+j*.125,0,.4,.028,.112,.73,clay)
                for a in D: b(x,0,.4+j*.17,.036,.114,.404,clay,rot=(0,.59*a,0))
    elif k in ('cong-sat','hang-rao'):
        gate=k=='cong-sat'
        for i in D:
            b(i*1.58,0,1,.23,.25,2,cream)
            b(i*1.58,0,1.98,.32,.35,.12,slate,.02)
            collider((i*1.58,0,1),(.23,.25,2))
            with part('Khung '+str(i),(1.46*i,0,0)):
                for z in [.18,.36,1.23,1.44]: b(.74*i,0,z,1.44,.071,.058,ink)
                if gate:
                    b(.74*i,0,.68,1.41,.053,1.08,teal)
                    if not far:
                        for j in D: b(.74*i,-.04,.69,.042,.025,1.52,ochre,rot=(0,j*.987,0))
                for x in line(6 if far else 10,1.44,.74*i):
                    h=(1.93-.26*x*x/2 if gate else 1.62)
                    b(x,0,.5*h+.059,.038,.038,h-.118,ink)
                    if not far: rod((x,0,h),(x,0,h+.124),.056,gold,5,.005)
        if not gate: collider((0,0,.85),(2.95,.08,1.6))
    elif k=='bon-nuoc': tank(0,0,0)
    elif k=='may-lanh':
        b(0,0,.167,.93,.26,.334,white,.052)
        b(0,-.117,.072,.818,.057,.066,slate)
        if not far:
            for i in range(3): b(0,-.149,.05+.022*i,.813,.018,.009,steel)
            for x in line(15,.8): b(x,.016,.334,.023,.117,.004,slate)
            disk(.36,-.13,.167,.013,.007,leaf)
            text('24',(.24,-.133,.169),.043,teal)
    elif k=='dong-ho-dien':
        b(0,0,.206,.26,.13,.412,steel,.02)
        b(0,-.069,.244,.206,.04,.228,ink,.009)
        disk(0,-.09,.254,.09,.015,cream)
        b(0,-.103,.263,.13,.014,.038,ink)
        if not far:
            text('06978',(0,-.111,.263),.026,white)
            for x in D: b(.045*x,-.085,.073,.034,.077,.054,ruby)
    elif k=='so-nha': sign(0,0,.14,.46,.28,blue,'28A')
    else:
        w=4 if k=='bien-ngang' else 1
        b(0,0,.5,w,.09,1,slate,.025)
        b(0,-.051,.5,w-.053,.03,.945,cream)
        anchor('Logo',(0,-.07,.5))
        if not far:
            for i,j in product(D,repeat=2): disk(i*(w/2-.06),-.065,.5+.44*j,.013,.009,steel)

def legs(x,y,z,w,d,h,col,r=.04,flare=0):
    for i,j in product(D,repeat=2):
        a,bx=i*w*.5,j*d*.5
        rod((x+a+i*flare,y+bx+j*flare,z),(x+a,y+bx,z+h),r*.86,col,6,r)

def table(x,y,z,w,d,h,c,base):
    b(x,y,z+h-.035,w,d,.07,c,.02)
    legs(x,y,z,w-.14,d-.14,h-.055,base,.032)
    b(x,y,z+h-.091,w-.104,d-.107,.068,base)

def chair(x,y,z,c,side=1):
    b(x,y,z+.427,.421,.41,.06,c,.023)
    legs(x,y,z,.289,.295,.42,c,.035,.049)
    for i in D:
        rod((x+i*.168,y+.17*side,z+.413),(x+i*.177,y+.228*side,z+.82),.025,c,7)
    b(x,y+.215*side,z+.768,.411,.062,.134,c,.024,(-.13*side,0,0))
    if not far:
        for a in line(4,.33,x):
            rod((a,y+.17*side,z+.453),(a,y+.211*side,z+.71),.012,c,5)

def fan(x,y,z):
    post(x,y,z,.05,.239,teal)
    post(x,y,z+.05,.54,.052,teal)
    post(x,y,z+.59,.38,.028,steel)
    fan_head(x,y,z)

def fan_head(x,y,z):
    disk(x,y,z+.96,.096,.195,teal)
    with part('Canh quat',(x,y-.119,z+.96)):
        for i in range(3):
            a=i*pi*2/3
            ball((x+.093*sin(a),y-.119,z+.96+.093*cos(a)),(.059,.015,.107),sky,(0,a+.31,0),n=10)
    disk(x,y-.167,z+.96,.046,.045,teal)
    n=9 if far else 24
    for i in range(n):
        a=i*2*pi/n
        p=(x+.219*sin(a),y-.12,z+.96+.219*cos(a))
        q=(x+.219*sin(a+2*pi/n),y-.12,z+.96+.219*cos(a+2*pi/n))
        rod(p,q,.006,slate,5)
        if not far:
            rod(p,(x,y-.19,z+.96),.0027,slate,4)
            if i%4==0: rod(p,(x,y,z+.96),.003,slate,4)

def furniture(k):
    if k=='ban-nhua':
        table(0,0,0,.86,.76,.64,red,red)
        for i in D: b(i*.321,0,.26,.03,.64,.044,red)
    elif k=='ghe-nhua':
        chair(0,0,0,teal)
        anchor('Ngoi',(0,0,.46))
    elif k=='phan-go':
        for x in line(3,1.66): b(x,0,.406,.55,2.01,.109,grain,.013)
        legs(0,0,0,1.42,1.76,.36,dark,.089)
        for j in D:
            b(0,.914*j,.295,1.568,.09,.117,wood,.014)
            b(.747*j,0,.295,.09,1.86,.117,wood,.014)
        logo('nep-go',(.62,-.965,.288),.22)
    elif k=='vong-xep':
        for i in D:
            rod((i*.82,-.427,.037),(i*.82,.427,.037),.039,slate)
            for j in D: rod((.776*i,.33*j,.068),(1.15*i,0,1.03),.03,steel)
        rod((-.82,0,.081),(.82,0,.081),.035,steel)
        n=8 if far else 20
        def p(i,j):
            u=i*2/n-1
            return (1.14*u,j*.396*(1-.97*u*u),.382+.649*u*u+.13*j*j*(1-u*u))
        for i in range(n):
            for j in range(-3,3):
                v=[p(i,j/3),p(i+1,j/3),p(i+1,(j+1)/3),p(i,(j+1)/3)]
                mesh(v,[(0,1,2,3)],teal if abs(j+.5)<2 else ochre)
            for j in D: rod(p(i,j),p(i+1,j),.011,cream,5)
        anchor('Ngoi',(0,0,.385))
    elif k=='quat-dung': fan(0,0,0)
    elif k=='noi-com':
        post(0,0,0,.034,.124,ink)
        post(0,0,.034,.178,.155,white)
        b(0,-.148,.104,.129,.041,.087,teal,.013)
        b(0,-.177,.087,.056,.023,.03,cream,.009)
        for i in D: b(.169*i,0,.171,.055,.112,.04,teal,.013)
        with part('Nap',(0,.15,.21)):
            post(0,0,.21,.022,.158,teal)
            ball((0,0,.228),(.15,.15,.039),cream)
            b(0,0,.275,.124,.035,.022,teal,.009)
    elif k=='bep-gas':
        b(0,0,.061,.744,.42,.122,ink,.021)
        b(0,-.205,.064,.707,.019,.095,steel,.008)
        for i in D:
            x=.191*i
            post(x,0,.122,.017,.129,slate)
            post(x,0,.139,.011,.066,ochre)
            post(x,0,.15,.009,.046,ink)
            disk(x,-.237,.067,.032,.049,ink)
            if not far:
                for j in range(6):
                    t=pi*j/3
                    b(x+.105*cos(t),.105*sin(t),.157,.067,.017,.054,ink,.004,(0,0,t))
    elif k=='tu-lanh':
        b(0,.039,.89,.688,.604,1.78,slate,.025)
        for z,h in [(.601,1.17),(1.493,.58)]:
            with part('Cua '+str(z),(.335,-.276,z)):
                b(0,-.302,z,.681,.081,h,steel,.019)
                b(-.263,-.36,1.35 if z>1 else .98,.029,.051,.234,ink,.009)
        if not far:
            b(.16,-.346,1.52,.113,.016,.284,ink,.007)
            text('04',(.16,-.357,1.585),.042,sky)
    elif k=='ke-tivi':
        for z in [.126,.48]: b(0,0,z,1.81,.45,.045,grain,.009)
        legs(0,0,0,1.59,.295,.11,dark)
        b(0,.21,.304,1.744,.031,.312,wood)
        for x in [-.858,-.313,.313,.858]: b(x,0,.302,.033,.417,.321,dark)
        for i in D:
            b(.584*i,-.211,.302,.501,.04,.304,oaky,.008)
            b(.584*i,-.246,.386,.131,.024,.016,gold)
        b(0,0,.295,.603,.408,.021,wood)
        logo('nep-go',(.59,-.233,.259),.196)
    elif k=='chau-rua':
        legs(0,0,0,.944,.487,.806,steel,.022)
        b(0,0,.705,1.04,.557,.205,slate,.037)
        b(0,0,.809,1.1,.599,.031,steel,.012)
        for i in D:
            b(i*.257,0,.827,.46,.471,.01,glass,.004)
            post(.257*i,0,.833,.004,.031,ink)
        for a,c in zip([(0,.258,.818),(0,.258,1.153),(-.15,.09,1.153)],[(0,.258,1.153),(-.15,.09,1.153),(-.15,.09,1.09)]): rod(a,c,.018,steel)
        for y in D: b(0,.243*y,.19,.959,.034,.039,steel)
    elif k=='gian-phoi':
        for i in D:
            for j in D:
                rod((.855*i,j*.478,.017),(.855*i,-j*.256,1.43),.018,steel)
            rod((-.855,i*.478,.017),(.855,i*.478,.017),.017,slate)
        laundry(0,-.256,1.43)
        rod((-.855,.256,1.43),(.855,.256,1.43),.021,slate)


def build(k,g,name,distant):
    global far
    far=distant
    if g=='nha-vung-mien' or k=='nha-ton-hien': rural(k)
    elif g=='nha-o': urban(k)
    elif g=='lap-ghep': component(k)
    elif g=='noi-that': furniture(k)
    elif k in BUILDINGS: building(k,name)
    elif g=='thuong-mai': mall(k)
    elif g=='y-te': health(k)
    elif g=='giao-duc': education(k)
    elif g=='cong-cong': community(k)
    else: raise KeyError(k)


# (nhịp mỗi bên, số tầng, chiều sâu, màu nhấn, mặt tường, thương hiệu)
BUILDINGS={
    'trung-tam-thuong-mai':(4,3,18,ink,white,'san-may'),
    'mam-non':(2,1,7,teal,ochre,'mam-khoi'),
    'tieu-hoc':(3,2,8,red,ochre,None),
    'thcs':(4,2,8,teal,cream,None),
    'thpt':(4,3,9,clay,ochre,None),
    'dai-hoc':(5,4,13,blue,white,None),
    'thu-vien':(2,2,10,wood,cream,None),
    'phong-kham':(1,2,8,teal,white,'nhip-vuon'),
    'khoa-cap-cuu':(2,1,10,ruby,white,None),
    'nha-van-hoa':(2,1,9,ruby,ochre,None),
    'ben-xe':(3,1,9,blue,cream,None),
    'nha-ve-sinh':(1,1,4,teal,white,None),
    'tram-cuu-hoa':(2,2,11,red,cream,None)
}

def flag(x,y,z,h):
    b(x,y,z+.12,.84,.84,.24,slate)
    b(x,y,z+.31,.56,.56,.14,cream)
    post(x,y,z+.38,h-.38,.043,steel)
    ball((x,y,z+h),.071,gold,n=8)
    w=h*.33
    def pt(u,v):
        return (x+w*u,y+.059*w*sin(7*u),z+h-.11-w*v/1.5+.028*w*sin(6*u))
    for i in range(10):
        a,bx=i/10,(i+1)/10
        mesh([pt(a,0),pt(a,1),pt(bx,1),pt(bx,0)],[(0,1,2,3)],'DA251D')
    for j in D:
        def star(u,v):
            a,bx,c=pt(u,v)
            return (a,bx+j*.026*w,c)
        vs=[star(.5,.5)]
        for i in range(10):
            t=i*pi/5
            r=.2 if i%2==0 else .0764
            vs.append(star(.5+r*sin(t),.5-1.5*r*cos(t)))
        mesh(vs,[(0,i+1,(i+1)%10+1) if j>0 else (0,(i+1)%10+1,i+1) for i in range(10)],'FFFF00')

def cross(x,y,z,s,c):
    b(x,y,z,s*.31,.12,s,c)
    for i in D: b(x+i*s*.326,y,z,s*.35,.12,.31*s,c)

def mall_portal(w,y,h):
    # Deep bronze portal, folded canopy with splayed supports and roof lantern.
    bronze='AE713E'
    b(0,y-.86,10.968,15.58,1.42,8.756,ink,.176)
    b(0,y-1.671,10.624,14.41,.289,7.422,glass)
    b(0,y-1.952,11.627,14.198,.314,3.988,ink,.088)
    logo('san-may',(0,y-2.127,11.627),13.807)
    b(0,y-.277,15.442,16.621,3.65,.327,ochre,.11)
    b(0,y+1.72,h+1.042,14.921,4.37,2.266,slate)
    for j in D:
        b(7.657*j,y-1.12,9.549,.772,1.877,11.684,bronze)
        b(7.657*j,y-2.127,9.549,.171,.211,11.684,ochre)
        b(3.673*j,y-.761,5.474,7.006,.992,2.979,glass)
        if j==1 and not far:
            for a in line(15,14.212):
                b(a,y-1.856,8.319,.089,.151,2.719,steel)
                b(a,y-1.856,13.98,.089,.151,.794,steel)
        x=12.82*j
        for t in range(3):
            b(x,y-.878,4.074+t*4.421,9.377,1.716,.264,white)
            b(x,y-1.737,4.162+t*4.421,9.377,.127,.131,bronze)
        for t in range(2):
            b(x,y-1.239,4.439+t*4.421,8.68,.911,.468,ink)
            for a in line(8,8.462,x):
                ball((a,y-1.329,4.743+t*4.421),(.632,.421,.334),leaf if a%2>1 else lime,n=7)
        # Vertical directory at the two outer edges.
        x=18.162*j
        b(x,y-.847,7.047,2.756,1.439,13.921,ink,.086)
        for i in D: b(x+i*1.258,y-1.589,7.047,.135,.189,13.923,ochre)
        for i,label in enumerate(['03','02','01']):
            b(x,y-1.618,11.313-3.724*i,2.181,.172,3.347,[ruby,teal,bronze][i])
            if not far:
                text(label,(x,y-1.719,11.794-3.724*i),1.15,white)
                text(['PHIM','ĂN','SẮM'][i],(x,y-1.719,10.465-3.724*i),.526,white)
        # Raised arrival deck, planting beds and tree clusters.
        b(j*9.891,y-3.044,.318,4.29,3.011,.636,cream,.087)
        b(j*9.891,y-3.044,.655,4.137,2.872,.064,dark)
        collider((j*9.891,y-3.044,.348),(4.29,3.011,.696))
        for t in D:
            palm(j*9.891+t*.923,y-3.044,1.177 if t>0 else .936)
        for a in line(6,4.07,j*9.891): ball((a,y-4.127,.847),(.441,.361,.433),leaf if a%2>1 else lime,n=7)
        for i in D:
            rod((j*5.336,y-4.896,.02),(j*5.336+i*1.731,y-5.446,4.59),.19,bronze,8,.126)
        collider((j*5.336,y-4.896,2.3),(.53,.52,4.6))
        for t in range(4): post(j*(2.9+t*1.146),y-6.797,0,.896,.121,slate)
    for a in line(11,17.6):
        depth=6.82-.042*a*a
        b(a,y-depth/2,4.391,1.606,depth,.291,ink)
        b(a,y-depth,4.524,1.616,.19,.39,ochre)
        b(a,y-depth*.5,4.647,1.47,depth-.202,.219,sky)
        if not far:
            b(a,y-depth+.098,4.173,1.19,.233,.128,white)
            b(a,y-depth*.5,4.793,.064,depth-.341,.073,cream)

def school_detail(k,w,y,h,dy):
    if k=='thpt':
        # Tall central clock bay over a portico.
        q=y-dy-1.122
        b(0,q+1.264,(h+7.11)/2,5.67,2.562,h-.371,cream)
        b(0,q-.019,h-1.867,4.648,.238,h-4.753,clay)
        b(0,q-.149,h-3.189,3.97,.157,h-7.823,glass)
        if not far:
            for x in line(7,3.91): b(x,q-.265,h-3.189,.091,.157,h-7.823,cream)
        for i in D:
            b(2.578*i,q-.12,(h+3.372)/2,.479,.602,h+3.372,cream)
            b(2.578*i,q-.134,.631,.595,.696,1.262,clay)
            collider((2.578*i,q-.12,(h+3.372)/2),(.479,.602,h+3.372))
            b(1.613*i,q+1.458,h+3.84,3.54,4.356,.197,tile,rot=(0,.353*i,0))
            b(1.613*i,q-.77,h+3.84,3.625,.18,.229,clay,rot=(0,.353*i,0))
        mesh([(-3.257,q-.565,h+3.261),(3.257,q-.565,h+3.261),(0,q-.565,h+4.44)],[(0,1,2)],cream)
        disk(0,q-.239,h+1.398,1.231,.33,clay)
        disk(0,q-.428,h+1.398,1.024,.13,white)
        if not far:
            for j in range(12):
                a=j*pi/6
                b(.882*sin(a),q-.533,h+1.398+.882*cos(a),.052,.039,.155,ink,rot=(0,a,0))
        rod((0,q-.557,h+1.398),(-.49,q-.557,h+1.659),.044,ink,6)
        rod((0,q-.557,h+1.398),(.419,q-.557,h+2.016),.032,ink,6)
    elif k=='thcs':
        # Breezeblock stair tower with staggered external sunshades.
        x=w/2-1.63
        b(x,y-dy,h*.5+1.557,4.052,4.67,h+3.114,cream)
        collider((x,y-dy,h*.5+1.557),(4.052,4.67,h+3.114))
        b(x,y-dy-2.367,h*.5+1.557,3.498,.167,h+2.59,teal)
        b(x,y-dy,h+3.145,4.598,5.086,.234,teal)
        for j in range(3):
            z=1.713+j*3.168
            b(x,y-dy-2.474,z,2.582,.085,2.149,ink)
            b(x,y-dy-2.746,z-1.094,3.304,.707,.172,cream)
            if not far:
                for a in line(7,2.54,x):
                    b(a,y-dy-2.634,z,.14,.34,2.189,white,rot=(0,0,.418))
        if not far:
            for t in line(4,11,-9.56): plant(t,y-dy-.458,0,1.59)
    elif k=='tieu-hoc':
        for n in [-3,-2,-1,1,2,3]:
            x=n*3.72
            c=[teal,blue,red][abs(n)-1]
            b(x,y-dy-.184,3.834,1.912,.19,.763,c,.09)
            if not far: text('LỚP '+str(abs(n))+('A' if n<0 else 'B'),(x,y-dy-.295,3.834),.305,white)
            b(x,y-dy-.568,.278,2.57,.703,.556,clay)
            for a in line(5,2.388,x):
                ball((a,y-dy-.568,.703),(.338,.339,.411),leaf if a%2>1 else lime,n=7)
                if not far: ball((a,y-dy-.762,.987),.119,gold if n%2 else red,n=6)

def building(k,name,extra_depth=0,reception=True):
    side,floors,d,accent,wall,brand=BUILDINGS[k]
    d+=extra_depth
    school=k in ('mam-non','tieu-hoc','thcs','thpt','dai-hoc')
    center=k=='trung-tam-thuong-mai'
    glasswall=k in ('trung-tam-thuong-mai','dai-hoc','thu-vien')
    fire=k=='tram-cuu-hoa'
    medical=k in ('phong-kham','khoa-cap-cuu')
    tiled=k in ('mam-non','tieu-hoc','thcs','thpt','nha-van-hoa')
    dy=2.12 if tiled else .51
    span=4.45 if fire or center else 3.72
    w=(side*2+1)*span
    H=4.34 if fire or center else 3.68
    h=H*floors
    y=-d/2
    # Raised floor slabs and perimeter walls, independent entrance for pedestrians.
    for i in D:
        b(i*w/2,0,h/2,.21,d,h,wall)
        collider((i*w/2,0,h/2),(.21,d,h))
        if not far:
            for f in range(floors):
                for t in line(max(1,int(d/3.5)),d):
                    b(i*(w/2+.118),t,1.93+f*H,.08,2.15,1.71,glass)
                    for a in D: b(i*(w/2+.191),t+.51*a,1.93+f*H,.084,.076,1.72,white)
                    b(i*(w/2+.224),t,2.826+f*H,.36,2.51,.13,accent)
    b(0,-y,h/2,w,.2,h,wall)
    collider((0,-y,h/2),(w,.2,h))
    for f in range(floors):
        z=H*f
        b(0,-dy/2,z+.133,w+.42,d+dy+.26,.266,cream)
        collider((0,-dy/2,z+.133),(w+.42,d+dy+.26,.266))
        b(0,y-dy-.155,z+.129,w+.44,.105,.158,accent)
        for j in range(-side,side+1):
            x=j*span
            if f==0 and j==0:
                for i in D:
                    b(i*(span*.25+.63),y,1.58,span*.5-1.26,.22,2.64,accent)
                    collider((i*(span*.25+.63),y,1.58),(span*.5-1.26,.22,2.64))
                door(0,y,.266,2.52,2.58,ink)
                b(0,y,(H+2.9)/2,span,.23,H-2.9,wall)
            elif fire and f==0:
                b(x,y,z+2.29,span,.24,4.06,accent)
                b(x,y-.162,z+2.11,span-.38,.12,3.7,slate)
                if not far:
                    for a in line(10,3.63,2.11): b(x,y-.24,a,span-.41,.033,.043,steel)
                    for a in line(3,span-.63,x): b(a,y-.28,2.22,.99,.064,.44,sky)
                    text(str(j+3),(x,y-.272,3.21),.51,white)
                collider((x,y,2.29),(span,.24,4.06))
            else:
                b(x,y,z+H/2+.132,span,.22,H-.264,wall)
                collider((x,y,z+H/2+.132),(span,.22,H-.264))
                if glasswall:
                    window(x,y-.11,z+H/2+.15,span-.14,H-.45,ink)
                    if center and f==2 and j%2:
                        b(x,y-.467,z+H/2+.15,span-.12,.19,H-.27,accent)
                        if not far:
                            for a in line(8,span-.32,x): b(a,y-.604,z+H/2+.15,.084,.178,H-.48,ochre,rot=(0,0,.41))
                else:
                    window(x,y-.11,z+H*.54,2.38,1.79,teal if school else slate)
                if not far:
                    b(x,-y+.12,z+1.88,2.45,.11,1.63,glass)
                    b(x,-y+.19,z+1.88,.079,.046,1.69,white)
            if tiled:
                if f>0:
                    b(x,y-dy+.11,z+.47,span,.14,.42,wall)
                    b(x,y-dy+.11,z+1.36,span,.14,.107,accent)
                    if far: b(x,y-dy+.11,z+1,span,.068,.61,steel)
                    else:
                        for t in line(10,span,x): b(t,y-dy+.11,z+1,.05,.05,.66,cream)
                if j!=-side:
                    a=x-span/2
                    b(a,y-dy+.115,z+H/2,.252,.252,H,white)
                    b(a,y-dy+.115,z+.52,.335,.335,.51,accent)
                    collider((a,y-dy+.115,z+H/2),(.33,.33,H))
            elif not far and (center or medical or k=='dai-hoc'):
                b(x-span/2,y-.37,z+H/2,.18,.31,H,white)
    b(0,-dy/2,h+.106,w+.68,d+dy+.48,.212,white)
    b(0,y-dy-.264,h+.12,w+.69,.12,.17,accent)
    if tiled:
        roof(w+1.13,d+dy+1,h+.277,False,-dy/2)
    else:
        b(0,0,h+.42,w,.21,.4,steel)
        for i in D: b(0,y*i,h+.45,w+.08,.21,.5,wall)
        if not far:
            for a in line(max(side,1),w*.58):
                b(a,.54,h+.693,1.69,2.12,.95,steel,.032)
                post(a,.54,h+1.17,.046,.68,slate)
    # Projected entrance pavilion. Brand boards are separate objects.
    canopy=4 if k in ('ben-xe','khoa-cap-cuu') else dy+1.58
    cw=w if k=='ben-xe' else 8.2 if medical or center else 5.78
    b(0,y-canopy/2,3.172,cw,canopy,.29,white)
    b(0,y-canopy+.01,3.33,cw+.06,.19,.29,accent)
    for i in D:
        b(i*(cw/2-.29),y-canopy+.34,1.55,.28,.34,3.1,accent)
        collider((i*(cw/2-.29),y-canopy+.34,1.55),(.28,.34,3.1))
        if not far:
            plant(i*(cw/2-.39),y-canopy-.29,0,1.42)
            for t in range(3):
                b(i*(cw/2-.29),y-canopy+.34,.29+.13*t,.296,.369,.067,white)
    if brand:
        bw=6.18 if center else 5.1
        b(0,y-canopy-.054,3.76,bw+.14,.19,bw*.25+.12,accent,.03)
        logo(brand,(0,y-canopy-.157,3.76),bw)
    else:
        sign(0,y-canopy-.14,3.587,min(6.6,cw),1,accent,name.upper(),gold if tiled else white)
    for a in range(2):
        b(0,y-dy-.42-.635*a,.088-.044*a,4.13,.646,.176-.088*a,steel)
    if center: mall_portal(w,y,h)
    if k=='dai-hoc' or k=='thu-vien':
        for i in D:
            for j in range(3):
                x=(2.14+j*.359)*i
                b(x,y-.851,(h+.59)/2,.177,.553,h+.59,oaky if k=='thu-vien' else blue)
        disk(0,y-.57,h-.99,.829,.144,accent)
        if not far:
            disk(0,y-.662,h-.99,.719,.062,cream)
            rod((0,y-.717,h-.99),(.36,y-.717,h-.72),.035,ink)
            rod((0,y-.717,h-.99),(0,y-.717,h-.47),.036,ink)
    if medical:
        cross(-cw*.396,y-canopy-.15,3.586,.792,teal)
        for i in D: b(i*(w/4+1.03),y-.228,.691,w/2-2.06,.098,.443,teal)
    if school and k!='mam-non':
        flag(w*.309,y-dy-2.82,0,6.32)
        school_detail(k,w,y,h,dy)
    if k=='mam-non':
        for t,x in enumerate(line(22,w)):
            if abs(x)<2.53: continue
            b(x,y-4.7,.488,.278,.093,.976,[teal,ruby,blue,gold][t%4],.041)
        for i in D: b(i*(w/4+1.15),y-4.658,.395,w/2-2.28,.092,.124,white)
        if not far:
            for i in D:
                for a in range(6):
                    t=pi*a/3
                    disk(i*5.1+.46*cos(t),y-2.375,3.28+.46*sin(t),.274,.11,red)
                disk(i*5.1,y-2.47,3.28,.338,.1,gold)
    if k=='ben-xe':
        for i in D:
            for t in [1,2]:
                sign(i*(t+.36)*span,y-canopy-.114,3.157,2.13,.526,blue,'BẾN '+str(t+(2 if i>0 else 0)))
    if k=='nha-van-hoa':
        disk(0,y-1.81,h+1.07,.57,.17,ruby)
        if not far:
            for j in range(12):
                a=j*pi/6
                b(.316*sin(a),y-1.919,h+1.07+.316*cos(a),.081,.05,.24,gold,rot=(0,a,0))
    if not far and reception:
        # Visible reception area, warm wall behind it.
        b(0,1,1.695,5.85,.174,2.858,accent)
        b(0,.341,.761,3.52,.67,.99,grain)
        b(0,.341,1.286,3.75,.773,.086,white,.024)
        b(.746,.326,1.529,.486,.139,.4,ink,.022)
        plant(-2.11,.418,.266)
        collider((0,.34,.78),(3.74,.773,1.028))
        if brand: logo(brand,(0,.909,2.228),2.32)


def wayfinding(health=False):
    c=teal if health else ink
    b(0,0,.059,1.09,.478,.118,slate,.029)
    b(0,0,1.107,.936,.167,2.033,c,.041)
    b(0,-.084,1.274,.853,.026,1.077,white)
    if health:
        cross(0,-.091,1.964,.215,white)
        labels=['TIẾP NHẬN','KHÁM BỆNH','XÉT NGHIỆM','NHÀ THUỐC']
    else:
        logo('san-may',(0,-.088,1.965),.759)
        labels=['01   MUA SẮM','02   ẨM THỰC','03   RẠP PHIM','B1   BÃI XE']
    for j,label in enumerate(labels):
        z=1.661-j*.247
        b(0,-.101,z-.119,.767,.011,.008,c)
        if not far: text(label,(-.062,-.106,z),.071,c)
        i=1 if j%2 else -1
        for t in D: b(.337,-.106,z+t*.022,.012,.01,.073,c,rot=(0,-i*t*.78,0))

def escalator(x,y,z):
    # y is foot, rise to the upper storey along +Y.
    angle=atan2(3.6,6.4)
    length=hypot(3.6,6.4)
    b(x,y+3.388,z+1.827,1.48,length-.436,.28,slate,rot=(angle,0,0))
    b(x,y+.176,z+.056,1.478,.421,.112,slate)
    for j in D:
        a=x+j*.716
        b(a,y+3.2,z+2.26,.107,length,.848,sky,rot=(angle,0,0))
        b(a,y+3.2,z+2.78,.13,length+.4,.103,ink,.026,(angle,0,0))
        for i in [0,1]:
            b(a,y+i*6.4+.23*(2*i-1),z+i*3.6+.75,.114,.71,.577,sky,.05)
            b(a,y+i*6.4+.23*(2*i-1),z+i*3.6+.98,.141,.683,.109,ink,.022)
    if not far:
        for i in range(20):
            b(x,y+.16+i*.32,z+.181+i*.18,1.334,.32,.256,steel)
            b(x,y+.025+i*.32,z+.31+i*.18,1.33,.04,.007,gold)
            collider((x,y+.16+i*.32,z+.181+i*.18),(1.334,.32,.256))
    for i in [0,1]:
        b(x,y-.42+i*7.24,z+.119+i*3.6,1.568,.85,.233,slate,.021)
        if not far: b(x,y-.413+i*7.24,z+.238+i*3.6,1.32,.767,.019,steel)

def stall(x,y,c):
    b(x,y+1.04,1.595,3.93,.165,3.19,c)
    b(x,y-.28,3.085,4,2.91,.21,cream)
    b(x,y-.984,.529,3.85,.742,1.058,grain)
    b(x,y-.984,1.097,3.96,.824,.077,white,.019)
    b(x,y-1.714,2.767,3.944,.19,.582,c)
    for i in D:
        b(x+i*1.89,y-.284,1.56,.14,2.65,3.12,c)
        b(x+i*1.89,y-1.635,1.56,.155,.126,3.12,ochre)
        collider((x+i*1.89,y-.284,1.56),(.14,2.65,3.12))
    collider((x,y-.984,.568),(3.96,.824,1.136))
    collider((x,y+1.04,1.595),(3.93,.165,3.19))
    for z in [1.184,1.794,2.426]:
        b(x,y+.724,z,3.41,.436,.071,oaky)
        if not far:
            for j,a in enumerate(line(11,3.31,x)):
                h=.216+j%3*.054
                b(a,y+.727,z+.036+h/2,.217,.304,h,[gold,cream,red,sky][j%4],.01)
                b(a,y+.564,z+.037+.48*h,.172,.024,.064,white)
    b(x+.97,y-.961,1.319,.475,.128,.371,ink,.02)
    b(x+.97,y-1.033,1.319,.429,.028,.316,glass)
    if not far:
        for a in line(5,3.6,x): post(a,y-1.351,2.914,.067,.091,gold)

def mall(k):
    if k=='bien-tang': wayfinding()
    elif k=='thang-cuon': escalator(0,-3.2,0)
    elif k=='thang-may':
        b(0,0,1.606,2.61,2.48,3.212,slate,.041)
        b(0,-1.25,1.23,1.85,.146,2.46,ink)
        for i in D:
            with part('Cua '+str(i),(i*.856,-1.34,0)):
                b(i*.429,-1.339,1.182,.847,.064,2.338,steel)
                if not far:
                    b(i*.429,-1.376,1.78,.114,.014,.58,glass)
                    b(i*.429,-1.375,.116,.82,.022,.122,slate)
        b(1.067,-1.267,1.175,.151,.073,.557,ink,.01)
        for j in D: disk(1.067,-1.313,1.175+j*.092,.037,.028,gold if j>0 else steel)
        sign(0,-1.302,2.665,.412,.227,ink,'02',gold)
        logo('san-may',(0,-1.252,2.983),1.068)
        b(0,-1.361,.022,1.924,.38,.044,steel)
    elif k=='gian-ghep':
        stall(0,0,teal)
        anchor('Logo',(0,-1.818,2.767))
    elif k=='sanh-thong-tang':
        b(0,0,.106,16,13,.212,cream)
        collider((0,0,.106),(16,13,.212))
        b(0,6.39,3.614,16,.22,7.228,ink)
        collider((0,6.39,3.614),(16,.22,7.228))
        b(0,5.031,3.673,16,2.94,.287,white)
        b(0,3.58,4.287,16,.098,.937,sky)
        b(0,3.58,4.778,16,.119,.074,ink)
        for i in D:
            x=i*6.31
            b(x,-1.454,3.673,3.373,10.09,.287,white)
            b(i*4.657,-1.454,4.287,.095,10.09,.937,sky)
            b(i*4.657,-1.454,4.778,.102,10.09,.074,ink)
            for y in [-5.61,.12,4.51]:
                post(i*7.27,y,.212,6.97,.327,wood)
                post(i*7.27,y,.212,.412,.39,gold)
                collider((i*7.27,y,3.697),(.66,.66,6.97))
            plant(i*4.61,-5.28,.212,2.37)
            for y in line(5,12):
                b(i*7.27,y,7.177,.423,2.3,.17,ochre)
        for x in line(12,15.86):
            b(x,0,7.297,.122,13,.23,white)
            if not far: b(x,6.16,3.761,.109,.252,6.82,oaky)
        logo('san-may',(0,5.988,5.764),5.24)
        escalator(0,-3.224,0)
    elif k=='rap-phim':
        b(0,0,.123,11,8,.246,ink)
        collider((0,0,.123),(11,8,.246))
        b(0,3.95,2.759,11,.251,5.518,ruby)
        collider((0,3.95,2.759),(11,.251,5.518))
        b(0,3.76,3.08,8.91,.185,4.127,ink)
        b(0,3.654,3.08,8.68,.089,3.935,cream)
        for t in range(3):
            y=.52-1.68*t
            z=.246+t*.278
            b(0,y-.158,z+.114,10.87,1.68,.228,slate)
            collider((0,y-.158,z+.114),(10.87,1.68,.228))
            for x in line(10,9):
                p=x+(.465 if x>0 else -.465)
                b(p,y,z+.489,.697,.675,.394,ruby,.074)
                b(p,y-.296,z+.836,.739,.197,.964,red,.079,(-.125,0,0))
                anchor('Ghe '+str(t)+' '+str(x),(p,y,z+.695))
                if not far:
                    for i in D: b(p+i*.386,y,z+.679,.098,.711,.181,ink,.023)
        for i in D:
            b(i*5.41,0,2.662,.181,8,5.324,ink)
            collider((i*5.41,0,2.662),(.181,8,5.324))
            if not far:
                for a in line(9,7.9): b(i*5.261,a,2.996,.132,.521,4.068,ruby)
        b(0,-3.873,4.752,10.871,.219,1.102,ink)
        logo('den-bap',(0,-3.991,4.752),3.87)
        if not far:
            for x in line(21,10.53):
                for j in D: disk(x,-3.994,4.752+j*.502,.043,.039,gold)
    elif k=='khu-an-uong':
        b(0,0,.045,12,9,.09,cream)
        collider((0,0,.045),(12,9,.09))
        for x,c,n in zip([-4,0,4],[teal,ruby,wood],['CƠM','BÚN','NƯỚC']):
            stall(x,3.33,c)
            if not far: text(n,(x,1.511,2.767),.31,white)
        for x,y in product([-3.9,0,3.9],[-.099,-2.961]):
            table(x,y,.09,1.53,.81,.758,oaky,ink)
            collider((x,y,.47),(1.53,.81,.76))
            for i in D:
                for j in D: chair(x+.39*i,y+.711*j,.09,teal if j>0 else ruby,j)
    elif k=='bai-xe':
        b(0,0,.063,17,15,.126,slate)
        collider((0,0,.063),(17,15,.126))
        for i in D:
            for x in line(7,18.2): b(x,i*5.08,.134,.079,4.55,.016,cream)
            for x in line(6,15.6):
                b(x,i*6.78,.239,1.6,.215,.226,gold,.043)
                if not far:
                    for j in D: b(x+j*.44,i*6.78,.247,.238,.222,.229,ink)
        for x in line(7,15.73): b(x,0,.133,1.24,.12,.014,gold)
        post(-7.92,-2.226,.126,2.55,.061,steel)
        sign(-7.92,-2.319,2.413,.914,.914,blue,'P')
    elif k=='loi-nhap-hang':
        b(0,1,.607,8,4,1.214,slate)
        collider((0,1,.607),(8,4,1.214))
        b(0,2.93,3.21,8,.191,4.35,cream)
        collider((0,2.93,3.21),(8,.191,4.35))
        b(0,2.78,2.965,4.52,.17,3.51,steel)
        b(0,.85,5.272,8.42,4.68,.187,teal)
        sign(0,-1.55,5.161,3.843,.647,teal,'NHẬP HÀNG')
        for i in D:
            b(i*2.46,2.67,2.98,.44,.457,3.63,ink)
            b(i*2.29,-1.144,.82,.368,.31,.773,ink)
            post(i*3.603,-.52,1.214,4,.083,ink)
            if not far:
                for z in line(5,2.97,2.991): b(i*2.46,2.422,z,.422,.034,.123,gold,rot=(0,.31*i,0))
        if not far:
            for z in line(15,3.339,2.991): b(0,2.68,z,4.49,.044,.044,slate)
        b(0,-3.01,.608,3.61,4.19,.083,steel,rot=(.274,0,0))
        for t in range(8): collider((0,-4.79+.5*t,.072+.148*t),(3.61,.5,.147))


def desk(x,y,z):
    table(x,y,z,1.218,.464,.736,'D69554',slate)
    b(x,y,z+.518,1.184,.359,.034,grain)
    b(x,y-.203,z+.607,1.171,.038,.161,wood)
    for t in D:
        a=x+.291*t
        b(a,y+.449,z+.399,.412,.352,.038,oaky,.012)
        legs(a,y+.449,z,.312,.258,.381,slate,.022)
        for j in D:
            rod((a+.15*j,y+.592,z+.356),(a+.15*j,y+.633,z+.753),.02,slate,6)
        b(a,y+.647,z+.681,.41,.041,.147,wood,.009,(-.079,0,0))
        anchor(f'Hoc sinh {a} {y}',(a,y+.449,z+.418))

def education(k):
    if k=='ban-ghe-hoc-sinh':
        desk(0,-.212,0)
        if not far:
            for a in D:
                b(a*.27,-.212,.751,.209,.265,.023,teal if a>0 else blue,rot=(0,0,.15*a))
                b(a*.27,-.212,.765,.172,.224,.007,white,rot=(0,0,.15*a))
                rod((.057+a*.27,-.319,.775),(.01+a*.27,-.107,.775),.005,ruby,6)
    elif k=='phong-hoc':
        b(0,0,.071,7.8,7.5,.142,cream)
        collider((0,0,.071),(7.8,7.5,.142))
        b(0,3.69,1.922,7.8,.127,3.56,plaster)
        collider((0,3.69,1.922),(7.8,.127,3.56))
        b(-3.841,0,1.922,.127,7.5,3.56,plaster)
        collider((-3.841,0,1.922),(.127,7.5,3.56))
        b(0,3.547,1.92,4.41,.136,1.611,wood)
        b(0,3.466,1.92,4.29,.067,1.496,'184D40')
        b(0,3.342,1.132,4.35,.246,.079,grain)
        if not far:
            text('Bài tập',(0,3.424,2.39),.16,white)
            text('2 + 3 = 5',(-1.21,3.424,1.996),.203,white)
            for a,c in zip([.7,.89,1.08],[white,ochre,sky]):
                b(a,3.308,1.185,.135,.028,.028,c)
            for a in line(3,7.08):
                b(-3.751,a,2.014,.107,1.743,1.681,teal)
                b(-3.681,a,2.014,.071,1.609,1.545,sky)
                for v in line(4,1.629,a):
                    b(-3.627,v,2.014,.043,.042,1.602,cream)
                b(-3.633,a,2.352,.039,1.611,.046,white)
        table(1.93,2.363,.142,1.72,.781,.79,grain,slate)
        b(1.93,2.006,.58,1.59,.052,.542,oaky)
        chair(1.96,3.031,.142,teal)
        plant(-2.93,2.961,.142,1.29)
        for x,y in product([-2.263,0,2.263],[.844,-.791,-2.424]):
            # Students face the board at +Y.
            table(x,y,.142,1.327,.491,.735,oaky,slate)
            b(x,y+.19,.742,1.241,.069,.169,wood)
            collider((x,y,.51),(1.327,.491,.735))
            if not far:
                for i in D: chair(x+i*.329,y-.581,.142,wood,-1)
            else: b(x,y-.561,.53,1.19,.372,.095,wood)
    elif k=='trong-truong':
        for i in D:
            for j in D:
                rod((i*.36,j*.349,.037),(-i*.195,j*.299,.899),.043,grain,8)
            rod((i*.36,-.38,.041),(i*.36,.38,.041),.041,dark,8)
        rod((0,-.319,.66),(0,.319,.66),.055,wood)
        disk(0,0,1.03,.359,.747,ruby)
        ball((0,0,1.03),(.398,.393,.398),red)
        for i in D:
            disk(0,i*.384,1.03,.361,.056,dark)
            disk(0,i*.418,1.03,.332,.024,cream)
            if not far:
                for a in range(19):
                    t=a*2*pi/19
                    disk(.314*sin(t),i*.434,1.03+.314*cos(t),.013,.016,ochre)
        rod((-.312,-.516,.854),(.172,-.528,1.228),.018,oaky,8,.032)
        ball((.172,-.528,1.228),.039,dark,n=8)
    elif k=='cot-co': flag(0,0,0,6)
    elif k=='san-the-thao':
        b(0,0,.05,18,31,.1,clay)
        b(0,0,.102,15,28,.015,teal)
        collider((0,0,.05),(18,31,.1))
        b(0,0,.111,15,.069,.008,white)
        for i in D:
            b(7.49*i,0,.111,.06,28,.008,white)
            b(0,13.99*i,.111,15,.06,.008,white)
            b(0,11.06*i,.114,4.9,5.78,.014,ochre)
            b(0,8.17*i,.125,4.9,.07,.011,white)
            post(0,14.889*i,.107,3.274,.115,ink)
            rod((0,14.889*i,3.35),(0,13.17*i,3.35),.084,slate)
            b(0,13.17*i,3.597,1.851,.12,1.103,white)
            b(0,13.086*i,3.514,.621,.068,.508,red)
            b(0,13.042*i,3.514,.556,.037,.434,cream)
            collider((0,14.889*i,1.744),(.23,.23,3.274))
            for a in range(12):
                p=a*pi/6
                rod((.234*cos(p),12.795*i+.234*sin(p),3.174),(.234*cos(p+pi/6),12.795*i+.234*sin(p+pi/6),3.174),.021,red,6)
                if not far: rod((.234*cos(p),12.795*i+.234*sin(p),3.174),(.137*cos(p),12.795*i+.137*sin(p),2.807),.007,white,4)
        for y in ([-8.17,0,8.17] if not far else [0]):
            for a in range(26):
                t=(a+.5)*pi/13
                b(1.84*cos(t),y+1.84*sin(t),.128,.062,.461,.01,white,rot=(0,0,t))
    elif k=='nha-xe':
        b(0,0,.065,12,5,.13,steel)
        collider((0,0,.065),(12,5,.13))
        for x,y in product([-5.654,0,5.654],[-2.211,2.211]):
            b(x,y,1.362,.137,.137,2.724,slate)
            collider((x,y,1.362),(.137,.137,2.724))
            if not far:
                for i in D:
                    if abs(x+i)<6: rod((x,y,2.051),(x+i*.693,y,2.657),.048,slate,6)
        roof(12.65,5.63,2.691,True)
        for x in line(12,11.67):
            b(x,.041,.135,.069,4.123,.01,cream)
            if not far:
                for i in D: post(x,i*.983,.134,.653,.026,slate)
                rod((x,-.983,.787),(x,.983,.787),.029,slate)
        sign(0,-2.89,2.499,2.743,.457,blue,'NHÀ XE')

def wheel(x,y,z,r,width):
    n=8 if far else 18
    if r<.13:
        rod((x-width/2,y,z),(x+width/2,y,z),r,ink,n)
    else:
        for j in range(n):
            a=j*2*pi/n
            t=a+2*pi/n
            p=(x,y+(r-width/2)*cos(a),z+(r-width/2)*sin(a))
            q=(x,y+(r-width/2)*cos(t),z+(r-width/2)*sin(t))
            rod(p,q,width*.5,ink,7)
            if not far: rod((x,y,z),p,.003,steel,4)
    rod((x-width*.63,y,z),(x+width*.63,y,z),r*.319 if r<.13 else .042,steel,n)

def health(k):
    if k=='bang-huong-dan': wayfinding(True)
    elif k=='xe-lan':
        b(0,0,.489,.493,.425,.051,blue,.019)
        b(0,.18,.696,.481,.062,.458,blue,.023,(-.101,0,0))
        anchor('Ngoi',(0,0,.519))
        for i in D:
            x=.245*i
            with part('Banh lon '+str(i),(.313*i,.131,.302)): wheel(.313*i,.131,.302,.302,.039)
            with part('Banh nho '+str(i),(x,-.272,.083)): wheel(x,-.272,.083,.083,.037)
            rod((x,-.272,.083),(x,-.141,.485),.017,steel)
            rod((x,.13,.304),(x,.244,.952),.022,steel)
            rod((x,.221,.949),(x,.402,.949),.024,ink)
            rod((x,.131,.302),(.316*i,.131,.302),.018,slate)
            rod((x,-.245,.205),(x,.158,.285),.017,steel)
            rod((x,-.207,.362),(x,-.413,.143),.015,steel)
            b(.148*i,-.446,.14,.189,.173,.037,ink,.012)
            b(x,0,.696,.061,.407,.052,ink,.012)
            post(x,-.154,.483,.214,.015,steel)
            rod((x,.108,.256),(-x,-.167,.478),.011,slate)
    elif k in ('ban-kham','cang-cuu-thuong','giuong-benh'):
        bed=k=='giuong-benh'
        stretcher=k=='cang-cuu-thuong'
        w=.924 if bed else .691
        h=.571 if bed else .805
        col=white if bed else 'F18D35' if stretcher else teal
        b(0,0,h-.045,w+.071,2.05,.09,steel,.016)
        b(0,-.298,h+.064,w,1.405,.128,col,.043)
        with part('Dau giuong',(0,.398,h)):
            b(0,.696,h+.144,w,.626,.128,col,.041,(.262,0,0))
            if not stretcher: b(0,.788,h+.255,w*.76,.321,.119,sky if bed else cream,.047,(.262,0,0))
        for i,j in product(D,repeat=2):
            x,y=i*(w*.5-.061),j*.83
            if stretcher or bed:
                wheel(x,y,.069,.069,.046)
                post(x,y,.069,.088,.023,steel)
                if stretcher: rod((x,y,.143),(x,-y,h-.055),.029,steel)
                else: post(x,y,.143,h-.232,.037,white)
            else: post(x,y,0,h-.04,.032,slate)
        for i in D:
            if bed or stretcher:
                x=i*(w*.5+.032)
                b(i*(w*.5-.061),0,.159,.046,1.759,.056,slate)
                for y in line(4 if far else 7,1.294): post(x,y,h-.042,.342,.014,steel)
                rod((x,-.597,h+.293),(x,.597,h+.293),.026,sky if bed else ink)
            if bed:
                b(0,i*1.031,h+.093,w+.118,.059,.444,white,.023)
                b(0,i*1.068,h+.129,w-.051,.026,.23,sky,.01)
                b(0,-.466,h+.156,w+.038,.929,.069,sky,.032)
            if not stretcher: b(0,i*.809,.223,w-.117,.055,.069,slate)
        anchor('Nam',(0,-.21,h+.142))
        if bed:
            post(-.489,.778,h,1.31,.018,steel)
            rod((-.555,.778,h+1.302),(-.174,.778,h+1.302),.013,steel)
            b(-.314,.778,h+1.134,.125,.058,.287,sky,.023)
            b(-.314,.741,h+1.134,.081,.012,.107,white)
    elif k=='quay-thuoc':
        b(0,0,.508,3.31,.739,1.016,white,.02)
        b(0,0,1.045,3.397,.806,.059,teal,.02)
        b(0,-.381,.52,3.226,.043,.835,sky)
        logo('la-hien',(0,-.412,.52),1.378)
        cross(-1.172,-.428,.532,.397,teal)
        b(0,1.889,1.191,3.34,.137,2.382,teal)
        for i in D: b(1.625*i,1.74,1.191,.091,.411,2.382,white)
        for z in [.978,1.312,1.646,1.98,2.314]:
            b(0,1.714,z,3.16,.396,.051,white)
            if z<2.3 and not far:
                for i,x in enumerate(line(20,3.05)):
                    b(x,1.695,z+.134,.134,.262,.216,cream)
                    b(x,1.556,z+.09,.133,.018,.068,[teal,blue,red,ochre][i//5])
        b(.944,0,1.297,.517,.139,.418,slate,.021)
        collider((0,0,.54),(3.397,.806,1.08))
        collider((0,1.74,1.191),(3.34,.411,2.382))
    elif k=='sanh-cho':
        b(0,0,.05,8,6,.1,cream)
        collider((0,0,.05),(8,6,.1))
        b(0,2.931,1.797,8,.138,3.394,white)
        collider((0,2.931,1.797),(8,.138,3.394))
        b(0,2.831,2.352,7.917,.061,.793,teal)
        sign(0,2.732,2.342,3.786,.689,teal,'TIẾP NHẬN')
        cross(-2.99,2.73,2.342,.529,white)
        b(0,1.52,.632,4.788,.694,1.064,sky,.043)
        b(0,1.52,1.192,4.916,.796,.07,white,.021)
        collider((0,1.52,.647),(4.91,.796,1.094))
        for i in D:
            b(1.18*i,1.496,1.439,.571,.137,.426,slate,.016)
            plant(3.14*i,1.99,.1,1.227)
            for y in [-.313,-1.956]:
                b(i*2.198,y,.487,2.39,.096,.087,slate)
                collider((i*2.198,y,.562),(2.391,.495,.925))
                for x in line(4,2.376,i*2.198):
                    b(x,y,.521,.531,.469,.076,teal,.028)
                    b(x,y-.198,.757,.531,.079,.518,teal,.029,(.092,0,0))
                for j in D: post(i*2.198+.979*j,y,.104,.378,.045,slate)


def bench(x,y,z):
    for i in D:
        b(x+.689*i,y,z+.21,.179,.507,.421,slate,.028)
        b(x+.689*i,y+.201,z+.614,.119,.123,.521,steel,.019,(-.127,0,0))
    b(x,y,z+.429,1.838,.513,.095,steel,.028)
    b(x,y+.248,z+.752,1.827,.086,.269,cream,.022,(-.127,0,0))
    anchor('Ngoi '+str(x),(x,y,z+.477))
    collider((x,y,z+.441),(1.838,.52,.882))

def community(k):
    if k=='ghe-da-cong-vien': bench(0,0,0)
    elif k=='nha-cho':
        b(0,0,.068,6.3,2.56,.136,steel)
        collider((0,0,.068),(6.3,2.56,.136))
        for x in [-2.82,.956,2.82]:
            b(x,.93,1.477,.13,.129,2.691,ink)
            collider((x,.93,1.477),(.13,.129,2.691))
            rod((x,.93,2.026),(x,-.728,2.722),.052,ink,7)
        b(0,0,2.793,6.15,2.551,.127,teal,.027,(.062,0,0))
        b(0,-1.236,2.62,6.132,.089,.273,teal)
        sign(-.912,-1.317,2.624,3.65,.277,teal,'NHÀ CHỜ XE BUÝT')
        b(-.915,.988,1.497,3.72,.061,1.83,sky)
        b(1.879,.911,1.386,1.769,.081,1.963,cream)
        sign(1.879,.795,2.067,1.565,.347,blue,'TUYẾN 05')
        if not far:
            for i in range(6):
                z=1.722-i*.204
                disk(1.313,.846,z,.05,.062,red)
                b(1.974,.832,z,.948,.036,.058,teal)
        bench(-1.866,.321,.136)
        bench(.058,.321,.136)
    elif k=='san-choi':
        b(0,0,.072,9,6,.144,'CF8B5D',.069)
        collider((0,0,.072),(9,6,.144))
        for i in D:
            for j in D:
                rod((-2.29+1.66*i,j*1.079,.144),(-2.29+1.66*i,0,2.874),.065,teal)
        rod((-4.158,0,2.874),(-.422,0,2.874),.079,red)
        for x in [-3.014,-1.575]:
            b(x,0,.717,.718,.378,.095,gold,.035)
            for i in D: rod((x+i*.299,0,.754),(x+i*.299,0,2.874),.019,ink)
        for i,j in product(D,repeat=2):
            post(2.187+i*.586,1.237+j*.57,.144,2.939,.069,blue)
        b(2.187,1.237,1.654,1.269,1.261,.158,gold)
        collider((2.187,1.237,.944),(1.269,1.261,1.6))
        rod((2.187,1.237,3.063),(2.187,1.237,3.9),1.079,red,8,.112)
        for i in D:
            b(2.187+i*.49,-.726,1.094,.086,3.113,.278,gold,.028,(.49,0,0))
            rod((2.187+i*.49,-2.127,.357),(2.187+i*.49,-2.647,.357),.093,gold)
            b(2.187+i*.577,1.237,2.425,.067,1.172,.079,red)
        b(2.187,-.728,.996,.964,3.109,.118,red,.026,(.49,0,0))
        b(2.187,-2.384,.271,.969,.614,.117,red,.031)
        for t in range(6):
            b(2.187,1.887+.155*t,1.526-.233*t,.824,.198,.098,teal,.021)
        for i in D: rod((2.187+i*.412,1.878,1.535),(2.187+i*.412,2.804,.144),.049,blue)
    else: raise KeyError(k)


