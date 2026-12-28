"""Phương tiện đường bộ. Trục bánh theo X, mũi xe hướng -Y."""
from kit import *
from math import sin,cos,pi,tau,atan2
S=(-1,1)
tire='20232B'
rub='343946'
steel='8D9DA6'
chrome='DDE3DA'
glass='244255'
shine='476F84'
white='F2EEE4'
red='C52D28'
amber='FFB229'
yellow='F3AD2C'
blue='147887'

def shell(rows,c):
    # Tiết diện theo chiều dọc, hai cạnh vát giữ phản sáng ở mức xa.
    v=[]; f=[]
    for y,w,b,t in rows:
        e=min(w*.17,(t-b)*.22)
        v.extend((x,y,z) for x,z in [(-w+e,b),(w-e,b),(w,b+e),(w,t-e),(w-e,t),(-w+e,t),(-w,t-e),(-w,b+e)])
    for j in range(0,len(v)-8,8):
        for i in range(8):
            a=j+i; b=j+(i+1)%8
            f.append((a,a+8,b+8,b))
    mesh(v,[tuple(range(8)),*f,tuple(range(len(v)-1,len(v)-9,-1))],c)

def wheel(x,y,r,w,far,spokes=False):
    with part('banh_%s_%s'%(x,y),(x,y,r)):
        def hub(d,q,c):
            rod((x-w*d,y,r),(x+w*d,y,r),r*q,c,16)
        if spokes and not far:
            for i in range(16):
                a=tau*i/16; b=tau*(i+1)/16
                p=(x,y+.91*r*cos(a),r+.91*r*sin(a))
                rod(p,(x,y+.91*r*cos(b),r+.91*r*sin(b)),r*.097,tire,6)
                rod((x,y,r),p,.004,steel,4)
            hub(.65,.25,rub)
        else:
            hub(.5,1,tire)
            hub(.52,.62,steel)
            if not far:
                hub(.54,.48,rub)
                for i in range(6):
                    a=i*tau/6
                    rod((x-w*.55,y+.34*r*cos(a),r+.34*r*sin(a)),(x+w*.55,y+.34*r*cos(a),r+.34*r*sin(a)),r*.083,chrome,5)
        if not far: hub(.57,.20,chrome)

def bike(k,far):
    trike=k==2; pedal=k==0
    c=['1E928A','D84432','216AAA'][k]
    wheel(0,-.64,.28,.088,far,pedal)
    if trike:
        for s in S: wheel(.55*s,1.05,.32,.17,far)
        box((0,1.403,.54),(1.28,1.63,.12),rub)
        for s in S:
            box((.62*s,1.403,.81),(.05,1.63,.44),c)
            box((0,1.403+s*.79,.81),(1.24,.05,.44),c)
            if not far:
                for j in range(5): box((.65*s,.643+j*.38,.81),(.03,.04,.48),steel)
                box((.45*s,2.228,.6),(.19,.03,.07),red)
        rod((-.56,1.05,.32),(.56,1.05,.32),.07,rub)
    else: wheel(0,.57,.28,.09,far,pedal)
    for s in S:
        rod((.065*s,-.64,.28),(.05*s,-.41,.88),.022,steel)
        rod((.07*s,.57,.28),(.09*s,-.12,.28),.025,rub)
        rod((.09*s,.57,.28),(.09*s,.38,.65),.022,steel)
    shell([(-.55,.09,.60,.84),(-.43,.135,.29,.9),(-.27,.115,.25,.51),(-.18,.11,.25,.32)],c)
    box((0,-.04,.27),(.29,.54,.085),rub)
    shell([(.04,.115,.22,.36),(.16,.14,.28,.66),(.39,.15,.41,.69),(.58 if trike else .72,.103,.60,.73)],c)
    if not far:
        for i in range(7):
            a=-1+i*.33
            box((0,-.64+.32*sin(a),.28+.32*cos(a)),(.122,.12,.02),c,(-a,0,0))
        if not trike:
            box((0,.724,.673),(.145,.028,.064),red)
            box((0,.77,.54),(.16,.02,.108),white,(.24,0,0))
            rod((0,.76,.55),(0,.69,.68),.018,rub)
        if pedal:
            for s in S:
                rod((0,.115,.27),(.16*s,.115,.27+.13*s),.015,steel)
                box((.19*s,.115,.27+.13*s),(.1,.06,.025),rub)
    with part('yen',(0,.09,.69)):
        ball((0,.282 if trike else .36,.71),(.159,.287 if trike else .34,.058),tire,n=8 if far else 14)
    anchor('ngoi',(0,.24,.766))
    with part('chan_chong',(-.09,0,.26)): rod((-.09,0,.26),(-.24,.05,.012),.012,steel,6)
    with part('tay_lai',(0,-.41,.88)):
        rod((0,-.43,.82),(0,-.39,1.0),.04,steel)
        ball((0,-.39,.99),(.15,.1,.085),c,n=8)
        rod((0,-.44,.99),(0,-.51,.99),.065,white)
        for s in S:
            rod((0,-.39,.99),(.33*s,-.31,.98),.018,rub)
            if not far:
                rod((.23*s,-.34,.99),(.3*s,-.35,1.18),.007,steel,5)
                ball((.3*s,-.35,1.18),(.065,.022,.04),tire,n=8)
                ball((.18*s,-.43,.98),(.025,.04,.026),amber,n=6)
    if not far: logo(('thoi-dua','dom-dom','se-nau')[k],(0,-.553,.735),.148)
    if pedal:
        box((0,-.702,.796),(.35,.254,.22),rub,bevel=.037)
        box((0,-.702,.905),(.305,.216,.012),tire)
        if not far:
            for i in range(8): box((-.14+i*.04,-.83,.81),(.009,.009,.14),steel)
        rod((0,-.57,.81),(0,-.47,.81),.02,steel)
    collider((0,.66 if trike else 0,.49),(1.26 if trike else .44,3.12 if trike else 1.78,.97))

