"""Non-destructive variants using the user's original near and distant assets."""
from landmarks import *
from kit import root,bpy
keys='thap-rua hon-trong-mai nha-tho-da-sp hue-ngo-mon hue-thien-mu ha-chua-cau ms-thap-lon cong-to-vo bmt-nha-rong bmt-nha-dai bmt-bao-tang-cf sg-cho-ben-thanh sg-buu-dien ct-ninh-kieu'.split()
labels='Tháp Rùa|Hòn Trống Mái|Nhà thờ đá Sa Pa|Ngọ Môn|Chùa Thiên Mụ|Chùa Cầu|Tháp Mỹ Sơn|Cổng Tò Vò|Nhà rông|Nhà dài|Bảo tàng cà phê Buôn Ma Thuột|Chợ Bến Thành|Bưu điện Trung tâm Sài Gòn|Bến Ninh Kiều'.split('|')

def old(far,k):
    if k==0:
        p=root/('mo-hinh-xa' if far else 'mo-hinh')/'nha-cua/dinh-chua/thap-rua.glb'
    else:p=root/'mo-hinh/nha-cua/dia-danh'/(keys[k]+('-xa.glb' if far else '.glb'))
    bpy.ops.import_scene.gltf(filepath=str(p),import_pack_images=True)
    for ob in list(bpy.context.scene.objects):
        if ob.type!='MESH':
            bpy.data.objects.remove(ob,do_unlink=True)
            continue
        ob['mau_goc']=p.relative_to(root).as_posix()
        # Original solid assets are vertex painted. Reuse one paint shader.
        if ob.data.color_attributes and not any(any(nd.type=='TEX_IMAGE' for nd in m.node_tree.nodes) for m in ob.data.materials if m and m.node_tree):
            m=next((m for m in ob.data.materials if m and m.node_tree and any(nd.type in ['VERTEX_COLOR','ATTRIBUTE'] for nd in m.node_tree.nodes)),None)
            if m:
                ob.data.materials.clear()
                ob.data.materials.append(m)
    for im in bpy.data.images:
        if im.source=='FILE' and not im.packed_file and im.has_data:im.pack()
    def lantern(x,y,z,r):
        dot(x,y,z,r,r,r*1.32,'#bb331c',n=10)
        for t in [-1,1]:cup(x,y,z+(1.213*t-.135)*r,z+(1.213*t+.135)*r,.41*r,.41*r,ochre,8)
        cup(x,y,z-2.42*r,z-1.29*r,.163*r,.072*r,amber,6)
    def lamp(x,y,h):
        cup(x,y,h,h+.31,.209,.154,iron,8)
        cup(x,y,h+.31,h+2.677,.081,.053,iron,8)
        dot(x,y,h+2.866,.233,.234,.28,lime)
        cup(x,y,h+3.04,h+3.273,.278,.021,iron,8)
    def planter(x,y,z,w):
        b(x,y,z+.239,w,.757,.478,stone,.047)
        b(x,y,z+.471,w+.108,.83,.117,lime,.016)
        for j in range(7):
            xx=x+(j-3)*w/7
            dot(xx,y,z+.614,w*.137,.375,.257,trees if j%2 else green,n=7)
            if not far:dot(xx,y-.146,z+.798,.097,.093,.087,amber if j%2 else roof,n=6)
    if k in [0,1,7]:
        rng=Random(88+k)
        z=-.365 if k!=1 else -.918
        r=[6.2,14.5,0,0,0,0,0,15.08][k]
        count=18 if far else 46
        for j in range(count):
            a=tau*j/count;x,y=r*.93*cos(a),r*(.838 if k==0 else .523)*sin(a)
            if k!=0 and abs(x)<2.83:continue
            size=rng.uniform(.312,.746)*(1 if k==0 else 1.91)
            dot(x,y,z,size,size*.813,size*.627,stone if k==0 else iron,a,n=7)
            if k==0:
                dot(x,y,z+.246,size*.849,size*.896,size*.37,green,n=6)
                if j%3==0:
                    for s in [-1,1]:rod((x,y,z+.19),(x+.216*s,y,z+.74),.019,trees,5)
            elif k==7:
                cup(x,y,z-.123,z+size*.591,size*.721,size*.62,'#524e49',6)
            else:
                dot(x*.761,y*.593,z+.791,size*.525,size*.549,size*.622,trees,n=6)
        if k==0:
            cup(0,0,-.817,-.276,6.087,5.673,green,32)
        if not far:
            for j in range(23):
                u,v=circ(j,23,1)
                x,y=u*(r+1.054),v*(r*(.9 if k==0 else .57)+1.102)
                if k==0:
                    dot(x,y,z,.211,.245,.02,trees,n=7)
                    if j%3==1:dot(x,y,z+.112,.088,.078,.103,'#d894a4')
                else:dot(x,y,z,.741,.191,.05,'#99c8c3',j*tau/23,n=6)
        return
    if k==2:
        b(0,-14.124,-.112,15.102,7.442,.221,stone)
        for s in [-1,1]:
            x=s*5.24
            lamp(x,-16,0);planter(x,-13.4,0,3.013)
            for j in range(4):
                y=-4+j*2.741
                b(5.041*s,y,2.822,.707,.627,4.792,stone)
                b(5.041*s,y,5.224,.802,.739,.238,lime)
                b(5.041*s,y,.877,.959,.857,.8,'#978e7b')
        if not far:
            for j in range(-8,9):b(j*.824,-16.772,.006,.776,1.811,.022,'#b6afa4')
        collider((0,4,4),(9.69,23.64,8))
    elif k==3:
        # Raised stone approach to the central passage, side ramparts and finials
        b(0,-12.57,-.466,6.38,15.67,.945,stone)
        for s in [-1,1]:
            for j in range(9):
                x=s*3.153;y=-5.38-j*1.877
                b(x,y,.468,.318,.328,.974,lime)
                cup(x,y,.96,1.173,.236,.143,stone,8)
                dot(x,y,1.226,.142,.139,.181,lime,n=8)
            for z in [.249,.86]:b(s*3.153,-12.888,z,.156,15.195,.174,lime)
            if not far:
                for j in range(8):b(s*3.153,-6.318-j*1.877,.564,.121,1.518,.476,'#c6b298')
            collider((s*4.91,0,2.78),(3.182,10,5.56))
            collider((s*16.044,-3.55,2.78),(12.62,16.75,5.56))
        collider((0,-12.57,-.466),(6.38,15.67,.945))
        anchor('Loi_vao',(0,-19.88,.023))
    elif k==4:
        for s in [-1,1]:
            x=s*9.51
            planter(x,-9,.25,3.516)
            for j in range(7):
                y=-7.83+j*3.74
                b(s*11.57,y,.994,.379,.413,1.498,lime)
                cup(s*11.57,y,1.696,1.876,.286,.074,roof,6)
                if j!=6:
                    b(s*11.57,y+1.871,.681,.245,3.722,.86,stone)
                    b(s*11.57,y+1.871,1.154,.374,3.728,.166,roof)
            if not far:
                for j in range(9):
                    z=-3.81+.453*j;y=-17.214+j*.58
                    b(3.338*s,y,z,.481,.318,1.26,stone)
                rod((3.338*s,-17.214,-3.19),(3.338*s,-12.575,.513),.109,stone,8)
    elif k==5:
        for s in [-1,1]:
            for j in range(5):
                x=s*(1.337+1.637*j)
                z=2.786-.36*(j/4)**2
                rod((x,-2.665,z),(x,-2.665,z+.69),.016,wood,5)
                lantern(x,-2.665,z-.139,.19)
        if not far:
            for x,r in [(-4.2,1.45),(0,1.75),(4.2,1.45)]:
                for j in range(15):
                    a=(j+.5)*pi/15
                    box((x+(r+.123)*cos(a),-2.524,-2.1+(1.893 if x else 2.5)*sin(a)),(.223,.146,.36),lime if j%3 else stone,(0,-a,0))
        collider((0,0,.34),(18.7,4.98,.49))
    elif k==6:
        rng=Random(33)
        for s in [-1,1]:
            for j in range(6):
                x=s*5.26;y=2.737-j*1.17
                H=2.737-j*.34
                b(x,y,H*.5,1.097,1.146,H,'#92472c')
                if not far:
                    for i in range(int(H/.243)):
                        b(x,y,i*.243+.1,1.143,1.153,.201,rng.choice(['#9c4c2e','#aa5831','#85401e']))
                b(x,y,H+.078,1.15,1.166,.156,stone)
            for j in range(9):
                x,y=s*rng.uniform(3,6.44),rng.uniform(-7.22,-3.639)
                box((x,y,.157),(.737,.41,.344),brick,(.31,0,j),.041)
    elif k in [8,9]:
        w=4.365 if k==8 else 8.179;h=2.614 if k==8 else 1.714
        y=-4.16 if k==8 else -2.336
        for s in [-1,1]:
            start=1.384 if k==8 else .052
            for j in range(6):
                x=s*(start+(w-start)*j/5)
                cup(x,y,h-.133,h+.876,.071,.068,wood,7)
                if j==5:break
                xx=s*(start+(w-start)*(j+1)/5)
                for z in [h+.11,h+.774]:rod((x,y,z),(xx,y,z),.053,ochre,6)
                if not far:
                    for sign in [-1,1]:rod((x,y,h+.44+.285*sign),(xx,y,h+.44-.285*sign),.031,wood,5)
        if k==8:
            for s in [-1,1]:
                for i in range(5):
                    x=s*(1.291+.664*i)
                    box((x,-2.886,4.51),(.364,.067,.364),brick,(0,pi/4,0))
                    box((x,-2.924,4.51),(.214,.067,.214),lime,(0,pi/4,0))
        collider((0,0,h-.152),(2*w,5 if k==8 else 4.6,.213))
    elif k==10:
        for x in [-11.6,-5.9,0,5.9,11.6]:
            y=-10.28 if x else -8.02
            b(x,y,.368,3.795,1.72,.136,stone)
            for s in [-1,1]:
                rod((x+s*1.512,y-.69,.451),(x+s*1.512,y+.69,2.772),.073,wood,6)
                rod((x+s*1.512,y+.69,2.772),(x+s*1.512,y-.69,2.86),.073,wood,6)
            box((x,y,2.824),(3.294,1.581,.121),wood,(-.051,0,0))
        for x in [-8.785,-2.901,2.901,8.785]:planter(x,-9.572,.31,1.565)
    elif k in [11,12]:
        post=k==12
        w=12.4 if post else 16
        y=-6.947 if post else -14.9
        b(0,y-.673,-.158,w*2,3.57,.312,stone)
        for s in [-1,1]:
            lamp(s*(w-1.194),y-.995,0)
            planter(s*(w-4.177),y-.34,0,3.329)
            if post:
                x=s*5.44
                b(x,y,.798,.63,.616,1.595,'#29463c',.061)
                b(x,y-.318,1.335,.534,.045,.126,ink)
                b(x,y-.338,.984,.337,.023,.227,lime)
                b(x,y,1.601,.718,.676,.161,'#29463c',.063)
            else:
                for j in range(5):
                    x=s*(5.61+j*1.973)
                    cup(x,y-1.764,0,.772,.109,.109,iron,8)
                    cup(x,y-1.764,.672,.739,.116,.116,lime,8)
                    if j!=4:
                        rod((x,y-1.764,.614),(x+s*.986,y-1.764,.314),.026,iron,5)
                        rod((x+s*.986,y-1.764,.314),(x+s*1.973,y-1.764,.614),.026,iron,5)
        collider((0,.61,4),(w*1.82,9.9 if post else 23,8))
    elif k==13:
        for s in [-1,1]:
            for j in [6,12,16]:
                x=s*j;y=-3.885
                for t in [-1,1]:b(x+t*.824,y,.435,.169,.613,.454,iron)
                for i in range(4):b(x,y+(i-1.5)*.159,.694,2.061,.139,.077,W)
                for t in [-1,1]:rod((x+t*.836,y+.249,.664),(x+t*.836,y+.367,1.356),.048,iron,6)
                for i in range(3):b(x,y+.287+i*.031,.927+i*.157,2.061,.058,.121,W)
            planter(9*s,-3.885,.2,2.468)
        if not far:
            for j in range(9):
                b(0,-3.777-j*.38,.215-.321*(j+1),7.868,.087,.057,lime)
        collider((0,.37,-.043),(37,8,.479))

def register():
    for k,key in enumerate(keys):asset('di-san',key,labels[k],lambda far,k=k:old(far,k))
