from kit import *

def purifier(far):
    teal,ivory,trim,steel='#116562','#f4eddc','#163e45','#a6c7cd'
    def block(y,z,w,d,h,c,b=.009):
        box((0,y,z),(w,d,h),c,bevel=0 if far else b)
    block(0,.018,.312,.424,.036,trim)
    block(.077,.273,.304,.262,.494,ivory,.019)
    block(-.117,.436,.303,.148,.164,teal,.015)
    block(.008,.525,.312,.407,.024,trim)
    block(-.125,.044,.22,.154,.016,steel,.005)
    block(-.056,.204,.209,.009,.294,teal,.004)
    block(-.193,.445,.224,.009,.091,trim,.004)
    block(-.201,.452,.063,.01,.013,'#71fbe0',.003)
    rod((0,-.135,.355),(0,-.135,.319),.022,steel,12,.014)
    rod((0,-.135,.319),(0,-.135,.312),.014,trim,12)
    if not far:
        for i in range(-4,5):
            box((i*.021,-.125,.052),(.009,.114,.003),trim,bevel=.001)
        for i in (-1,1):
            rod((i*.078,-.197,.444),(i*.078,-.203,.444),.014,steel,16)
            rod((i*.078,-.203,.444),(i*.078,-.205,.444),.008,'#54ccdf' if i<0 else '#f6c875',12)
            for j in range(6):
                box((i*.152,.099,.128+j*.018),(.003,.114,.006),trim)
    anchor('Spout',(0,-.135,.312))
    anchor('Tray',(0,-.135,.054))
    collider((0,0,.269),(.312,.424,.538))

def register():
    asset('noi-that','may-loc-nuoc-de-ban','Máy lọc nước để bàn',purifier)