def car(k,far):
    pickup=k==1; taxi=k==2
    c=['257687','C14628','F1EEDC'][k]
    rear=[2.37,2.58,2.18][k]; roof=[1.78,1.81,1.53][k]
    end=[2.13,.78,1.46][k]
    shell([(-2.39,.81,.34,.87),(-2.08,.94,.31,1.0),(-1.37,.96,.32,1.077),(rear-.23,.962,.32,1.09),(rear,.88,.38,1.01)],c)
    shell([(-1.49,.9,1.005,1.075),(-.64,.89,1.00,roof-.03),(-.24,.89,1.0,roof),(end-.22,.88,1.0,roof-.02),(end,.874,1.0,1.69 if pickup else 1.096)],glass)
    box((0,(end-.88)/2,roof-.024),(1.565,end+.48,.087),c,bevel=.033)
    for s in S:
        wheel(s*.902,-1.52,.366,.232,far)
        wheel(s*.902,rear-.855,.366,.232,far)
        box((s*.959,.02,.384),(.052,2.24,.10),rub)
        box((s*.613,-2.39,.815),(.379,.047,.118),white,bevel=.029)
        box((s*.666,rear,.814),(.31,.043,.165),red)
        box((s*.921,-.848,1.165),(.278,.21,.126),c,bevel=.035)
        if taxi: box((s*.964,.04,.811),(.012,3.53,.132),blue)
        if not far:
            for y in [.2,end-.29]+([1.12] if k==0 else []):
                box((s*.884,y,(roof+1.025)/2),(.034,.103,roof-1.025),c)
            for y in [.02,.875 if k!=1 else .47]:
                box((s*.964,y,.956),(.028,.167,.034),chrome)
                box((s*.965,y+.13,.755),(.016,.012,.47),rub)
            box((s*.96,.23,1.014),(.025,2.78,.03),chrome)
            rod((s*.838,-1.45,1.05),(s*.8,-.694,roof-.03),.04,c,6)
            if not taxi:
                rod((s*.602,-.39,roof+.073),(s*.602,end-.405,roof+.073),.031,steel,6)
                for y in [-.39,end-.405]: rod((s*.602,y,roof),(s*.602,y,roof+.073),.024,rub)
            box((s*.627,-2.392,.506),(.18,.029,.043),amber)
    if pickup:
        box((0,1.664,1.089),(1.67,1.54,.032),rub)
        for s in S: box((s*.86,1.665,1.136),(.08,1.62,.133),c)
        box((0,2.476,1.126),(1.78,.075,.15),c)
    if taxi:
        box((0,.1,roof+.112),(.55,.262,.202),amber,bevel=.044)
        if not far: text('TAXI',(0,-.036,roof+.108),.104,tire)
    box((0,-2.394,.679),(.804,.041,.36),rub,bevel=.017)
    box((0,-2.38,.394),(1.47,.12,.085),steel)
    if not far:
        for j in range(4): box((0,-2.419,.562+.067*j),(.754,.012,.015),chrome)
        logo(['song-ca','trau-vang','chim-sao'][k],(0,-2.432,.733),.32)
        box((0,-2.435,.51),(.415,.02,.112),amber if taxi else white)
    anchor('ghe_lai',(-.43,-.45,.632))
    collider((0,(rear-2.39)/2,.92),(1.93,rear+2.39,roof))

