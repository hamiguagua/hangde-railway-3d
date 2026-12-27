from real import *
# Walkers in the two nearest groups. All positions in metres, local +Y facing forward.
def spower(t,n):return abs(t)**n*(-1. if t<0 else 1.)
def tube(g,sections,mt,n=16,form=.91,wrinkle=0.,phase=0.,closed=True):
    start=len(g.verts)
    for row,(z,x,y,w,d)in enumerate(sections):
        for col1 in range(n):
            a=col1*2*pi/n
            # Offset the folds so that the hems move over the larger folds.
            r=1+wrinkle*(.5*sin(4*a+4*z+phase)+.383*cos(7*a-7.8*z)+.374*sin(5*a+phase+.6*row))
            g.verts.append((x+w*r*spower(cos(a),form),y+d*r*spower(sin(a),form),z+.0021*wrinkle*sin(5*a+phase)))
            if row:
                q=start+n*row
                u=q+col1;v=q+(col1+1)%n
                g.face((u-n,v-n,v,u),mt,True)
    if closed:
        g.face(tuple(reversed(range(start,start+n))),mt)
        g.face(tuple(range(start+(len(sections)-1)*n,start+len(sections)*n)),mt)
def head(g,m,hair,tone,seed,female,scarf=False):
    # Origin at neck. Nose bridge, hairline and jaw taper in both axes.
    tube(g,[(.011,0,.072,.031,.031),(.025,0,.058,.055,.057),(.053,0,.036,.073,.087),
          (.091,0,.023,.084,.101),(.119,0,.024,.086,.089),(.151,0,.021,.085,.102),
          (.19,0,.017,.077,.085),(.23,0,.009,.052,.064),(.239,0,.008,.015,.025)],tone,20)
    ball(g,(0,.119,.085),(.014,.022,.015),tone,10,7)
    g.rod((0,.114,.123),(0,.123,.089),.008,tone,10,.014)
    g.pipe([(-.023,.117,.052),(.0,.123,.05),(.021,.118,.052)],.0023,m['grim'],5)
    for k in [-1,1]:
        ball(g,(.083*k,.02,.092),(.014,.021,.03),tone,9,6)
        ball(g,(.035*k,.111,.107),(.015,.004,.0045),hair,9,5)
        g.pipe([(.018*k,.113,.127),(.046*k,.107,.132),(.062*k,.096,.124)],.0039,hair,6)
        if seed%5==0:
            g.pipe([(.009*k,.122,.118),(.066*k,.105,.119),(.059*k,.106,.091),(.018*k,.122,.09),(.009*k,.122,.118),(.0,.126,.113)],.00255,m['iron'],5)
            g.pipe([(.066*k,.105,.117),(.083*k,.024,.11)],.0025,m['iron'],5)
    size=[.0,.011,.023,.006][seed%4]
    tube(g,[(.071,0,-.04,.077,.049),(.107,0,-.015,.091,.086),(.149,0,.002,.098,.103),(.179,0,.006,.099,.116),
        (.217+size,-.003,.014,.087,.094),(.237+size,.006,.019,.054,.063),(.248+size,.011,.017,.018,.024)],hair,18,.9,.051,seed)
    for i in range(6):
        s=-.076+i*.028
        g.rod((s+.021,.08-.29*abs(s),.196+size),(s,.123-.54*abs(s),.151+.007*sin(i*4.+seed)),.021,hair,8,.006)
    if female:
        if seed%3:
            tube(g,[(-.136,.009,-.112,.026,.021),(-.096,.008,-.132,.034,.027),(-.029,.016,-.133,.045,.042),
                    (.032,0,-.128,.044,.04),(.081,-.004,-.108,.026,.022),(.123,0,-.054,.046,.06)],hair,12,.87,.137)
            ball(g,(0,-.088,.083),(.036,.045,.032),m['seal'],12,6)
        else:
            ball(g,(-.012,-.076,.193),(.068,.057,.062),hair,13,9)
        for k in [-1,1]:g.pipe([(.071*k,.047,.189),(.089*k,.052,.118),(.086*k,.041,.043),(.077*k,.04,.017)],.014,hair,7)
    else:
        for k in [-1,1]:
            g.rod((.068*k,.002,.156),(.081*k,.051,.097),.028,hair,9,.008)
        if seed%3==0:
            ball(g,(0,.007,.198),(.107,.12,.066),m['mask'],18,9)
            ball(g,(0,.112,.156),(.097,.069,.009),m['mask'],18,6)
