from kit import *

def remote(far):
    def key(x,y,w,d,col,z=.018,h=.004):
        box((x,y,z+h/2),(w,d,h),col,bevel=0 if far else .0012)
    body='#20323a'
    box((0,0,.009),(.047,.174,.018),body,bevel=.003 if far else .006)
    if not far:
        key(0,0,.0473,.171,'#ba9365',.008,.001)
        key(0,.085,.016,.004,'#101719',.006,.006)
        key(0,-.071,.022,.002,'#d7b577')
    def disc(x,y,r,col,z=.018):
        rod((x,y,z),(x,y,z+.003),r,col,8 if far else 20)
    disc(-.012,.068,.006,'#f4503c')
    disc(0,.012,.017,'#ac9473')
    disc(0,.012,.014,'#445960',.019)
    disc(0,.012,.007,'#eae2cd',.021)
    if not far:
        for j in range(2):
            for i in range(3):key((i-1)*.013,.048-j*.012,.01,.008,'#c0d3ce')
        for i,col in enumerate(['#fa634d','#64bf96','#f8c54b','#67bbed']):
            key((i-1.5)*.009,-.053,.007,.005,col)
        for x in [-.012,.012]:
            key(x,-.026,.009,.029,'#526971')
            for y in [-.035,-.017]:key(x,y,.005,.001,'#ffffff',.022,.0005)
            key(x,-.017,.001,.005,'#ffffff',.022,.0005)
        disc(0,-.026,.004,'#deaa64')
    collider((0,0,.012),(.047,.174,.024))

def register():
    asset('vat-pham','dieu-khien-tv','Điều khiển TV viền đồng',remote)
