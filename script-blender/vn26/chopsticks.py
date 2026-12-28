"""Bamboo chopsticks with a celadon ceramic rest. Dimensions in metres."""
from kit import *

def pair(far):
    jade,deep,cream='#68b8a7','#25615c','#ffedc7'
    bamboo,red,gold='#d9944a','#88281f','#f4bd5c'
    # Raised ends keep the pair on the saddle.
    box((0,0,.003),(.048,.018,.006),deep,bevel=.001)
    box((0,0,.0088),(.059,.022,.0076),jade,bevel=.002)
    for side in (-1,1):
        box((side*.026,0,.013),(.009,.022,.008),jade,(0,-side*.31,0),.002)
        if not far:
            for y in (-.011,.011):
                for i in range(3):
                    x=side*(.012+i*.004)
                    ball((x,y,.009),(.0014,.00045,.0014),cream,n=6)
        x=side*.007
        def pt(t):
            return (x,-.06+t,.0181-.056*t)
        with part('LeftStick' if side<0 else 'RightStick',pt(0)):
            rod(pt(0),pt(.195),.0019,bamboo,10,.0036)
            rod(pt(.195),pt(.25),.00365,red,10,.004)
            if not far:
                for t in (.194,.199,.241):
                    rod(pt(t),pt(t+.002),.0038 if t<.22 else .0041,gold,10)
                rod(pt(.25),pt(.2505),.0038,deep,10)
    collider((0,.065,.011),(.059,.251,.022))

def register():
    asset('vat-pham','dua-tre-gac-men-ngoc','Đũa tre và gác men ngọc',pair)
