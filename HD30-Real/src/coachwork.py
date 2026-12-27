from real import *
def build(m):
    split('11  ·  客室 │ 防滑地板与搪瓷侧墙')
    dark('121b26',.105,-.493)
    porcelain=material('内装白釉','f5f4ef',.236,.073,.428,.00021)
    ivory=material('铝蜂窝饰板','e6eae9',.243,.12,.331,.00021)
    sand=material('浅灰密封胶','acb2b5',.54)
    steel=material('304 拉丝不锈钢','d3d5d8',.238,.952,.14,.00023)
    yellow=material('聚酯座椅 │ 金黄','ffbd0b',.194,.003,.574,.00013)
    amber=material('扶手 │ 耐磨软胶','ffb402',.214,.019,.431,.00026)
    coal=material('客室地胶','303442',.619,.089,.107,.0017,18.1)
    project(coal,'smooth_concrete_floor',1.637,.522,1.352,(.213,.494),.00092)
    luxnoise(coal,.266,.579,2.12,.00063)
    from varnish import waves
    waves(ivory,(.174,.276),(2.381,2.932,.832),.001286,.000049,.003)
    waves(porcelain,(.096,.187),(2.873,2.165,.93),.001483,.000039,.002)
    waves(yellow,(.092,.199),(3.16,4.29,6.63),.00087,.000031,.001)
    waves(steel,(.145,.274),(12.6,26.1,1.34),.00013,.000042,0.)
    brushed=material('挤压铝','74787e',.314,.807,.14,.00052)
    glass=glazing('中空玻璃','c4cac9',.396,.034,'b8ced4',.00082,1.906)
    glass2=glazing('夹胶挡风玻璃','bec6cb',.067,.031,'f2f6f5',.0006,1.326)
    charcoal=m['seal']
    red=material('扶稳铭牌','b73121',.32)
    darkred=material('安全标志','792626',.396)
    cold=emit('客室白光','eaf0ff',3.623)
    warm=emit('顶棚钻石微光','fffdfa',4.17)
    blue=emit('门楣显示屏','88bdd5',1.36)
    green=emit('车门运行灯','baffae',3.3)
    tint=emit('灯光反射','d2eeff',1.13)
    # Passenger bays local X=0, five per car. Side panels split around genuine holes.
    def pane(g,p,sd,y,mt,th=.007):
        poly=[(x,sd*y,z)for x,z in p]
        if th:flange(g,poly,(0,sd,0),th,mt)
        else:g.poly(poly,mt)
    def frame(g,p,q,sd,y,mt,th=.0):
        g.join([(x,sd*y,z)for x,z in p],[(x,sd*(y+th),z)for x,z in q],mt)
    def hand(g,pts,r,mat):
        g.pipe(pts,r,mat,12)
        for p in pts[1:-1]:ball(g,p,r,mat,9,5)
    g=Build();c=Build()
    g.box(0,0,-.035,4.56,2.92,.07,coal)
    g.box(0,0,2.391,4.56,2.96,.09,ivory)
    for sd in (-1,1):
        g.box(0,.532*sd,2.346,4.56,.017,.017,sand)
        g.box(0,.704*sd,2.33,4.56,.293,.023,cold)
        g.box(0,.886*sd,2.328,4.56,.069,.076,ivory)
        g.box(0,1.01*sd,2.313,4.56,.231,.109,ivory)
        for j in range(5):g.box(0,(.935+j*.04)*sd,2.25,4.56,.017,.019,m['iron'])
        for j in range(32):g.box(-2.20+j*.1425,1.012*sd,2.237,.01,.192,.016,ivory)
        c.box(0,1.269*sd,2.194,4.56,.408,.17,porcelain,M.Rotation(-sd*.479,3,'X'))
        # window bay
        g.box(0,sd*1.395,.454,2.704,.097,.908,ivory)
        g.box(0,sd*1.38,2.066,2.684,.139,.15,ivory)
        for u in (-1,1):
            g.box(u*1.194,sd*1.395,1.44,.32,.105,1.128,ivory)
            c.box(u*1.368,sd*1.29,1.035,.156,.255,2.069,porcelain)
            c.box(u*1.37,sd*1.299,.086,.17,.271,.161,brushed)
            c.box(u*1.347,sd*1.168,1.738,.131,.03,.264,red if u<0 else amber)
            for i in range(3):g.box(u*1.347,sd*1.151,1.711+.031*i,.088,.012,.012,ivory)
            # wind break and pull handle
            contour=rounded([(.806,.172),(1.263,.172),(1.263,1.573),(1.121,1.54),(.907,1.121),(.81,.832)],.108,5)
            g.poly([(1.266*u,sd*y,z)for y,z in contour],glass2)
            path=[(1.294*u,sd*y,z)for y,z in [(1.165,1.48),(1.076,1.427),(.943,1.215),(.827,.901),(.804,.806),(.804,.283),(.849,.207),(1.157,.202)]]
            hand(c,path,.018,steel)
            c.rod((u*1.294,sd*1.166,1.476),(u*1.294,sd*1.19,1.476),.05,brushed,13)
        outer=rr(0,1.449,2.19,1.196,.006,5)
        rim=rr(0,1.447,2.056,1.083,.139,5)
        inner=rr(0,1.447,1.982,1.009,.119,5)
        frame(g,outer,rim,sd,1.329,porcelain,.028)
        frame(g,rim,inner,sd,1.357,charcoal,.017)
        frame(g,inner,inner,sd,1.374,charcoal,.062)
        pane(g,inner,sd,1.436,glass,0)
        # paired seats and high-gloss yellow injection moulds
        for j in range(6):
            ctr=(j-2.5)*.416
            profile=[(.841,.375),(.841,.420),(.867,.444),(.904,.455),(1.013,.451),(1.155,.431),(1.2,.438),(1.229,.463),(1.244,.49),(1.259,.62),(1.289,.761),(1.306,.818),(1.322,.833)]
            prev=None
            for d in (-1,-.92,-.776,-.62,-.29,0,.29,.62,.776,.92,1):
                curve=[(ctr+.207*d,sd*(y-.017*abs(d)**2*max(0,(z-.453)/.38)),z+.027*abs(d)**2-.047*max(abs(d)-.75,0)*max(0,z-.52)*8)for y,z in profile]
                if prev:g.join(prev,curve,yellow if abs(d+.049)<.939 else porcelain,False,True)
                prev=curve
        c.box(0,sd*1.095,.37,2.53,.478,.099,porcelain)
        c.box(0,sd*1.244,.308,2.436,.172,.104,brushed)
        for u in (-1,1):
            pts=[(1.204*u,sd*y,z)for y,z in [(.939,.436),(.938,.56),(.971,.609),(1.22,.664),(1.248,.648)]]
            hand(c,pts,.015,steel)
            # door half, high and low panes on both leaves
            x=u*1.861
            g.box(x,sd*1.39,.062,.832,.018,.123,ivory)
            g.box(x,sd*1.388,1.093,.832,.031,.155,ivory)
            g.box(x,sd*1.389,2.034,.832,.053,.113,ivory)
            g.box(x-.342*u,sd*1.388,1.037,.177,.035,1.918,ivory)
            g.box(x+.315*u,sd*1.39,1.037,.207,.052,1.918,ivory)
            for low,high,offset in [(.112,1.079,0),(1.145,2.02,1)]:
                inside=rounded([(x-.27*u,low+(.207 if not offset else .05)),(x-.11*u,low+.046),(x+.246*u,low+.046),(x+.246*u,high-.047),(x-.088*u,high-.047),(x-.27*u,high-(.19 if offset else .047))],.041,4)
                points=[(x+(a-x)*1.099,(low+high)/2+(b0-(low+high)/2)*1.055)for a,b0 in inside]
                # 30-sided matching boundary
                outer=rounded([(x-.308*u,low),(x-.11*u,low),(x+.291*u,low),(x+.291*u,high),(x-.08*u,high),(x-.308*u,high)],.006,4)
                frame(g,outer,points,sd,1.359,porcelain)
                frame(g,points,inside,sd,1.359,charcoal,.019)
                pane(g,inside,sd,1.381,glass,0)
            g.box(x+.4*u,sd*1.354,1.049,.036,.052,2.038,charcoal)
            cx=x+.323*u
            pts=[(cx+.048*cos(i*pi/12),sd*1.346,1.61+.048*sin(i*pi/12)) for i in range(25)]
            g.pipe(pts,.0045,darkred,5);g.rod((cx-.033,sd*1.344,1.643),(cx+.033,sd*1.344,1.577),.0045,darkred,5)
            g.poly([(cx-.045,sd*1.346,1.701),(cx+.045,sd*1.346,1.701),(cx,sd*1.346,1.789)],amber)
            g.box(cx,sd*1.346,1.491,.071,.006,.043,darkred)
            for j in range(5):g.box(cx,sd*1.346,1.417-j*.028,.031,.006,.016,darkred)
            g.box(u*2.013,sd*1.279,.009,.554,.227,.018,steel)
            g.box(u*2.006,sd*1.115,.006,.542,.056,.012,yellow)
            # Straight guides and the anti-trap door edge.
            g.box(x+.379*u,sd*1.337,1.028,.01,.012,2.03,brushed)
            for j in range(4):
                g.box(x-.327*u,sd*1.339,.226+j*.517,.015,.012,.125,brushed)
        from coachtrim import fittings
        fittings(m,g,c,sd,porcelain,ivory,steel,charcoal,brushed,amber,red,blue)
        c.rod((-2.28,sd*.657,2.051),(2.28,sd*.657,2.051),.0175,steel,16)
        for x in (-1.108,1.108):
            c.rod((x,sd*.657,2.035),(x,sd*.657,2.346),.015,steel,12)
            c.rod((x,sd*.657,2.024),(x,sd*.657,2.081),.027,brushed,12)
    for j in range(16):
        for i in ((-2,0,2)if j%2 else (-1,1)):
            g.box((j-7.5)*.285,i*.187,2.338,.089,.089,.011,sand,M.Rotation(.785,3,'Z'))
            g.box((j-7.5)*.285,i*.187,2.332,.077,.077,.011,warm,M.Rotation(.785,3,'Z'))
    # oval three-part central rail and a narrower footplate
    for u in [-1,1]:
        def offset(z):
            return .1466*ramp((z-.224)/.439)*ramp((2.06-z)/.429)
        pts=[(.069*u*offset(z),.996*u*offset(z),z) for z in [.12]+[.226+j*.033 for j in range(15)]+[1.612+j*.033 for j in range(15)]+[2.22]]
        hand(c,pts,.0159,steel)
    c.rod((0,0,.0),(0,0,.273),.025,steel,15)
    c.rod((0,0,.267),(0,0,.298),.027,brushed,18,.024)
    c.rod((0,0,1.997),(0,0,2.057),.027,brushed,18,.023)
    c.rod((0,0,1.961),(0,0,2.347),.024,steel,15)
    c.rod((0,0,.0),(0,0,.045),.051,steel,17)
    main=g.bake('客室原型',linkall=False);eff=c.bake('抛光内饰原型',bevel=.007,segments=2,linkall=False)
    g=Build()
    # Soft triangle handle, not a cut-out.
    tri=rounded([(-.023,-.136),(-.084,-.19),(-.086,-.225),(-.052,-.243),(.055,-.243),(.086,-.225),(.085,-.186),(.023,-.136)],.036,4)
    pa=[(x,0,h)for x,h in tri]
    g.pipe(pa+pa[:1],.013,amber,12)
    for p in pa:ball(g,p,.0133,amber,9,6)
    g.box(0,0,-.067,.035,.012,.115,charcoal)
    for k in [-1,1]:
        g.box(.016*k,0.,-.062,.005,.014,.099,m['iron'])
        g.rod((.022*k,-.012,-.102),(.022*k,.012,-.102),.005,steel,8)
    g.rod((-.011,.018,-.074),(.011,.018,-.074),.002,brushed,6)
    g.box(0,0,-.098,.051,.021,.044,brushed)
    g.box(0,0,-.13,.047,.024,.03,amber)
    g.rod((-.028,0,0),(.028,0,0),.026,brushed,14)
    g.rod((0,-.012,-.101),(0,-.017,-.101),.0054,m['iron'],9)
    ring=g.bake('扶手原型',linkall=False)
    split('12  ·  客室与吊环')
    for n in range(-1,9):
        x=n*4.56
        instance(main,'客窗与车门',(x,0,0));instance(eff,'黄座与扶手',(x,0,0))
        for sd in [-1,1]:
            light('行李架侧灯',(x,sd*.691,2.283),41.5,'f6f7ff',4.55,(x,sd*.317,.576),.246)
            for k in range(6):
                dx=(k-2.5)*.437
                handle=instance(ring,'工程黄吊环',(x+dx,sd*.657,2.051))
                drift=rnd.uniform(.15,.84)
                for f in range(A-3,Z+7,4):
                    t=(f-A)/25
                    handle.rotation_euler.x=radians(-2.+3.49*sin(5.74*t+drift))
                    handle.rotation_euler.y=radians(1.85*sin(4.7*t+drift*.51))
                    handle.keyframe_insert(data_path='rotation_euler',frame=f)
                linear(handle)
    from coachtrim import wayfinding
    wayfinding(m,ivory,steel,red,darkred)
    # Doorway and gangway on the centre line. Slip plates, end walls and destination screens.
    yled=emit('运行方向 点阵字','ffbd28',3.5)
    split('13  ·  车端门与信息屏')
    g=Build()
    ledge=material('端部显示器黑玻璃','131c21',.145,.316,.15)
    for xi in [15.96,38.76]:
        for sd in (-1,1):
            g.box(xi,sd*1.09,1.093,.278,.632,2.24,ivory)
            g.box(xi-.148,sd*.779,1.067,.059,.102,2.159,steel)
            g.box(xi-.122,sd*1.107,1.351,.15,.456,.674,blue)
            g.box(xi-.202,sd*1.109,1.351,.029,.409,.619,m['hub'])
            g.box(xi-.241,sd*1.117,.907,.051,.238,.099,red)
        g.box(xi,0,2.165,.316,2.868,.373,porcelain)
        g.box(xi-.176,0,2.119,.078,1.485,.236,ledge)
        g.box(xi,0,.026,.287,1.523,.047,brushed)
        if xi>25:
            g.box(xi,0,1.049,.095,1.525,2.104,ivory)
            g.box(xi-.05,0,1.354,.038,.71,.683,glass)
            g.box(xi-.104,0,1.27,.068,.729,.123,yellow)
            g.box(xi-.098,0,1.549,.061,.725,.485,m['hub'])
        else:
            sculpt('列车方向','开往  德清高铁站',(xi-.225,0,2.135),.157,yled,orient=(pi/2,0,-pi/2),thick=.0012,depth=.0001,maxw=1.318)
    g.bake('车端 | 挡板、通道和屏幕',bevel=.005,segments=1)
    # Dark walls outside the express train; parallax is through genuine window recesses.
    split('14  ·  车外流动的隧道')
    drift=empty('窗外线缆的相对运动')
    g=Build()
    for sd in [-1,1]:
        g.box(12,sd*3.,1.61,108,.19,4.15,m['iron'])
        for j in range(6):g.box(12,sd*2.81,1.177+.114*j,108,.065,.035,m['seal'])
        for k in range(-13,19):
            x=k*3.16
            g.box(x,sd*2.708,1.116,.117,.138,3.22,m['bed'])
            g.box(x,sd*2.807,1.973,1.443,.084,.086,tint)
            if k%3==0:light('车窗漏光',(x,sd*2.491,1.82),19,'b1deff',1.45,(x,0,.473),.293,parent=drift)
    g.bake('窗外隧道',drift)
    filmcurve(drift,'location',[(A,-13.68),(Z,13.68)],0)
    scene.cycles.samples=46
    # Float towards the main aisle; rack focus from the foreground handle to the seats.
    def cam(t):
        p=(-2.343+1.35*t,.416-.111*t,1.721-.123*t)
        return p,(3.6,1.179-1.331*t,1.421-.1*t),24.8-3.9*t,1.613+2.9*(3*t*t-2*t*t*t)
    def shoulder(t):
        p=(-3.483+1.7*t,-.467+.205*t,1.579+.042*sin(1.468*t)-.108*t)
        q=(3.813,1.091-.807*t,1.321+.113*t)
        return p,q,21.11+3.482*t,1.944+3.271*ramp(t*1.051),.478-.436*t
    camera(cam if opt('angle','fly')=='old' else shoulder,None,3.759,shutter=.437)
