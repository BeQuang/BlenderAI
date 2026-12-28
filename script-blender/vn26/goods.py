"""Props at 1:1 scale. Food is served on cobalt glazed crockery."""
from kit import *
from random import Random

cream,blue,steel,leaf,herb,orange,red,brown,black,gold,tan,tea,cyan='#fff0d0 #245179 #bbc8ca #4a803a #96bf46 #f59938 #bd402e #763f2b #253238 #ffcd51 #ce9550 #934e23 #52aeba'.split()

def circ(i,n,r):return r*cos(tau*i/n),r*sin(tau*i/n)
def cup(x,y,a,b,r,s,c,n):rod((x,y,a),(x,y,b),r,c,n,r2=s)
def ring(x,y,z,w,h,r,c,n=16,flat=False):
    def pt(i):
        u,v=circ(i,n,1)
        return (x+w*u,y+h*v,z) if flat else (x+w*u,y,z+h*v)
    for i in range(n):rod(pt(i),pt(i+1),r,c,5)
def dot(x,y,z,w,d,h,c,rot=0,n=8):ball((x,y,z),(w,d,h),c,(0,0,rot),n=n)
def b(x,y,z,w,d,h,c,v=0):box((x,y,z),(w,d,h),c,bevel=v)
def food(far,k):
    rng=Random(333+k)
    n=10 if far else 24
    soup=k<2 or k==4
    H=.069 if soup else .019
    R=.095 if soup else .128
    cup(0,0,0,.009,R*.57,R*.57,blue,n)
    cup(0,0,.009,H,R*.57,R,cream,n)
    cup(0,0,H,H+.003,R,R,blue,n)
    cup(0,0,H+.003,H+.004,R-.004,R-.004,['#d99640','#d6b685',cream,cream,'#b85b2c'][k] if soup else cream,n)
    H+=.005
    if soup:
        for i in range(3 if far else 8):
            x,y=circ(i,8,.048)
            if k==1:
                dot(x,y,H,.024,.018,.005,'#935f45',i)
                dot(x,y,H+.004,.016,.01,.006,tan,i)
            else:
                dot(x,y,H,.028,.017,.009,cream,i)
                if not far:ring(x,y,H+.006,.021,.012,.0035,cream,9,True)
        if k==0:
            dot(-.04,-.012,H+.012,.03,.022,.012,cream)
            dot(-.04,-.012,H+.024,.015,.012,.004,gold)
            for j in range(3):
                dot(.02+j*.017,-.025+j*.014,H+.012,.011,.025,.012,orange,.7)
        if k==4:
            for j in range(3):
                dot(.03,.023*j-.028,H+.014,.034,.017,.009,'#823831',.12)
            cup(-.03,.027,H,H+.021,.027,.025,brown,n)
            cup(-.03,.027,H+.021,H+.022,.014,.014,cream,n)
        if not far:
            for i in range(23):
                x,y=circ(i,23,rng.uniform(.009,.079))
                dot(x,y,H+.016,.009,.004,.002,[leaf,herb,red][i%3],i,6)
            for i in [-1,1]:rod((.008,.04,H+.008),(.097+i*.012,.12,.238),.0026,brown,6,.004)
    else:
        if k==2:
            for i in range(5):
                x=-.068+.029*i
                rod((x,-.049,H+.016),(x+.03,.04,H+.016),.015,orange if i%2 else tan,n)
                if not far:
                    for j in range(4):dot(x+.01*j,.025*j-.038,H+.03,.006,.002,.002,gold,j,6)
        if k==3:
            dot(0,.037,H,.068,.058,.039,cream,n=n)
            dot(-.018,-.034,H+.008,.07,.036,.015,brown,.28)
            for i in range(5):dot(-.064+.02*i,-.044+.006*i,H+.021,.003,.028,.002,tea,-.28)
            dot(.056,.028,H+.024,.04,.035,.007,cream)
            dot(.056,.026,H+.032,.019,.017,.011,orange)
        if k==5:
            for j in range(2):
                y=-.012+j*.038;z=H+.012+.018*j
                verts=[(.098*cos(pi*i/n),y-.063*sin(pi*i/n),z) for i in range(n+1)]
                mesh(verts+[(a,b,d+.006) for a,b,d in verts],[tuple(range(n,-1,-1)),tuple(range(n+1,2*n+2))]+[(i,(i+1)%(n+1),(i+1)%(n+1)+n+1,i+n+1) for i in range(n+1)],gold)
                for i in range(-3,4):dot(i*.022,y+.005,z-.002,.011,.015,.006,orange if i%2 else herb)
        if k==6:
            dot(0,0,H,.115,.065,.004,leaf,.07)
            dot(.012,0,H+.019,.088,.031,.021,tan,n=n)
            for j in [-1,1]:dot(-.082,.012*j,H+.014,.028,.013,.006,brown,-.5*j)
            dot(.073,-.012,H+.034,.006,.006,.005,black)
            for i in range(5):dot(.038-i*.018,0,H+.039,.003,.023,.002,brown,.32)
        if k==7:
            for i,c in enumerate([orange,red,herb,'#803352',gold]):
                x,y=circ(i,5,.059)
                dot(x,y,H+.038,.042,.042,.043,c,n=n)
                dot(x,y,H+.083,.021,.008,.004,leaf,i)
                rod((x,y,H+.077),(x+.006,y,H+.093),.002,brown,6)
        if k==8:
            for x,y in [(-.044,-.04),(.044,-.04),(0,.043)]:
                cup(x,y,H,H+.078,.055,.002,leaf,4)
                if not far:
                    for j in [-1,1]:rod((x+j*.054,y,H),(x,y,H+.078),.0015,herb,5)
        if k==9:
            for i in range(6):
                x,y=circ(i,6,.052)
                box((x,y,H+.004+i*.004),(.103,.049,.007),'#c66d29',(0,0,i*pi/3),.002)
                if not far:
                    for j in range(14):
                        u=rng.uniform(-.04,.04);v=rng.uniform(-.016,.016);a=i*pi/3
                        dot(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),H+.008+i*.004,.006,.004,.001,gold if j%3 else cream,j,6)
        if k in [2,3,5,6] and not far:
            for i in range(7):
                x,y=circ(i+2,17,.091);dot(x,y,H+.008,.023,.012,.005,leaf if i%2 else herb,i)
            cup(.049,-.065,H,H+.019,.022,.027,blue,n)
            cup(.049,-.065,H+.019,H+.02,.024,.024,red,n)
            for i in range(5):
                x,y=circ(i,5,.013);dot(x+.049,y-.065,H+.021,.004,.002,.001,cream,i)
    anchor('Cam',(0,0,H/2))

