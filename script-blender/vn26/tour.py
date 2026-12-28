import sys,json,base64,gzip
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import kit as K, buildings as B, shops as S
from buildings import b,table,chair,plant,post,white,teal,slate,ink,sky,gold,clay,wood,cream,grain,oaky,dark,line,D
from kit import part,rod,ball,text
K.bpy.context.preferences.filepaths.save_version=0
K.bpy.context.scene.unit_settings.system='METRIC'
out=K.root/'trang-xem/tham-quan'
(out/'data').mkdir(exist_ok=True,parents=True)
cfg=json.loads(Path(__file__).with_name('kich-thuoc.json').read_text(encoding='utf-8-sig'))
B.register();S.register()
kitchen_pass='--kitchen' in sys.argv
collection='tham-quan-bep' if kitchen_pass else 'tham-quan'
rows=[]
original=K.mesh
def capture(v,f,c,*args,**kwargs):
    original(v,f,c,*args,**kwargs)
    if len(v)<8 or K.current.startswith(('Cua','Leaf','Stair')):return
    low,hi=([fn(p[i] for p in v) for i in range(3)] for fn in (min,max))
    x,y,z=low;X,Y,Z=hi
    if max(X-x,Y-y)<.075 or Z-z<.018:return
    for idx,level in enumerate(levels):
        if Z>level+.16 and z<level+1.96:
            walls[idx].append([round(t,3) for t in (x,y,X,Y)])
K.mesh=capture
colors=[teal,clay,slate,gold,'94B69C',cream]
def art(x,y,z,w):
    b(x,y,z,w,.06,.94,dark)
    b(x,y-.034,z,w-.08,.015,.86,'F2DAB1')
    rod((x+w*.19,y-.045,z+.14),(x+w*.19,y-.06,z+.14),.17,clay,24)
    for i in range(20):
        for j,c in enumerate(['8FAFA1',teal]):
            h=.18+.29*abs(K.sin(i*.19+j*2))-.13*j
            b(x+(i-9.5)*(w-.1)/20,y-.06-j*.012,z-.42+h/2,(w-.1)/20,.012,h,c)
def shelf(x,y,z,w,books=False):
    b(x,y,z+1,w,.36,2,dark,.02)
    for i in range(5):
        a=z+.06+i*.38
        b(x,y-.08,a,w,.42,.05,oaky)
        n=int(w/(.105 if books else .24))
        for j,t in enumerate(line(n,w-.12,x)):
            h=.19+.025*((3*j+i)%5)
            b(t,y-.19,a+.025+h/2,(w-.12)/n-.012,.18,h,colors[(j+3*i)%6])
            b(t,y-.283,a+.1,(w-.12)/n*.7,.012,.025,white)
def seats(x,y,z):
    table(x,y,z,1.16,.72,.75,grain,dark)
    for i in D:
        chair(x,y+i*.57,z,teal,i)
        post(x,y+i*.21,z+.75,.016,.127,white)
    plant(x+.36,y,z+.75,.33)
def bed(x,y,z,clinic=False):
    w=.94 if clinic else 1.55
    b(x,y,z+.22,w,2,.36,slate if clinic else dark,.05)
    b(x,y+.99,z+.54,w+.04,.09,1.08,sky if clinic else grain,.03)
    b(x,y,z+.47,w,1.96,.18,white,.07)
    b(x,y-.34,z+.565,w+.02,1.25,.083,sky if clinic else teal,.04)
    b(x,y-.73,z+.61,w+.025,.19,.02,white if clinic else gold)
    for a in line(1 if clinic else 2,w,x):b(a,y+.66,z+.62,.66,.42,.17,cream,.08)
    if clinic:
        post(x+.64,y+.65,z,1.95,.025,slate)
        b(x+.64,y+.65,z+1.74,.21,.11,.32,sky,.03)
def lounge(x,y,z):
    b(x,y,z+.23,.87,2.2,.36,teal,.07)
    b(x+.37,y,z+.54,.19,2.2,.87,teal,.08)
    for i in D:
        b(x,y+i,z+.41,.85,.2,.53,teal,.06)
        b(x-.055,y+i*.443,z+.44,.7,.86,.14,'80B7A9',.057)
        b(x+.19,y+i*.56,z+.704,.22,.43,.43,gold if i>0 else cream,.07,(0,.2,0))
    b(x-.74,y,z+.016,2.02,2.48,.015,'B26744')
    for i in D:b(x-.74,y+i*1.13,z+.027,1.99,.053,.009,cream)
    table(x-1.01,y,z,.56,1.09,.425,grain,dark)
    plant(x-1.01,y+.2,z+.43,.38)