def backpack(g,m,bag,edge,w,seed):
    tube(g,[(.948,0,-.145,w*.66,.051),(.967,0,-.155,w*.95,.088),(1.023,.0,-.16,w,.099),
        (1.158,0,-.163,w,.094),(1.29,0,-.14,w*.897,.077),(1.346,0,-.122,w*.806,.066),
        (1.378,.0,-.112,w*.596,.04)],bag,16,.61,.064,seed)
    # Piping, exterior pocket, zipped placket and padded straps.
    tube(g,[(.98,0,-.238,w*.76,.021),(1.011,0,-.246,w*.809,.034),(1.132,0,-.243,w*.768,.028),
        (1.157,0,-.241,w*.639,.021)],bag,14,.53,.068)
    g.pipe([(-.091,-.266,1.103),(-.04,-.277,1.108),(.066,-.274,1.109),(.092,-.267,1.106)],.004,edge,6)
    g.box(w*.468,-.281,1.096,.011,.01,.023,m['hub'],(.02,.34,0))
    g.box(0,-.232,1.237,.044,.009,.033,m['hub'])
    for s in [-1,1]:
        g.pipe([(s*.109,-.226,.99),(s*.131,-.207,1.104),(s*.119,-.204,1.246),(s*.092,-.174,1.332),(0,-.165,1.365)],.005,edge,5)
        g.pipe([(s*.105,-.15,1.277),(s*.127,.004,1.435),(s*.14,.122,1.368),(s*.156,.113,1.226),(s*.171,.031,1.115),(s*.136,-.133,1.04)],.0188,edge,9)
        g.box(.146*s,.124,1.259,.041,.019,.034,m['grim'],(-.069,.071*s,0))
    if seed%2:
        g.rod((w,-.154,1.073),(w,-.15,1.23),.03,m['hub'],10,.026)
        g.rod((w,-.15,1.226),(w,-.15,1.246),.02,m['ink'],10)
