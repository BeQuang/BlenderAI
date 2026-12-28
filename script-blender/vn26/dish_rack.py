from kit import *

def rack(far):
    frame,trim,wire,pan='#176762','#0e4244','#c8d7d5','#78aaa4'
    def bar(c,d,col=frame,angle=0):
        box(c,d,col,(0,angle,0),bevel=0 if far else .002)
    for side in (-1,1):
        bar((side*.109,0,.012),(.02,.295,.024),trim)
        bar((0,side*.17,.039),(.27,.012,.042))
        bar((side*.129,0,.068),(.011,.34,.011))
        if not far:
            for y in (-.141,.141):bar((side*.125,y,.05),(.012,.013,.046))
    bar((0,0,.027),(.255,.33,.008),pan,-.045)
    bar((.129,0,.039),(.012,.34,.041))
    for side in (-1,1):
        bar((-.129,side*.101,.036),(.012,.14,.035))
        bar((-.169,side*.03,.026),(.113,.005,.019),frame,-.06)
    bar((-.169,0,.018),(.113,.064,.006),pan,-.06)
    for i in range(-4,5,2 if far else 1):
        rod((-.129,i*.035,.063),(.129,i*.035,.063),.0035,wire,8)
    for i in range(2 if far else 4):
        y=.024+i*(.109 if far else .037)
        for side in (-1,1):
            rod((side*.102,y,.063),(side*.102,y+.025,.14),.0035,wire,8)
        rod((-.102,y+.025,.14),(.102,y+.025,.14),.0035,wire,8)
    anchor('Bowl',(0,-.077,.1305))
    anchor('Drain',(-.225,0,.014))
    collider((0,0,.073),(.27,.352,.146))

def register():
    asset('noi-that','gia-up-chen','Giá úp chén có khay thoát nước',rack)
