import buildings as b
from kit import asset,part,rod,box,collider

def oscillating(far):
    b.far=far
    b.post(0,0,0,.05,.239,b.teal)
    b.post(0,0,.05,.54,.052,b.teal)
    b.post(0,0,.59,.29,.028,b.steel)
    if not far:
        b.post(0,0,.575,.032,.055,b.slate)
        b.post(0,0,.825,.046,.04,b.teal)
        box((0,-.119,.055),(.164,.062,.018),b.cream,bevel=.006)
        for i in range(4):
            box(((i-1.5)*.037,-.119,.071),(.029,.041,.017),b.red if not i else b.slate,bevel=.004)
    with part('FanHead',(0,0,.96)):
        b.fan_head(0,0,0)
        if not far:
            b.post(0,.046,1.044,.035,.009,b.steel)
            b.post(0,.046,1.078,.013,.017,b.gold)
            b.disk(0,-.192,.96,.025,.009,b.gold)
    collider((0,0,.6),(.54,.54,1.2))
    return {'parents':{'Canh quat':'FanHead'}}

def register():
    asset('noi-that','quat-dao-gio','Quạt đứng đảo gió',oscillating)