def drink(far,k):
    n=9 if far else 20
    anchor('Cam',(0,0,.086))
    if k<=2:
        if k==0:
            n=16 if far else 28
            glass,edge,rim='#a7c9ce','#63838a','#e5f6f0'
            cup(0,0,0,.006,.032,.033,glass,n)
            with part('Milk',(0,0,.006)):
                cup(0,0,.006,.019,.030,.030,cream,n)
            with part('Coffee',(0,0,.019)):
                cup(0,0,.019,.055,.030,.030,'#51261b',n)
                cup(0,0,.055,.057,.030,.030,'#b3632c',n)
            if not far:
                for i in range(12):
                    x,y=circ(i,12,.032)
                    rod((x,y,.006),(x,y,.072),.0008,glass,6)
                for z,color in [(.073,rim),(.006,edge)]:
                    # Shared rings avoid the end caps of many short cylinders.
                    profile=[(.030,z-.001),(.033,z-.001),(.033,z+.002),(.030,z+.002)]
                    v=[(*circ(i,n,r),h) for r,h in profile for i in range(n)]
                    faces=[(j*n+i,j*n+(i+1)%n,((j+1)%4)*n+(i+1)%n,((j+1)%4)*n+i)
                           for j in range(4) for i in range(n)]
                    mesh(v,faces,color,len(faces))
            with part('Filter',(0,0,.075)):
                cup(0,0,.075,.079,.053,.053,steel,n)
                cup(0,0,.079,.082,.053,.051,edge,n)
                cup(0,0,.082,.139,.038,.042,steel,n)
                ring(.05,0,.108,.014,.014,.0035,brown,8 if far else 14)
                if not far:
                    for z in (.087,.091,.131,.135):
                        r=.038+(z-.082)*.07
                        cup(0,0,z,z+.0018,r+.001,r+.001,edge,n)
                    for i in range(8):
                        x,y=circ(i,8,.046)
                        cup(x,y,.0745,.075,.0016,.0016,black,6)
            with part('Nap',(0,0,.14)):
                cup(0,0,.139,.144,.045,.045,edge,n)
                cup(0,0,.144,.149,.044,.021,rim,n)
                cup(0,0,.149,.158,.006,.009,brown,n)
            anchor('Drip',(0,0,.075))
        else:
            cup(0,0,0,.009,.03,.031,steel,n)
            with part('Nuoc',(0,0,.065)):
                cup(0,0,.009,.127,.031,.043,'#da8737' if k==1 else '#afbd58',n)
                if not far:
                    for i in range(5):
                        x,y=circ(i,5,.023);box((x,y,.127),(.02,.019,.02),'#e4e7c8',(.17,.3,i),.002)
            cup(0,0,.126,.13,.045,.045,cream,n)
            cup(0,0,.13,.131,.041,.041,'#f8c66b' if k==1 else herb,n)
            with part('Ong_hut',(.017,0,.13)):
                rod((.017,0,.13),(.046,.012,.232),.0035,red if k==1 else leaf,8)
            if not far:
                for i in range(7):
                    x,y=circ(i,7,.031);u,v=circ(i,7,.043);rod((x,y,.009),(u,v,.126),.0011,'#eadcb8',5)
    elif k==3:
        cup(0,0,0,.057,.051,.078,leaf,n)
        cup(0,0,.057,.112,.078,.069,herb,n)
        cup(0,0,.112,.143,.069,.038,cream,n)
        cup(0,0,.143,.146,.028,.028,brown,n)
        with part('Nuoc',(0,0,.146)):cup(0,0,.146,.147,.023,.023,'#ebddad',n)
        with part('Ong_hut',(0,0,.147)):
            rod((0,0,.147),(.02,0,.224),.0045,orange,8)
            rod((.02,0,.224),(.056,0,.248),.0045,orange,8)
    elif k==4:
        b(0,0,.055,.066,.055,.11,cream,.003)
        b(0,0,.024,.067,.056,.028,cyan)
        for i in [-1,1]:box((0,i*.014,.123),(.066,.04,.003),blue,(-i*.78,0,0))
        b(0,0,.142,.066,.005,.012,blue)
        logo('giot-deo',(0,-.028,.074),.058)
        with part('Ong_hut',(.03,0,.06)):rod((.035,0,.006),(.035,0,.102),.002,red,6)
    else:
        can=k==6
        nx,ny={7:(3,2),8:(4,3)}.get(k,(1,1))
        for i in range(nx):
            for j in range(ny):
                x=(i-(nx-1)*.5)*.073;y=(j-(ny-1)*.5)*.073
                # One static batch for the whole pack. Use chai-nuoc for a loose bottle.
                with part('Nuoc',(0,0,0)):
                    cup(x,y,0,.116 if can else .155,.032,.033,steel if can else '#84c9d2',n)
                    cup(x,y,.009 if can else .055,.108 if can else .125,.034,.034,red if can else blue,n)
                    if not can:cup(x,y,.155,.196,.033,.014,'#84c9d2',n)
                    if not far:
                        for h in [.014,.039] if not can else [.012,.1]:cup(x,y,h,h+.004,.0345,.0345,cream,n)
                with part('Nap',(0,0,.116 if can else .195)):
                    if can:
                        cup(x,y,.116,.119,.032,.032,cream,n)
                        ring(0,.006,.12,.005,.011,.002,black,8,True)
                    else:cup(x,y,.195,.21,.015,.015,blue,n)
        if k in [7,8]:
            h=.114 if k==8 else .066
            for s in [-1,1]:
                b(0,s*ny*.037,.076,nx*.076,.006,h,blue if k==8 else cyan)
                b(s*nx*.037,0,.076,.007,ny*.074,h,blue if k==8 else cyan)
                if k==8:
                    if s==1:b(0,0,.006,.304,.23,.012,blue)
                    for j in range(-3,4):b(j*.042,s*.115,.076,.007,.008,h,cyan)
        if k==8:b(0,-.121,.078,.227,.015,.069,blue,.004)
        if not far and nx>1:logo('giot-deo',(0,-.13 if k==8 else -ny*.037-.0035,.078),nx*.021*2.5)
        if not far and nx==1:
            with part('Nhan_Giot_Deo',(0,0,.075)):
                for j in range(12):
                    v=[]
                    for t,h in ((j,-1),(j+1,-1),(j+1,1),(j,1)):
                        a=(t/12-.5)*1.8
                        v.append((.0347*sin(a),-.0347*cos(a),(.058 if can else .091)+h*.0078))
                    mesh(v,[(0,1,2,3)],'@giot-deo',uv=[(j/12,0),((j+1)/12,0),((j+1)/12,1),(j/12,1)])