def kitchen(x,y,z):
    if kitchen_pass:
        from sink import basin
        cx,cy=x-.48,y-.01
        b(x,y,z+.325,2.56,.62,.65,teal,.012)
        for half,depth,h,t,col in [(1.28,.31,.7425,.185,teal),(1.305,.335,.86,.05,cream)]:
            for left,right in [(x-half,cx-.3),(cx+.3,x+half)]:
                b((left+right)/2,y,z+h,right-left,2*depth,t,col)
            for front,back in [(y-depth,cy-.185),(cy+.185,y+depth)]:
                b(cx,(front+back)/2,z+h,.6,back-front,t,col)
        basin(cx,cy,z+.885)
    else:
        b(x,y,z+.42,2.56,.62,.84,teal,.02)
        b(x,y,z+.86,2.61,.67,.05,cream,.016)
    for t in line(4,2.56,x):
        b(t,y-.32,z+.44,.62,.034,.72,'538D84')
        b(t,y-.352,z+.72,.13,.032,.024,gold)
        b(t,y+.108,z+1.926,.62,.39,.73,grain,.009)
    if not kitchen_pass:
        b(x-.48,y,z+.89,.64,.39,.022,slate)
        post(x-.48,y+.21,z+.89,.27,.021,ink)
        b(x-.48,y+.11,z+1.15,.04,.24,.04,ink)
    for i in D:post(x+.5+i*.16,y,z+.89,.025,.123,ink)
def refrigerator(x,y,z):
    # A left hinge keeps both doors clear of the counter.
    def panel(dx,dy,h,w,d,t,c,bevel=.006):
        b(x+dx,y+dy,z+h,w,d,t,c,bevel)
    for side in D:
        panel(.387*side,.033,.93,.046,.85,1.86,slate)
    panel(0,.432,.93,.752,.064,1.84,white)
    for h in (.045,1.235,1.826):
        panel(0,.01,h,.744,.81,.058,white)
    for h in (.31,.61,.925,1.5):
        panel(0,.045,h,.73,.693,.022,sky)
        panel(0,-.305,h,.73,.02,.036,white)
    for i in range(4):
        dx=-.248+i*.122
        c=[teal,clay,gold,teal][i]
        post(x+dx,y-.16,z+.626,.16,.044,c)
        post(x+dx,y-.16,z+.786,.01,.044,white)
        post(x+dx,y-.16,z+.707,.04,.045,cream)
    for i in range(3):
        panel(-.22+i*.22,.01,1.598,.175,.31,.164,[teal,sky,clay][i],.015)
    for name,h,height in [('Chiller',.625,1.18),('Freezer',1.539,.55)]:
        with part(name,(x-.398,y-.424,z+h)):
            panel(0,-.43,h,.808,.068,height,B.steel,.014)
            panel(0,-.395,h,.744,.009,height-.055,cream,.003)
            panel(.313,-.489,1.065 if name=='Chiller' else 1.394,.035,.052,.219,ink,.009)
            if name=='Freezer':
                panel(-.23,-.469,1.58,.158,.014,.19,ink)
                panel(-.23,-.478,1.61,.093,.005,.017,sky)

def home(x,z,w,d,f,rural,motel):
    a=w/2;v=d/2
    for y in ([-1] if rural or motel else [-v+2,2]):
        post(x,y,z+2.27,.64 if rural else .81,.012,ink)
        rod((x,y,z+2.24),(x,y,z+2.49),.29,oaky,16,.08)
        ball((x,y,z+2.24),(.16,.16,.07),'FFF1BC')
    if rural:
        lounge(x+a-.65,-1.22,z)
        bed(x-a+1.13,1.63,z)
        b(x-a+2.21,1.47,z+1.23,.105,2.75,2.46,grain)
        kitchen(x+a-1.63,v-.49,z)
        art(x,v-.15,z+1.63,1.65)
        plant(x-a+.55,-2.25,z,1.3)
        if w>9:seats(x-2.75,-1.45,z)
        return
    if motel:
        bed(x+.71,1.53,z);table(x+1,-1.78,z,1.12,.56,.75,grain,dark)
        chair(x+1,-1.25,z,teal);art(x+.71,v-.15,z+1.63,1.46)
        shelf(x-.97,v-.35,z,1.26,True);return
    if f:
        bed(x+.73,v-1.25,z)
        art(x+.73,v-.15,z+1.73,1.64)
        shelf(x-a+.98,v-.37,z,1.44,True)
        table(x+.68,-v+1.17,z,1.62,.67,.75,grain,dark)
        chair(x+.68,-v+1.78,z,teal);plant(x+a-.55,-v+.69,z)
        b(x+.68,-v+1.12,z+1.08,.62,.075,.37,ink)
        b(x+.68,-v+1.12,z+.851,.08,.075,.21,slate)
        lounge(x+a-.68,-.03,z)
    else:
        lounge(x+a-.68,-v+2.05,z)
        b(x-a+.21,-v+1.14,z+1.38,.08,1.38,.83,ink)
        b(x-a+.26,-v+1.14,z+1.38,.02,1.3,.75,'364F5E')
        kitchen(x+.64,v-.49,z)
        seats(x+.75,v-2.65,z)
        if kitchen_pass:
            refrigerator(x-a+.66,v-.64,z)
        else:
            plant(x-a+.55,v-1.77,z,1.25)
            b(x-a+.66,v-.64,z+.93,.82,.93,1.86,slate,.05)
            b(x-a+.66,v-1.11,z+1.29,.81,.03,.035,ink)
    b(x+.84,.65 if not f else 1.42,z+1.36,1.92,.12,2.72,cream)
    art(x+.77,.56 if not f else 1.33,z+1.64,1.83)