def cab(y,w,b,h,c,far):
    box((0,y,b+h/2),(w,1.6,h),c,bevel=.074)
    box((0,y-.804,b+h*.62),(w*.906,.04,h*.484),glass,bevel=.017)
    box((0,y,b+h),(w+.06,1.75,.108),c,bevel=.035)
    for s in S:
        box((s*w*.5,y-.041,b+h*.62),(.036,1.21,h*.484),glass)
        if not far:
            box((s*w*.5,y+.25,b+h*.62),(.048,.044,h*.49),steel)
            rod((s*w*.45,y-.71,b+h*.82),(s*(w*.5+.122),y-.94,b+h*.8),.025,rub,6)
            box((s*(w*.5+.122),y-.94,b+h*.735),(.106,.114,.285),rub,bevel=.022)
            box((s*w*.5,y+.37,b+h*.315),(.043,.20,.05),steel)
    anchor('ngoi_lai',(-w*.256,y,b+.45))

def truck(k,far):
    c=['1F77A9','318657','DF562C','D8A328'][k]
    for y in [-2.58,1.52,2.67]:
        for s in S: wheel(s*1.01,y,.5,.349,far)
    box((0,.07,.752),(1.77,7.15,.577),rub)
    cab(-2.792,2.32,.92,1.91,c,far)
    box((0,-3.538,.676),(2.34,.24,.415),steel,bevel=.06)
    box((0,-3.606,1.285),(1.315,.047,.518),rub)
    for s in S:
        box((s*.904,-3.618,1.162),(.383,.097,.211),white)
        box((s*.99,-3.658,.761),(.324,.04,.07),amber)
        box((s*.875,3.659,.72),(.315,.08,.11),red)
        box((s*.989,-.97,.74),(.33,1.21,.548),steel,bevel=.06)
    if not far:
        for i in range(4): box((0,-3.64,1.097+.113*i),(1.231,.021,.032),steel)
        logo(['canh-kien','cuu-van','voi-con','cuu-van'][k],(0,-3.661,1.343),.62)
        box((0,-3.665,.753),(.436,.025,.15),amber)
    if k==2:
        rod((0,-1.725,2.202),(0,3.566,2.202),1.135,chrome,10 if far else 24)
        for y in [-1.53,.938,3.321]:
            rod((0,y,2.202),(0,y+.139,2.202),1.16,c,10 if far else 24)
            box((0,y,1.286),(1.84,.177,.46),steel)
        for y in [-.87,.58,2.24]: rod((0,y,3.25),(0,y,3.46),.32,rub,8)
        if not far:
            for s in S:
                box((s*1.147,.88,2.2),(.046,5.25,.196),c)
                rod((s*1.06,3.63,.823),(s*1.06,3.63,3.12),.02,steel,6)
    elif k==0:
        box((0,.899,2.37),(2.41,5.332,2.59),white,bevel=.045)
        box((0,-2.047,3.28),(1.38,.65,.627),white,bevel=.062)
        box((0,-2.383,3.28),(1.22,.036,.412),rub)
        if not far:
            logo('canh-kien',(0,-2.412,3.281),1.084)
            for s in S:
                box((s*1.21,.899,1.443),(.035,5.28,.26),c)
                box((s*.698,3.584,2.367),(.042,.067,2.44),steel)
                for i in range(14): box((s*1.209,-1.567+.377*i,2.564),(.012,.031,1.86),chrome)
    elif k==1:
        shell([(-1.77,1.135,1.066,2.97),(-1.384,1.164,1.064,3.23),(2.685,1.164,1.064,3.23),(3.712,1.126,.783,2.43)],c)
        box((0,3.715,1.681),(1.963,.04,1.04),rub)
        for s in S:
            box((s*1.16,.51,2.131),(.034,4.164,.39),white)
            rod((s*1.128,2.825,3.048),(s*1.128,3.63,1.24),.081,amber)
            if not far:
                for i in range(5): box((s*1.17,-1.44+i*.81,2.092),(.075,.085,1.795),c)
    else:
        with part('thung_ben',(0,3.27,1.12)):
            box((0,.86,1.178),(2.43,5.28,.191),steel)
            for s in S:
                box((s*1.162,.86,1.967),(.11,5.27,1.43),c)
                box((0,.86+s*2.577,1.97),(2.296,.108,1.43),c)
                box((s*1.16,.86,2.703),(.179,5.36,.095),rub)
                if not far:
                    for i in range(7): box((s*1.243,-1.608+i*.804,1.982),(.081,.109,1.377),c,(.21,0,0))
    collider((0,0,1.61),(2.35,7.32,3.21))

