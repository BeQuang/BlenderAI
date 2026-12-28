from kit import *

def bedside(far, sliding=False):
    wood,edge,gold='#985330','#603521','#dca755'
    def panel(z,w,d,h,color,y=0):
        box((0,y,z),(w,d,h),color,bevel=0 if far else .005)
    if sliding and not far:
        for side in (-1,1):
            box((side*.187,0,.29),(.016,.33,.405),wood,bevel=.002)
        panel(.29,.358,.014,.405,edge,.158)
        for h in (.096,.292,.485):
            panel(h,.358,.315,.014,edge)
    else:
        panel(.29,.39,.33,.405,wood)
    panel(.51,.425,.355,.035,edge)
    panel(.532,.425,.355,.013,'#c5824e')
    if far:panel(.045,.345,.29,.09,edge)
    else:
        for a in (-1,1):
            for b in (-1,1):
                rod((a*.165,b*.135,0),(a*.15,b*.12,.105),.016,edge,8,.023)
        for z in (.193,.391):
            def front():
                panel(z,.36,.018,.177,'#bc7240',-.17)
                rod((0,-.176,z),(0,-.202,z),.012,gold,10,.019)
            if not sliding:
                front()
                continue
            with part('LowerDrawer' if z<.3 else 'UpperDrawer',(0,0,z)):
                front()
                panel(z-.069,.34,.30,.012,'#d69758',-.011)
                panel(z-.006,.34,.012,.114,wood,.133)
                for side in (-1,1):
                    box((side*.164,-.017,z-.006),(.012,.288,.114),'#c6864a',bevel=.002)
    def lathe(z,h,r,r2,c):
        rod((0,0,z),(0,0,z+h),r,c,16 if far else 32,r2)
    lathe(.539,.022,.082,.082,gold)
    lathe(.561,.082,.062,.088,'#267c79')
    lathe(.643,.075,.088,.032,'#36958b')
    lathe(.718,.059,.022,.022,gold)
    with part('Silk',(0,0,0)):
        lathe(.745,.171,.145,.089,'#ffdda3')
    for z,r in [(.742,.148),(.913,.092)]:lathe(z,.009,r,r,edge)
    if not far:
        for i in range(16):
            t=i*pi/8
            rod((.146*cos(t),.146*sin(t),.747),(.09*cos(t),.09*sin(t),.917),.0026,'#a66330',5)
        rod((.098,0,.751),(.098,0,.647),.0015,edge,5)
        ball((.098,0,.644),(.008,.008,.014),gold,n=8)
    collider((0,0,.27),(.425,.355,.54))
    anchor('Light',(0,0,.80))

def register():
    asset('den','den-ngu-gom-ngoc','Đèn ngủ gốm ngọc và tủ đầu giường',bedside)
    asset('den','tu-keo-gom-ngoc','Tủ hai ngăn kéo và đèn gốm ngọc',lambda far: bedside(far,True))