def public(k,w,d,z,f,H):
    v=d/2
    school=k in ('mam-non','tieu-hoc','thcs','thpt','dai-hoc')
    if k=='nha-ve-sinh':
        for i in D:
            for x in [2,3.4,4.8]:
                b(i*(x+.63),.83,z+1.05,.09,1.98,2.1,teal)
                b(i*x,1.21,z+.24,.47,.66,.48,white,.09)
                b(i*x,1.64,z+.47,.48,.24,.94,white,.04)
                b(i*x,-.22,z+1.05,.49,.06,2.1,teal)
            b(i*3,-1.51,z+.86,3,.57,.17,white)
            b(i*3,-1.84,z+1.56,3,.04,.94,sky)
        return
    if not f:
        if not B.BUILDINGS[k][-1]:text('TIẾP ĐÓN',(0,.905,z+1.94),.247,white)
        for i in range(16):b(-1.58+i*.21,-.009,z+.5,.043,.05,.93,oaky)
    for x in line(round(w/4),w-.45):
        for y in line(max(2,round(d/4)),d):
            b(x,y,z+H-.31,1.34,.37,.077,slate)
            b(x,y,z+H-.36,1.26,.32,.036,'FFF6C9')
    for s in D:
        n=max(1,int((w/2-2.85)/3.15))
        for j,t in enumerate(line(n,w/2-3.24,w/4+1.41)):
            x=t*s
            if F>1 and s<0 and j==n-1:continue
            if school:
                b(x,v-.18,z+1.62,2.68,.11,1.22,oaky)
                b(x,v-.25,z+1.62,2.58,.05,1.13,'235950')
                text('A   B   C' if k=='mam-non' else 'a² + b² = c²',(x,v-.286,z+1.68),.207,cream)
                for y in line(3,d-2):
                    if k=='mam-non':
                        b(x,y,z+.26,1.24,.68,.52,colors[(j+int(y))%5],.08)
                        for i in D:b(x+i*.36,y-.61,z+.15,.34,.33,.3,gold,.04)
                    else:
                        table(x,y,z,1.45,.58,.73,grain,slate)
                        for i in D:
                            chair(x+i*.38,y-.53,z,slate,-1)
                            b(x+i*.38,y,z+.751,.22,.29,.037,colors[(j+i)%5])
            elif k in ('phong-kham','khoa-cap-cuu'):
                bed(x,v-1.28,z,True)
                b(x,v-.17,z+1.67,1.36,.09,.23,teal)
                text(str(100*(f+1)+j+1+(n if s>0 else 0)),(x,v-.227,z+1.67),.152,white)
                for i in D:chair(x+i*.32,-v+1.34,z,sky,-1)
            elif k in ('ben-xe','nha-van-hoa'):
                for y in line(4,d-2):
                    for a in line(4,2.52,x):chair(a,y,z,teal if k=='ben-xe' else clay,-1)
                art(x,v-.19,z+1.91,2.36)
            elif k=='tram-cuu-hoa':
                if f:bed(x,v-1.34,z)
                else:
                    for a in line(4,2.48,x):
                        b(a,v-.53,z+1,.58,.72,2,clay,.02)
                        b(a,v-.91,z+1.5,.41,.05,.08,gold)
                        post(a,v-1.56,z,.63,.155,'C32E22')
            else:
                shelf(x,v-.42,z,2.32,k=='thu-vien')
                if k=='thu-vien' or f==2:seats(x,-1,z)
                else:
                    for y in [-v+.98,-v+4.32,.73,4.17]:shelf(x,y,z,2.21)
    if f:art(0,v-.175,z+1.68,2.31)
    for i in D:plant(i*1.68,v-.83,z,1.48)
