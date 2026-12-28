"""Wall mounted stereo soundbar, 1.06 m wide, rear surface at Y=0."""
from kit import *

def soundbar(far):
    wood,walnut,brass='#ad603a','#653525','#dca45a'
    charcoal,shadow,cone='#263436','#10191c','#465358'
    box((0,-.052,.062),(1.06,.104,.124),walnut,bevel=.009)
    box((0,-.105,.062),(1.032,.006,.108),charcoal,bevel=.002)
    for side in (-1,1):
        box((side*.517,-.054,.062),(.025,.108,.12),wood,bevel=.005)
        box((side*.502,-.107,.062),(.003,.004,.1),brass)
    if not far:
        for z in (.009,.115):
            box((0,-.106,z),(1.0,.003,.002),brass)
        for i in range(5):
            box((0,-.013-.018*i,.1242),(1.022,.0015,.0006),wood)
    def driver(x,r):
        # Continuous profile from trim through the surround to the dust cap.
        profile=[(1,.108,brass),(.94,.111,shadow),(.78,.115,cone),(.38,.109,shadow),(.26,.114,charcoal)]
        if far:profile=[(1,.108,brass),(.87,.11,shadow),(.36,.112,cone)]
        n=10 if far else 24
        for (u,y,col),(v,b,_) in zip(profile,profile[1:]):
            verts=[(x+r*w*cos(tau*i/n),-d,.062+r*w*sin(tau*i/n))
                   for w,d in [(u,y),(v,b)] for i in range(n)]
            mesh(verts,[(i,(i+1)%n,(i+1)%n+n,n+i) for i in range(n)],col,n)
        w,d,col=profile[-1]
        mesh([(x+r*w*cos(tau*i/n),-d,.062+r*w*sin(tau*i/n)) for i in range(n)],[tuple(range(n))],col)
    for sign in (-1,1):
        driver(sign*.422,.046)
        driver(sign*.304,.029)
        if not far:
            for i in range(8):
                box((sign*(.118+.015*i),-.109,.062),(.005,.003,.056-.004*abs(i-3)),shadow)
    box((0,-.109,.062),(.165,.007,.055),shadow,bevel=.005)
    with part('Indicator',(0,-.113,.062)):
        box((0,-.113,.062),(.056,.002,.006),'#e59b50')
    anchor('Mount',(0,0,.062))
    collider((0,-.058,.062),(1.06,.116,.124))

def register():
    asset('noi-that','loa-thanh-vo-go','Loa thanh vỏ gỗ',soundbar)