def dress(m,x,y,sd,vel,floor,order):
    seed=order+int(y*2.61)+int(x*3.4)
    rn=random.Random(126+int(x*1072+y*6217)+order)
    turn=pi if sd==-1 else (0. if sd==1 else sd)
    woman=(seed+order)%5 in (0,2) or order==2
    height=rn.uniform(.936,1.014) if woman else rn.uniform(.983,1.081)
    if y<12:height=[1.04,.954,.977,1.019,.948,.964,1.043,1.004,.946][order%9]
    width=rn.uniform(.885,.981)if woman else rn.uniform(.94,1.13)
    wrist=rn.uniform(.964,1.038)
    phase=rn.random()
    traveller=K=='plaza'
    trolley=traveller and order in (0,2,4,5,7,9,11,13,16,18)
    root=empty(('旅客'if traveller else'学生')+'  │  %02d  ·  步行'%order)
    root['步速 m/s']=vel
    root['身高 m']=height*1.64
    root.scale=(height*width,height,height);root.rotation_euler.z=turn
    skin=material('面部肤色',rn.choice(['b07c5a','b98668','c48b68','d9a788','bf8c6b']),.658)
    hair=material('深色头发',rn.choice(['231d1a','1a1613','181613','2a2522','392e25']),.658)
    def cloth(n,p):
        return material(n,p,.761,.0,.0,micro=.00031,noise=28.)
    pant=cloth('布料  │  裤装',['4a5660','213146','262627','403e36','86725c','353331','293341','56585a','272423'][order%9])
    colors=['182b38','ddd9cf','818c96','493333','b28a63','ced6ce','87959e','69645a','152534','989790','504539']
    if y>15:colors=colors[3:]+colors[:3]
    if traveller:colors=['978774','283747','9b5038','4e4a3a','ddd6c6','647a81','bdb7b2','513f3a','2c374e','beb8a9','495663','9f8b79','33464b','899386']
    coat=cloth('布料  │  外搭',colors[order%len(colors)])
    base=cloth('布料  │  层搭',rn.choice(['b8bbbc','d9d3c4','242222','e3e1e1']))
    mid=cloth('布料  │  罗纹',rn.choice(['242832','21272a','4d4238','656361','434644']))
    bag=cloth('书包面料',rn.choice(['212326','5c4438','534042','243344','5c5a46','363d3d']))
    sole=material('鞋底  │  橡胶','a7a399',.69)
    upper=material('鞋面  │  织物',rn.choice(['d9d8c9','d6d7d3','242429','23222a']),.638)
    g=Build()
    # Torso has a slight forward lean from the hips. Shoulder width and sleeve length vary.
    tube(g,[(.806,0,-.011,.155,.091),(.844,0,-.021,.179,.128),(.938,0,-.008,.171,.113),(.993,.0,.001,.151,.111)],pant,18,.81,.048,seed)
    tube(g,[(.905,0,.003,.183,.143),(.921,.0,.008,.185,.137),(.952,0,.013,.17,.134),(.987,.0,.012,.182,.133),
        (1.043,.0,.02,.168,.118),(1.078,-.004,.021,.178,.126),(1.127,.003,.025,.166,.116),
        (1.201,.0,.029,.17,.121),(1.289,0,.035,.19,.128),(1.35,0,.027,.212,.119),
        (1.397,0,.03,.193,.088),(1.427,0,.039,.13,.073),(1.441,0,.049,.078,.063)],coat,22,.846,.078,seed)
    tube(g,[(1.386,0,.034,.073,.073),(1.457,0,.063,.06,.063),(1.518,0,.092,.062,.057)],skin,16)
    g.pipe([(-.071,.081,1.435),(-.051,.129,1.381),(0,.158,1.352),(.052,.135,1.381),(.073,.081,1.434)],.012,base,8)
    if order%4 in (0,2):
        g.pipe([(0,.154,.929),(.003,.154,1.011),(.0,.143,1.115),(0,.152,1.184),(0,.165,1.256),(.0,.152,1.371)],.0047,mid,6)
        for k in [-1,1]:
            g.rod((.066*k,.126,1.045),(.134*k,.105,1.13),.005,mid,5)
            if woman:g.rod((.053*k,.153,1.369),(.061*k,.166,1.228),.0031,base,5)
        tube(g,[(1.247,0.,-.109,.112,.051),(1.327,0.,-.093,.141,.052),(1.414,0.,-.059,.156,.065),(1.465,0,-.029,.111,.037)],coat,14,.874,.13)
    if trolley and order%2==0:
        g.pipe([(-.058,.154,1.367),(.004,.17,1.334),(.074,.14,1.397)],.012,mid,6)
    elif order%3!=1:
        backpack(g,m,bag,mid,.151 if not woman else .139,seed)
    else:
        g.pipe([(-.137,-.128,1.039),(.112,-.085,1.374),(.111,.016,1.42),(.103,.125,1.34),(-.021,.168,1.214),(-.172,.074,1.062)],.014,mid)
        tube(g,[(.789,-.188,-.021,.047,.154),(.819,-.183,-.02,.062,.164),(1.062,-.174,-.01,.059,.142),(1.103,-.159,-.021,.039,.119)],bag,14,.69,.071)
    if order%4==2:
        g.pipe([(-.047,.127,1.411),(0,.178,1.26),(.052,.134,1.419)],.0049,mid,8)
        g.box(0,.179,1.241,.059,.009,.085,base,(-.117,.021,.061))
        g.box(0,.184,1.255,.052,.002,.018,coat)
    chest=g.bake('外套、书包与胸前细节',root)
    g=Build();head(g,m,hair,skin,seed,woman)
    noggin=g.bake('发型与五官',chest,location=(0,.08,1.438))
    lean=rn.uniform(-.119,.119);look=.342 if order%5==1 else -.294 if order%5==0 else .124
    for f in range(A-2,Z+4,2):
        t=(f-A)/25;w=2*pi*(phase+t*vel/(1.325*height))
        chest.rotation_euler=(.004*cos(w),.012*sin(w),-.068*cos(w+.271))
        chest.keyframe_insert(data_path='rotation_euler',frame=f)
        noggin.rotation_euler=(lean+.03*sin(w*.4),.014*sin(w*.91),look*(.413+.623*cos(1.68*t+phase))+ .065*sin(w+.2))
        noggin.keyframe_insert(data_path='rotation_euler',frame=f)
    for q in [chest,noggin]:linear(q)
    rain=traveller and order==6
    if rain:parasol(m,chest)
    if trolley:
        case=carry(m,root,order,vel,height)
    for k in [-1,1]:
        g=Build()
        tube(g,[(-.323,k*.04,.023,.053,.064),(-.309,k*.031,.009,.061,.068),(-.276,k*.029,.0,.063,.055),(-.252,k*.033,.001,.066,.061),
              (-.197,k*.03,-.002,.071,.065),(-.168,k*.033,.001,.073,.062),(-.078,k*.02,0,.079,.071),(-.026,.005*k,.009,.074,.079),
              (.018,.0,.018,.067,.072),(.047,-.015*k,.01,.053,.043),(.062,-.022*k,.006,.024,.028)],coat,14,.91,.095,seed)
        tube(g,[(-.536,k*.032,.113,.044,.041),(-.512,k*.036,.106,.041,.043),(-.473,k*.044,.092,.052,.048),
              (-.443,.046*k,.077,.048,.052),(-.401,k*.045,.063,.054,.057),(-.356,k*.041,.038,.06,.064),(-.292,k*.039,.013,.063,.064)],coat,14,.94,.102,seed)
        g.rod((k*.032,.101,-.526),(k*.032,.111,-.541),.043,mid,12)
        ball(g,(k*.036,.131,-.581),(.029,.04,.059),skin,11,8)
        for i in range(4):
            g.rod((k*.04,.104+.017*i,-.592),(.021*k,.132+i*.016,-.643+.004*abs(i-2)),.0084,skin,7)
        g.rod((k*.016,.121,-.559),(.011*k,.18,-.603),.0112,skin,7)
        arm=g.bake('袖管与手',chest,location=(k*.17,.023,1.349))
        arm.scale.z=wrist
        g=Build()
        tube(g,[(-.474,0,0,.069,.071),(-.426,0,0,.08,.083),(-.398,0,.006,.081,.082),(-.362,0,.003,.079,.089),
             (-.329,0,.004,.079,.086),(-.251,.0,-.002,.084,.093),(-.156,k*.002,-.007,.089,.109),(-.07,.0,-.009,.093,.112),
             (.018,-.006*k,.0,.09,.107),(.046,-.008*k,.0,.078,.084)],pant,14,.89,.068,seed)
        thigh=g.bake('衣褶  │  大腿',root,location=(k*.083,.0,.896))
        g=Build()
        tube(g,[(-.39,.0,-.002,.057,.061),(-.382,0,.0,.061,.064),(-.355,.005*k,-.001,.056,.061),(-.323,.004*k,.002,.063,.063),
             (-.291,0,0,.061,.061),(-.241,0,-.007,.062,.068),(-.148,0,-.008,.071,.073),(-.126,.003*k,-.007,.07,.079),
             (-.088,0.,.002,.074,.074),(-.025,.0,.006,.076,.082),(.01,.0,.0,.073,.076),(.051,.0,.0,.055,.067)],pant,14,.863,.078,seed)
        g.rod((0,0,-.372),(0,0,-.431),.042,upper,12)
        leg=g.bake('衣褶  │  裤腿',thigh,location=(0,0,-.421))
        g=Build()
        tube(g,[(-.047,.0,.056,.054,.14),(-.024,0,.056,.057,.137),(-.019,.0,.056,.057,.139)],sole,14,.698)
        tube(g,[(-.022,.0,.056,.056,.137),(.012,.0,.055,.058,.135),(.026,0,.035,.056,.112),(.06,0,-.009,.044,.056)],upper,15,.74)
        for j in range(4):g.rod((-.037,.042+.017*j,.044-.004*j),(.037,.042+.017*j,.044-.004*j),.0029,sole,6)
        foot=g.bake('鞋带和鞋底',leg,location=(0,0,-.415))
        if rain and k==1:
            arm.rotation_euler.y=.106
        for f in range(A-2,Z+4):
            sec=(f-A)/25;stride=1.325;end=.531;L=2*pi
            t=(phase+sec*vel/(stride*height)+(.5 if k<0 else 0))%1.
            swing=max(0.,(t-end)/(1-end))
            dist=stride*(end*.5-t+swing*swing*(3.-2.*swing))
            lift=.108*sin(pi*swing)**1.51
            roll=.063*sin(L*t)-.387*sin(pi*swing)**2
            # Ground the heel throughout the double-support interval.
            hip=.829+.028*cos(2*L*(t-.249))
            down=hip-.051-lift-(max(0.,-roll)*.134 if t<end else 0.)
            d=min(.83599,hypot(dist,down))
            a=atan2(dist,down)+acos(min(1.,(.421**2+d*d-.415**2)/(2*.421*d)))
            bend=acos(max(-1,min(1,(.421**2+.415**2-d*d)/(2*.421*.415))))-pi
            thigh.rotation_euler.x=a;leg.rotation_euler.x=bend
            foot.rotation_euler.x=roll-a-bend
            arm.rotation_euler.x=-.27*cos(t*L-.102)-.15+.011*k
            if rain and k==1:
                arm.rotation_euler.x=.69+.013*cos(t*L)
            if trolley and k==1:
                # Grip on the telescopic bar. The wheels stay on the plaza as the shoulder rises.
                z=.896-hip+.042
                theta=.49+.0114*sin(L*t-.181)
                case.location=(.359,-.532,z)
                # Case trails the walker: positive local Y is the direction of travel.
                case.rotation_euler.x=-theta
                case.keyframe_insert(data_path='location',frame=f)
                case.keyframe_insert(data_path='rotation_euler',frame=f)
                goal=V((.346,-.532+.825*sin(theta),z+.825*cos(theta)))
                pose=mu.Euler((.004*cos(L*t),.012*sin(L*t),-.068*cos(L*t+.271))).to_matrix()
                reach=pose.transposed()@goal-arm.location
                grip=V((.033,.131,-.59))
                rot=grip.rotation_difference(reach)
                arm.rotation_euler=rot.to_euler('XYZ',arm.rotation_euler)
                arm.scale=(reach.length/grip.length,)*3
                arm.keyframe_insert(data_path='scale',frame=f)
                for axis in [1,2]:arm.keyframe_insert(data_path='rotation_euler',index=axis,frame=f)
            for q in [thigh,leg,foot,arm]:q.keyframe_insert(data_path='rotation_euler',index=0,frame=f)
            if k==1:
                sway=.018*sin(t*L-.254)
                root.location=(x-vel*sec*sin(turn)+sway*cos(turn),y+vel*sec*cos(turn)+sway*sin(turn),floor+height*(hip-.896))
                root.keyframe_insert(data_path='location',frame=f)
        for q in [thigh,leg,foot,arm]:linear(q)
    if trolley:linear(case)
    linear(root)