def shop(k,w,d):
    v=d/2
    shelf(0,v-.41,.15,w-.72,k==2)
    b(.32,v-1.43,1.16,.083,.13,.34,ink)
    b(.32,v-1.44,1.37,.48,.085,.32,ink,.022)
    b(.32,v-1.488,1.37,.43,.015,.26,sky)
    plant(-.54,v-1.44,1.006,.51)
    for i in D:
        x=i*(w/2-1)
        if k in (11,12,13):seats(x,-.56,.15)
        elif k==6:
            chair(x,-.41,.15,dark,-1)
            b(i*(w/2-.21),-.41,1.58,.06,1.14,1.54,sky)
        elif k==3:
            for j in range(3):plant(x,-1.31+j*.76,.15,1+j*.28)
        else:
            table(x,-.53,.15,1.12,.69,.86,grain,ink)
            for j,a in enumerate(line(3,.96,x)):
                b(a,-.55,1.143,.23,.31,.26,colors[(j+k)%6],.014)
                b(a,-.711,1.14,.16,.018,.07,white)
        b(i*(w/2-.2),0,2.38,.041,d-.34,.125,oaky)
def compact(rects):
    kept=[]
    for a,b,c,d in sorted(rects,key=lambda r:-(r[2]-r[0])*(r[3]-r[1])):
        if not any(l<=a and m<=b and n>=c and p>=d for l,m,n,p in kept):kept.append([a,b,c,d])
    return kept
fixed_door=B.door
def doorway(x,y,z,width,height,c,open_door=True):
    if not open_door:return fixed_door(x,y,z,width,height,c,False)
    idx=len(doors)
    doors.append([x,y,width])
    b(x,y,z+height,width+.15,.18,.095,c)
    for sign in D:
        hinge=x+sign*width/2
        b(hinge,y,z+height/2,.075,.16,height,c)
        with part(f'Leaf{idx}{"L" if sign<0 else "R"}',(hinge,y,z)):
            center=x+sign*width/4
            b(center,y,z+height/2,width/2-.012,.062,height-.04,c,.012)
            for side in D:
                for h,size in ((.205,.31),(.67,.52)):
                    b(center,y+side*.034,z+h*height,width/2-.11,.022,height*size,oaky if residential else '547A85',.009)
                b(x+sign*.093,y+side*.081,z+1.06,.033,.045,.34,gold,.009)
                for dz in [-.135,.135]:b(x+sign*.093,y+side*.055,z+1.06+dz,.03,.06,.03,gold)
B.door=doorway
def slab(x,y,z,width,depth,h,color,*args,**kw):
    if not stairs or z<levels[1]-.2 or width<w-.3 or depth<d-.3 or z>levels[-1]+.02:
        return b(x,y,z,width,depth,h,color,*args,**kw)
    def tile(l,m,r,t):
        if r-l>.001 and t-m>.001:b((l+r)/2,(m+t)/2,z,r-l,t-m,h,color)
    lo=x-width/2;hi=x+width/2
    tile(lo,y-depth/2,hi,begin)
    tile(lo,end,hi,y+depth/2)
    for cx in stairs:
        tile(lo,begin,cx-half,end)
        lo=cx+half
    tile(lo,begin,hi,end)
def stairwell(cx,index):
    step=(end-begin)/count
    for f,z in enumerate(levels):
        with part(f'Stair{index}_{f}',(cx,begin,z)):
            if f==F-1:
                for t in line(5,half*2,cx):post(t,begin,z,.97,.023,ink)
                b(cx,begin,z+.97,half*2,.07,.075,grain)
            if f:
                for t in line(count,end-begin,(begin+end)/2):
                    post(cx+half,t,z,.96,.016,ink)
                b(cx+half,(begin+end)/2,z+.96,.07,end-begin,.077,grain)
            if f==F-1:continue
            rise=H/count
            for j in range(count):
                y=begin+step*(j+.5);top=z+(j+1)*rise
                b(cx,y,top-rise/2-.025,2*half,step,rise+.045,cream)
                b(cx,y-.009,top-.014,2*half,step+.02,.041,grain,.006)
                b(cx,y-step/2+.011,top+.007,2*half-.055,.023,.004,gold)
                post(cx+half-.045,y,top,.93,.017,ink)
                if j%4==1:
                    b(cx-half+.022,y,top+.23,.045,.16,.066,'FFE4A0')
            for side in D:
                a=cx+side*(half-.045)
                rod((a,begin,z+.94+rise/2),(a,end,z+H+.94+rise/2),.042,grain,12)
            rod((cx,begin,z-.105),(cx,end,z+H-.105),.072,slate,8)
