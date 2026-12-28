# Local coordinates in metres. Negative Y faces the approach road.
def market(p):
 for x,y,w,d,z,tone in [(-10,1.5,8,20,3.58,'aba89a'),(-.75,2,6.9,19,3.92,'b4b7ad'),(9.1,2.7,7.1,17,3.38,'77869a')]:
  for side in [-1,1]:
   edge=x+side*(w/2-.43)
   for j in range(5):
    yy=y+(d-1)*(j/4-.5)
    B(edge,yy,z/2,.19,.19,z,'bfae91')
    B(edge,yy,.36,.34,.34,.72,'82766b')
   B(edge,y,z-.14,.17,d,.25,'5e5549')
   for j in range(5):
    yy=y+(d-1)*(j/4-.5)
    B(x+side*w/4,yy,z+.15,.12,w*.522,.15,'57483d',pi/2,side*.28)
   B(x+side*w/4,y,z+w*.072,d,w*.53,.09,tone,pi/2,side*.28)
   for j in range(int(d/.34)):
    B(x+side*w/4,y-d/2+.17+j*.34,z+w*.072+.06,.036,w*.53,.045,'d0caba',pi/2,side*.28)
   B(x+side*w/2,y,z-.06,.11,d,.17,'6e7677')
  B(x,y,z+w*.145,.32,d+.16,.13,'737573')
  B(x,y-d/2,z-.14,w,.15,.29,'b9ae98')
  for side in [-1,1]:
   B(x+side*w*.24,y-d/2,z+.17,.14,w*.51,.11,'e0cfaa',pi/2,side*.28)
  for j in range(4):
   for side in [-1,1]:
    extras.append((['sap-ca-que','sap-rau-que','sap-qua-que','sap-hoa-que'][(j+side+int(x))%4],p,x+side*1.94,y+(j-1.5)*3.95,side*pi/2,2.65))
  for j in range(8):
   cloth=('536c80','768993','9a967f')[int(x)%3]
   B(x+(j-3.5)*w/8,y-d/2-.94,z-.51,w/8,2.05,.075,cloth if j%3 else 'c2beaa',0,.26)
   B(x+(j-3.5)*w/8,y-d/2-1.94,z-.87,w/8,.07,.24,cloth)
 for x in [-11,-9,-7,7,9,11]:extras.append(('xe-may',p,x,-11.4,.55,1.86))
 return sign(p,-.75,-9.61,3.68,4.65)

def shrine(p):
 wall='d7bc84';wood='612d22';lime='e6d6af';tile='924633'
 B(0,3,.21,15.4,10.6,.38,'988376')
 for j in range(3):B(0,-2.48-j*.36,.08*(3-j),9,.39,.16*(3-j),'bdab93')
 B(0,3.94,1.83,13.95,7.76,3.15,wall)
 for y in [-1.55,.6,2.75,4.9,7.05]:
  for x in [-6.45,-2.18,2.18,6.45]:
   B(x,y,1.92,.28,.28,3.24,wood)
   for z,w,h,c in [(.52,.52,.25,'82786e'),(.72,.4,.16,lime),(3.18,.42,.13,'b28149'),(3.33,.68,.17,wood)]:B(x,y,z,w,w,h,c)
  B(0,y,3.48,14.2,.27,.22,wood)
 for x in [-4.32,0,4.32]:
  B(x,0,1.77,3.48,.2,2.77,'392520')
  for k in range(6):
   xx=x+(k-2.5)*.55
   B(xx,-.12,1.72,.51,.12,2.56,wood)
   for z in [.98,2.15]:B(xx,-.2,z,.4,.055,.84,'83402c')
   for l in range(4):B(xx+(l-1.5)*.087,-.24,2.18,.037,.04,.78,'492822')
 for side in [-1,1]:
  B(side*6.91,3,1.88,.41,10,3.1,wall)
  B(side*6.91,3,.69,.47,10,.55,'91725a')
  B(side*9.45,1,.52,.32,18,1.02,wall)
  B(side*9.45,1,1.08,.43,18,.13,lime)
  B(side*6.32,-8,.52,6.55,.32,1.02,wall)
  B(side*6.32,-8,1.08,6.55,.43,.13,lime)
  for x in [3.05,9.45]:
   for z,w,h,c in [(1,.58,2,wall),(.22,.78,.42,'94765d'),(1.94,.8,.17,lime),(2.1,.61,.18,tile),(2.24,.38,.15,lime)]:B(side*x,-8,z,w,w,h,c)
 # Four sloping roof faces with individual raised tile courses and lime hips.
 for side in [-1,1]:
  for j in range(89):
   x=(j-44)*.18;run=min(5.65,(8.05-abs(x))*1.35)
   yc=3+side*(5.65-run/2);zc=3.45+run*.19
   B(x,yc,zc,.185,run*1.07,.13,tile,0,-side*.363)
   B(x,yc,zc+.084,.085,run*1.07,.085,['af5c3c','ba6446','994f39'][j%3],0,-side*.363)
  for j in range(63):
   y=(j-31)*.18;run=(5.65-abs(y))/1.35
   B(side*(8.05-run/2),3+y,3.45+run*.256,.19,run*1.13,.17,tile,pi/2,side*.474)
   B(side*(8.05-run/2),3+y,3.55+run*.256,.08,run*1.13,.08,'b85e3a',pi/2,side*.474)
  B(0,3+side*5.65,3.43,16.25,.22,.23,lime)
  B(side*8.05,3,3.43,.23,11.35,.23,lime)
  for sx in [-1,1]:
   for j in range(44):
    t=j/43
    B(sx*(8.05-4.185*t),3+side*5.65*(1-t),3.62+t*2.15+.38*max(0,1-7*t)**2,.27,.29,.24,lime)
 B(0,3,5.74,8.28,.36,.37,lime)
 B(0,3,5.98,8.56,.24,.14,tile)
 for side in [-1,1]:
  for j in range(8):B(side*(4.05+j*.075),3,5.99+.008*j*j,.13,.29,.2,lime)
 extras.append(('cay-phuong-que',p,-7,-5.6,0,7.4))
 return sign(p,0,-1.83,2.91,3.3)