def item(far,k):
    n=9 if far else 20
    if k==0:
        cup(0,0,.085,.32,.233,.004,'#e3ba75',n)
        for i in range(1,3 if far else 9):
            r=.233-.024*i;h=.085+.0245*i
            cup(0,0,h,h+.003,r+.002,r,tan,n)
        if not far:
            for i in range(16):
                x,y=circ(i,16,.233);rod((x,y,.085),(0,0,.32),.0014,cream,5)
        for i in [-1,1]:rod((i*.2,0,.086),(0,-.033,.004),.006,'#a4485b',6)
        cup(0,0,.084,.09,.235,.235,tea,n)
        anchor('Doi',(0,0,.12))
    elif k==1:
        dot(0,0,.13,.142,.157,.126,red,n=n)
        dot(0,-.096,.112,.143,.111,.049,black,n=n)
        dot(0,-.095,.147,.144,.12,.019,cream,n=n)
        for i in [-1,1]:
            rod((i*.136,0,.116),(i*.146,0,.116),.021,steel,n)
            rod((i*.116,0,.105),(0,-.053,.005),.009,black,6)
        if not far:
            for i in [-1,1]:
                for j in range(9):
                    a=j*.26-1.15;u=a+.26
                    rod((i*.023,.155*sin(a),.13+.125*cos(a)),(i*.023,.155*sin(u),.13+.125*cos(u)),.005,gold,5)
        anchor('Doi',(0,0,.098))
    elif k==2:
        for i in [-1,1]:
            x=.068*i
            dot(x,0,.014,.055,.133,.014,black,n=n)
            dot(x,0,.02,.054,.129,.012,cyan,n=n)
            for j in [-1,1]:rod((x+.047*j,.016,.023),(x-.013*i,-.074,.058),.008,cream,7)
            rod((x-.013*i,-.074,.058),(x-.013*i,-.074,.023),.006,cream,7)
    elif k==3:
        cup(0,0,0,1.035,.472,.219,'#e4a120',n)
        cup(0,0,.117,.156,.449,.44,cream,n)
        dot(0,0,1.143,.185,.178,.214,gold,n=n)
        dot(0,-.09,1.134,.135,.107,.157,black,n=n)
        for i in [-1,1]:
            rod((i*.139,0,.96),(i*.57,0,.435),.139,gold,n,.086)
            rod((i*.527,0,.487),(i*.542,0,.469),.096,cream,n)
        rod((0,-.47,.005),(0,-.215,1.02),.011,brown,6)
        anchor('Mac',(0,0,.982))
    elif k==4:
        b(0,0,.205,.327,.17,.41,blue,.035)
        b(0,-.094,.118,.286,.074,.198,orange,.025)
        b(0,-.13,.158,.254,.009,.014,cream)
        b(.073,-.14,.14,.011,.009,.039,steel)
        b(0,-.09,.292,.085,.018,.062,tan,.009)
        ring(0,.04,.403,.054,.048,.012,black,10)
        for i in [-1,1]:
            rod((i*.084,.074,.387),(i*.123,.171,.263),.019,blue,7)
            rod((i*.123,.171,.263),(i*.13,.075,.053),.019,blue,7)
        anchor('Deo',(0,.102,.28))
    elif k==5:
        ring(-.026,0,.004,.017,.017,.0026,steel,n,True)
        for i in [-1,1]:
            y=.013*i
            ring(-.007,y,.005,.011,.011,.004,black if i==1 else tan,n,True)
            b(.022,y,.004,.04,.008,.005,steel)
            for j in range(4):b(.037-j*.006,y-.005,.004,.003,.007-j*.001,.005,steel)
        anchor('Cam',(-.026,0,.004))
    elif k==6:
        b(0,0,.079,.077,.01,.158,black,.004)
        b(0,-.005,.08,.071,.002,.145,blue,.001)
        b(0,-.006,.148,.027,.002,.005,black)
        for i in range(4):
            for j in range(3 if not far else 1):b((i-1.5)*.017,-.007,.023+j*.018,.012,.002,.012,[orange,cyan,red,cream][(i+j)%4],.0008)
        b(0,-.007,.011,.031,.001,.001,cream)
        b(-.018,.006,.136,.034,.004,.036,steel,.0015)
        for i in [0,1]:rod((-.021,.007,.13+i*.014),(-.021,.01,.13+i*.014),.006,black,8)
        anchor('Cam',(0,0,.065))
    elif k==7:
        b(0,0,.013,.122,.088,.026,brown,.007)
        b(.044,0,.026,.034,.022,.008,tea,.003)
        cup(.04,0,.03,.033,.006,.006,gold,n)
        if not far:
            for j in range(13):
                for i in [-1,1]:b((j-6)*.0085,i*.038,.026,.005,.001,.001,tan)
    elif k==8:
        b(0,0,.0005,.142,.061,.001,cream)
        b(-.057,0,.001,.028,.061,.0004,red)
        b(.057,0,.001,.028,.061,.0004,gold)
        for i in range(10):b(.04,-.027+.006*i,.001,.0007,.003,.0004,brown)
        if not far:
            for i in range(22):b(-.037+.0021*i,-.016,.001,.0006*(1+i%3),.016,.0004,black)
            for i in range(3):b(-.016,.006+.008*i,.001,.042+i*.008,.004,.0004,blue)
    elif k==9:
        cup(0,0,0,.225,.13,.182,tan,n)
        cup(0,0,.225,.228,.17,.17,brown,n)
        for i in range(3 if far else 12):
            z=.02+i*.018;r=.132+.23*z
            cup(0,0,z,z+.007,r+.003,r+.004,leaf if i%3==0 else gold,n)
        for i in [-1,1]:ring(0,i*.1,.226,.122,.154,.008,tea,12)
        anchor('Cam',(0,0,.38))
    elif k==10:
        b(0,0,.154,.244,.133,.308,tan,.003)
        b(0,0,.308,.233,.122,.002,brown)
        for i in [-1,1]:ring(0,i*.054,.308,.056,.083,.005,tea,12)
        logo('lo-nang',(0,-.067,.173),.2)
        anchor('Cam',(0,0,.39))
    elif k==11:
        b(0,0,.14,.442,.343,.28,tan,.005)
        b(0,0,.141,.065,.345,.283,'#eed08d')
        b(0,0,.14,.444,.046,.284,'#eed08d')
        logo('canh-kien',(0,-.174,.15),.231)
        if not far:
            b(.113,.073,.281,.125,.082,.001,cream)
            for j in range(19):b(.078+.004*j,.07,.282,.001*(1+j%3),.045,.001,black)
        anchor('Cam',(0,0,.14))

