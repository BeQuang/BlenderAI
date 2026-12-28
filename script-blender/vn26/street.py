from kit import *
def register():
    asset('tien-ich','bot-giao-nhan','Tủ nhận hàng Cánh Kiện',locker)
    asset('tien-ich','tram-xe-dap','Trạm đỗ xe đạp',racks)
    asset('tien-ich','thung-phan-loai','Thùng phân loại rác',bins)

def locker(far):
    box((0,0,.09),(2.68,.74,.18),'364450',bevel=.03)
    box((0,0,1.03),(2.64,.69,1.82),'132938',bevel=.035)
    for i in range(5):
        x=(i-2)*.52
        for j in range(4):
            z=.37+.442*j
            c='e59a38' if i in [0,4] else 'e8e5d7'
            if i==2 and j==2:
                box((0,-.36,z),(.508,.048,.428),'376073')
                box((0,-.397,z),(.347,.035,.278),'82d8cd',bevel=.012)
                if not far:
                    for q in range(3):box((-.057,-.418,z+.06-.047*q),(.165,.004,.023),'1a3d4c')
                continue
            with part('Ô %d-%d'%(i,j),(x-.25,-.37,z)) if not far else part('Thân',(0,0,0)):
                box((x,-.36,z),(.505,.05,.425),c,bevel=.01)
                if not far:
                    box((x+.163,-.391,z),(.092,.015,.035),'394a55',bevel=.005)
                    text(str(20+i-5*j),(x-.163,-.388,z+.145),.048,'283843')
    box((0,0,2.11),(2.85,.97,.36),'2c5261',bevel=.045)
    logo('canh-kien',(0,-.49,2.11),1.37)
    collider((0,0,1.13),(2.65,.75,2.26))
def racks(far):
    for s in (-1,1):box((0,s*.32,.043),(3.5,.14,.086),'45576a',bevel=.018)
    for i in range(6):
        x=(i-2.5)*.635
        for s in (-1,1):
            rod((x,s*.32,.08),(x,s*.32,.669),.034,'a4b4bd')
            rod((x,s*.32,.38),(x,s*.32,.49),.036,'ec9a36')
        n=4 if far else 12
        def arc(j):return x,.32*cos(pi*j/n),.66+.32*sin(pi*j/n)
        for j in range(n):rod(arc(j),arc(j+1),.035,'a4b4bd')
        collider((x,0,.48),(.07,.68,.96))
def bins(far):
    for i,(name,c) in enumerate(zip(('HỮU CƠ','TÁI CHẾ','CÒN LẠI'),('22755a','2b678b','dc7928'))):
        x=(i-1)*.56
        box((x,0,.48),(.527,.54,.81),c,bevel=.045)
        for s in (-1,1):rod((x+.195*s,.17,.1),(x+.266*s,.17,.1),.1,'213341')
        box((x,0,.92),(.55,.566,.116),'203640',bevel=.024)
        with part('Nắp '+name,(x,.25,.98)):box((x,0,1),(.504,.485,.061),c,bevel=.02)
        text(name,(x,-.274,.64),.065,'fff7dc')
        if not far:
            for k in range(3):box((x+.038*(k-1),-.278,.437),(.021,.02,.096),'fff7dc')