for key,(name,fn) in list(K.jobs.items()):
    g,k=key.split('/')
    if kitchen_pass and not k.startswith('nha-ong-'):continue
    cfgrow=cfg.get(k,{})
    dw=float(cfgrow.get('them_ngang_moi_nhip',0));dd=float(cfgrow.get('them_sau',0))
    assert 0<=dw<=1.5 and 0<=dd<=4
    entry=0;H=3.3;bays=1
    residential=g in ('nha-o','nha-vung-mien')
    doors=[]
    if k in B.BUILDINGS:
        side,F,d,*_=B.BUILDINGS[k];d+=dd
        big=k in ('tram-cuu-hoa','trung-tam-thuong-mai')
        w=(2*side+1)*(4.45 if big else 3.72);H=4.34 if big else 3.68;base=.266
        def shell():B.building(k,name,dd,k!='nha-ve-sinh')
        def furnish(f,z):public(k,w,d,z,f,H)
    elif g in ('nha-o','nha-vung-mien'):
        rural=g=='nha-vung-mien' or k=='nha-ton-hien'
        motel=k=='day-tro';apt=k=='chung-cu-ban-cong';corner=k=='nha-goc-pho'
        if rural:
            w=11 if k in ('nha-ruong','nha-vuon-nam-bo') else 7.8
            d=6;F=1;base=.585 if k in ('nha-ruong','nha-noi-mien-tay') else .345
            def shell():B.rural(k)
        else:
            bays=5 if motel else 4 if apt else 2 if corner else 1
            w=((3.7 if motel else 4.8)+dw)*bays;d=(6 if motel else 10)+dd
            F=5 if apt else 3 if corner else 1 if motel else int(k.split('-')[2])
            base=.22;entry=line(bays,w)[(bays-1)//2]-.8
            def shell():B.urban(k,dw,dd)
        def furnish(f,z):
            for j,x in enumerate(line(bays,w)):
                if j:b(x-w/bays/2,0,z+1.54,.13,d,3.08,cream)
                home(x,z,w/bays,d,f,rural,motel)
    elif k in [r[0] for r in S.fronts]:
        idx=[r[0] for r in S.fronts].index(k)
        w=S.fronts[idx][-1];d=6+idx%3+dd;F=1;base=.15
        def shell():
            S.unit(False,idx,dd)
            doorway(0,-d/2,.15,1.16,2.14,ink)
            K.data.pop('Cua',None);K.pivots.pop('Cua',None)
        def furnish(f,z):shop(idx,w,d)
    else:continue
    levels=[round(base+i*H,4) for i in range(F)]
    half=.54 if residential else .78
    count=round(H/.18)
    begin=-d/2+2.23 if residential else -count*.265/2
    end=begin+count*.265
    stairs=[x-w/bays/2+half+.16 for x in line(bays,w)] if F>1 else []
    walls=[[] for _ in levels]
    def make(far):
        B.far=False;B.b=slab;shell();B.b=b
        for j,cx in enumerate(stairs):stairwell(cx,j)
        for f,z in enumerate(levels):
            with part('Nội thất '+str(f+1),(0,0,z)):
                slab(0,0,z+.004,w-.24,d-.24,.008,'that-san-mau.jpg' if g not in ('nha-o','nha-vung-mien') else 'E7D5BA')
                furnish(f,z)
        K.bounds.clear()
        for f,l in enumerate(walls):
            walls[f]=compact(l)
            for x,y,X,Y in walls[f]:
                K.collider(((X+x)/2,(Y+y)/2,levels[f]+.95),(X-x,Y-y,1.9))
    K.jobs[key]=(name,make)
    K.build(key,False,collection)
    raw=(K.root/'mo-hinh'/collection/(key+'.glb')).read_bytes()
    (out/'data'/(( 'bep-' if kitchen_pass else '')+k+'.js')).write_text("window.data='"+base64.b64encode(gzip.compress(raw,4)).decode()+"'")
    rows.append(dict(key=key,name=name,w=w,d=d,entry=entry,levels=levels,walls=walls,bays=bays,doors=doors,stairs=stairs,begin=begin,end=end,half=half,count=count))
(out/('bep.js' if kitchen_pass else 'list.js')).write_text(('window.kitchens=' if kitchen_pass else 'window.rows=')+json.dumps(rows,ensure_ascii=False,separators=(',',':')),encoding='utf8')
print('TOUR OK',len(rows))