def register():
    for g,f,keys,names in [
        ('mon-an',food,'mi-quang don ram-bap com-tam bun-bo banh-xeo ca-nuong trai-cay banh-it keo-guong','Mì Quảng|Don Quảng Ngãi|Ram bắp|Cơm tấm|Bún bò|Bánh xèo|Cá nướng|Đĩa trái cây|Bánh ít lá gai|Kẹo gương'),
        ('do-uong',drink,'phin tra-da nuoc-mia nuoc-dua sua-hop chai-nuoc lon loc-sau-chai ket-nuoc','Phin cà phê|Trà đá|Nước mía|Nước dừa|Sữa hộp|Chai nước|Lon nước|Lốc sáu chai|Két nước'),
        ('vat-pham',item,'non-la mu-bao-hiem dep ao-mua cap chia-khoa dien-thoai vi ve gio-di-cho tui-giay kien-hang','Nón lá|Mũ bảo hiểm|Dép quai kẹp|Áo mưa|Cặp học sinh|Chùm chìa khóa|Điện thoại|Ví da|Vé giấy|Giỏ đi chợ|Túi giấy|Kiện hàng')]:
        for k,(key,name) in enumerate(zip(keys.split(),names.split('|'))):
            asset(g,key,name,lambda far,k=k,f=f:f(far,k))


