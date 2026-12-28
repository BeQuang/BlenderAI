from kit import *

def build_torch(far):
    dark,metal,orange='#172d37','#395866','#f6a338'
    def ring(x,end,r,col,r2=None):
        rod((x,0,.027),(end,0,.027),r,col,16 if far else 24,r2)
    ring(-.083,.029,.017,metal)
    ring(-.087,-.073,.019,dark)
    ring(.025,.048,.018,dark,.027)
    ring(.048,.079,.027,orange)
    ring(.079,.085,.027,dark)
    ring(.085,.086,.022,'#adcbd1')
    ring(.086,.087,.014,'#fef0c4')
    if not far:
        ring(-.071,-.066,.018,orange)
        for i in range(7):
            x=-.062+i*.009
            ring(x,x+.004,.018,dark)
        for x in [.049,.055,.061]:ring(x,x+.003,.0275,metal)
        box((.014,0,.044),(.022,.016,.006),dark,bevel=.002)
        box((.014,0,.048),(.014,.010,.004),orange,bevel=.001)
        box((-.032,.017,.027),(.067,.004,.009),'#87999b',bevel=.001)
    anchor('Beam',(.088,0,.027))
    collider((0,0,.027),(.174,.055,.055))

def register():
    asset('vat-pham','den-pin-bo-tui','Đèn pin bỏ túi',build_torch)