def parasol(m,chest):
    g=Build()
    fab=material('雨伞  │  藏青','26425c',.362,.06,.12,micro=.00034,noise=16.6)
    seam=shade('防水接缝','355974',.37,.14)
    bar=m['hub']
    grip=V((.161,.482,.991));cap=V((.116,.093,2.054))
    g.rod(grip,cap,.0081,bar,8)
    g.rod(grip,grip+(cap-grip)*.127,.019,m['seal'],10)
    g.rod(cap,cap+V((.0,-.006,.043)),.011,bar,7)
    def p(i,t,w=0.):
        n=2*pi*i/8
        a=n+pi*.25*w
        r=.627*t*(1.-.049*sin(pi*w))
        return tuple(cap+V((cos(a)*r,sin(a)*r,-.314*t**1.84+.038*sin(pi*w)*t*t-.043*r*cos(a)-.067*sin(a)*r)))
    for j in range(8):
        old=None
        for i in range(1,13):
            line=[p(j,i/12,h/6)for h in range(7)]
            if old:g.join(old,line,fab,False,True)
            else:g.poly([tuple(cap),*line],fab)
            old=line
        g.pipe([p(j,i/12)for i in range(13)],.0038,seam,5)
        g.pipe([p(j,1.,i/6)for i in range(7)],.0051,bar,5)
        g.rod(V(cap)+V((0.,.064,-.203)),p(j,.54),.0033,bar,6)
    g.bake('三维雨伞、伞骨与手柄',chest)