def coach(rail,far):
    c='125684' if rail else 'A82233'
    l,w=(8,1.476) if rail else (5.93,1.234)
    shell([(-l,w-.12,.575,3.45),(-l+.327,w,.397,3.78),(l-.19,w,.408,3.78),(l,w-.07,.55,3.65)],white)
    if rail:
        for s in S:
            box((0,s*(l-1.76),.55),(2.36,2.84,.559),rub)
            for q in S: wheel(q*.78,s*(l-1.76),.462,.31,far)
        box((0,-l-.08,1.827),(1.116,.423,2.554),rub)
        box((0,-l-.303,1.806),(.88,.06,2.214),steel)
        box((0,-l-.339,2.187),(.685,.05,.79),glass)
    else:
        for s in S:
            for y in [-3.65,2.4,3.68]: wheel(s*1.08,y,.51,.36,far)
            rod((s*1.038,-5.751,3.218),(s*1.36,-6.293,2.961),.06,c)
            box((s*1.36,-6.293,2.78),(.156,.179,.52),rub,bevel=.059)
            box((s*.832,-l-.035,.911),(.424,.066,.146),white,bevel=.032)
        box((0,-l-.015,2.439),(2.198,.086,1.916),glass,bevel=.042)
        box((0,-l-.018,.734),(1.27,.08,.298),rub)
        box((0,-l-.017,1.244),(2.15,.071,.36),c)
        logo('dam-dai',(0,-l-.065,1.242),1.174)
        anchor('ngoi_lai',(-.57,-4.83,1.144))
    for s in S:
        box((s*w,0,1.242),(.025,2*l-.716,.55),c)
        box((s*w,0,2.506),(.028,2*l-.69,1.16 if rail else 1.78),glass)
        box((s*w,0,1.634),(.039,2*l-.69,.111),red if rail else amber)
        if not rail: box((s*w,0,2.416),(.052,2*l-.69,.176),rub)
        if not far:
            for i in range(11):
                y=(l-.442)*(i/5-1)
                box((s*(w+.006),y,2.557),(.045,.122,1.155 if rail else 1.757),white if rail else rub)
                if i<10:
                    box((s*(w+.017),y+(l-.44)*.105,2.881),(.015,(l-.48)*.178,.137),shine)
                    box((s*(w+.022),y+.162,2.513),(.012,.197,1.12 if rail else 1.52),steel)
            for y in [-.723*l,.765*l]:
                box((s*w,y,.889),(.045,.775,.525),chrome)
        if rail or s==1:
            box((s*(w+.027),-l+.861,1.913),(.051,.895,2.435),steel)
            box((s*(w+.056),-l+.861,2.439),(.035,.697,1.072),glass)
    box((0,0,3.824),(1.614,4.542,.211),chrome,bevel=.079)
    collider((0,0,2.08),(2*w,2*l,3.57))