def carry(m,root,order,velocity,height):
    o=empty('行李  │  拉杆箱',root)
    paint=band(shade('箱体  │  模压纹理',['77909d','94674e','414958','7c4141','c6b69a','394541','b8baba'][order%7],.319,.26,.28),.235,.413,84,.00017)
    alloy=m['hub'];trim=m['seal'];lite=m['shell']
    g=Build()
    tube(g,[(.071,0,0,.119,.058),(.083,.0,.0,.147,.081),(.113,.0,.0,.163,.102),(.158,0.,.0,.167,.111),
         (.432,.0,.0,.167,.11),(.47,.0,0,.161,.1),(.504,.0,.0,.145,.084),(.517,.0,0,.12,.059)],paint,20,.394)
    for k in [-1,1]:
        for i in range(7):
            y=k*.109
            g.rod((.037*(i-3),y,.136),(.037*(i-3),y,.453),.0071,paint,6)
        g.rod((k*.067,.0,.484),(k*.067,0,.817),.014,alloy,8)
        g.rod((k*.067,.0,.796),(k*.067,0,.832),.014,trim,8)
        g.box(k*.162,.0,.288,.022,.015,.336,trim)
        g.rod((k*.112,.0,.001),(k*.145,.0,.002),.016,m['steel'],8)
        g.box(k*.126,.023,.061,.037,.085,.103,trim,(.31,0,0))
        h=Build()
        h.rod((-.014,0,0),(.014,0,0),.041,trim,14)
        h.rod((-.018,0,0),(.018,0,0),.021,alloy,14)
        h.box(.018*k,.019,0,.003,.009,.009,m['steel'])
        wh=h.bake('行李箱橡胶轮',o,location=(k*.15,0,0))
        anim(wh,lambda t:dict(rotation_euler=(-t*(Z-A)*velocity/25/.041/height,0,0)),range(A-2,Z+4))
    g.box(.0,.0,.825,.153,.033,.032,trim)
    g.box(.0,-.116,.422,.086,.009,.035,lite,(.0,.108,.0))
    g.box(.0,-.121,.424,.049,.003,.008,m['grim'])
    g.bake('箱体、伸缩把与挂牌',o)
    return o