def machine(k,far):
    c=['E17B19',yellow,'C43220','D85526'][k]
    if k in [0,2]:
        for s in S:
            wheel(.69*s,-.824,.358 if not k else .484,.289,far)
            wheel(.714*s,.764,.324 if not k else .749,.374,far)
    else:
        for s in S:
            box((s*.966,0,.381),(.534,3.593,.762),tire,bevel=.286)
            if not far:
                for i in range(6):
                    y=-1.396+.547*i
                    rod((s*1.21,y,.378),(s*1.252,y,.378),.282,rub,12)
                    rod((s*1.246,y,.378),(s*1.271,y,.378),.151,steel,10)
                for i in range(15): box((.97*s,-1.504+.215*i,.755),(.558,.072,.048),rub)
    box((0,0,.769),(1.296,2.541,.575),rub,bevel=.101)
    if k==0:
        box((0,.699,1.092),(1.275,1.341,.748),c,bevel=.204)
        box((0,.004,1.175),(.721,.67,.165),tire,bevel=.07)
        box((0,.265,1.431),(.759,.134,.561),tire,(-.126,0,0),.05)
        anchor('ngoi_lai',(0,.014,1.264))
        for s in S:
            for y in [-.703,.5]: box((s*.577,y,1.606),(.078,.078,1.577),rub)
            box((s*.494,-1.247,1.34),(.157,.18,2.62),rub)
        box((0,-.1,2.404),(1.302,1.431,.108),c)
        with part('gia_nang',(0,-1.45,.39)):
            box((0,-1.421,.515),(1.289,.16,.573),c)
            for s in S:
                box((s*.451,-1.994,.149),(.149,1.246,.069),steel)
                box((s*.451,-1.49,.469),(.152,.093,.711),rub)
    elif k==1:
        rod((0,0,.739),(0,0,1.037),.873,steel,16)
        box((0,.347,1.46),(2.356,2.998,.886),c,bevel=.239)
        box((-.601,-.426,2.17),(1.08,1.692,1.641),glass,bevel=.14)
        box((-.601,-.426,3.008),(1.157,1.873,.101),c)
        anchor('ngoi_lai',(-.597,-.404,1.735))
        with part('can_xuc',(.388,-.744,1.525)):
            p=[(.388,-.744,1.525),(.388,-2.205,3.43),(.388,-3.687,3.734),(.388,-4.28,.84)]
            for a,b in zip(p,p[1:]): rod(a,b,.257,c,6,.201)
            for a in p: rod((.096,*a[1:]),(.693,*a[1:]),.155,rub,10)
            if not far:
                rod((.093,-1.148,1.459),(.093,-2.205,3.43),.098,steel)
                rod((.093,-1.148,1.459),(.093,-1.718,2.512),.141,c)
                rod((.393,-3.026,3.675),(.393,-4.18,1.58),.084,chrome)
        with part('gau_xuc',p[-1]):
            box((.388,-4.24,.643),(1.194,.35,.982),rub,(.197,0,0),.124)
            box((.388,-3.838,.237),(1.206,.928,.179),rub,bevel=.068)
            for s in S: box((.388+s*.553,-3.945,.511),(.099,.668,.637),rub,(.201,0,0),.041)
            if not far:
                for i in range(6): box((-.095+.193*i,-3.287,.207),(.09,.269,.121),steel)
    elif k==2:
        cab(.508,1.164,1.026,1.709,c,far)
        box((0,-.922,1.129),(1.046,1.369,.804),c,bevel=.106)
        box((0,-1.609,1.148),(.784,.032,.51),rub)
        rod((.409,-.537,1.311),(.409,-.537,2.728),.073,rub)
        for s in S:
            box((s*.759,.759,1.574),(.515,1.229,.093),c)
            box((s*.419,-1.623,1.436),(.161,.038,.118),white)
        if not far:
            for i in range(6): box((0,-1.628,.95+.071*i),(.75,.023,.013),steel)
    else:
        box((0,.401,1.663),(2.53,2.664,1.753),white,bevel=.193)
        box((0,.535,2.29),(2.591,2.013,.476),c,bevel=.068)
        cab(-.905,1.701,1.25,1.749,c,far)
        rod((.832,1.252,2.71),(3.746,1.252,3.188),.148,chrome)
        rod((.832,1.252,2.049),(.832,1.252,2.71),.166,c)
        rod((3.746,1.252,3.188),(3.746,1.252,2.871),.153,rub)
        box((0,-1.916,.512),(3.724,1.171,.402),c,bevel=.131)
        for s in S: box((s*1.816,-2.119,.763),(.132,1.428,.784),c,(-.21,0,0),.06)
        with part('guong_gat',(0,-2.346,.871)):
            rod((-1.841,-2.346,.871),(1.841,-2.346,.871),.079,rub)
            if not far:
                for i in range(6):
                    a=i*tau/6
                    y,z=-2.346+.379*cos(a),.871+.379*sin(a)
                    rod((-1.753,y,z),(1.753,y,z),.033,steel,6)
                    for x in [-1.61,0,1.61]: rod((x,-2.346,.871),(x,y,z),.025,rub,5)

def register():
    for fn,items in [
        (bike,'xe-dap-dien:Xe đạp điện|xe-may-dien:Xe máy điện|xe-ba-gac:Xe ba gác chở hàng'),
        (car,'xe-bay-cho:Xe gia đình 7 chỗ|xe-ban-tai:Xe bán tải|taxi:Taxi'),
        (truck,'xe-lanh:Xe tải đông lạnh|xe-rac:Xe ép rác|xe-bon:Xe bồn|xe-ben:Xe ben'),
        (coach,'giuong-nam:Xe khách giường nằm|tau-khach:Toa tàu khách'),
        (machine,'xe-nang:Xe nâng hàng|may-xuc:Máy xúc bánh xích|may-keo:Máy kéo|may-gat:Máy gặt đập liên hợp')]:
        for i,row in enumerate(items.split('|')):
            slug,title=row.split(':')
            asset('xe-co',slug,title,lambda far,i=i,fn=fn:fn(i,far))


