from outdoors import *
from real import sky,sun,project,shade,scan,band,anim
def stone(m,x,y):
    split('10  ·  三潭印月  │  石灯')
    granite=material('水蚀青石','938882',.619,.026,0,.005,13.9)
    rampfield(granite,[(.16,'424034'),(.451,'69625e'),(.67,'988d7d'),(.816,'c5c1b0')],6.88,(1.1,1.19,1.57))
    dark=material('苔痕','413a33',.68,.01,0,.0042,34)
    vein=material('石雕外沿','a69d91',.576,.036,0,.0048,12.1)
    project(granite,'granite_wall',1.104,.879,2.07,(.197,.692),.00421)
    project(vein,'granite_tile',.952,.911,2.059,(.162,.614),.00218)
    project(dark,'concrete_wall_009',1.524,.782,1.42,(.15,.37),.00452)
    g=Build()
    revolve(g,x,y,[(-.311,.467),(.008,.447),(.109,.427),(.193,.405),(.243,.383),(.25,.322)],dark,64)
    revolve(g,x,y,[(.094,.426),(.203,.427),(.223,.413),(.236,.381),(.292,.34),(.347,.29),(.38,.262),(.416,.271),(.428,.313),(.45,.315)],granite,64)
    revolve(g,x,y,[(.426,.288),(.449,.285),(.538,.372),(.616,.412),(.711,.435),(.808,.446),(.903,.441),(.983,.42),(1.061,.381),(1.14,.304),(1.181,.222)],granite,96)
    for i in range(5):
        a=-1.764+2*pi*i/5.
        def p(w,z=.829):return (x+w*cos(a),y+w*sin(a),z)
        g.rod(p(.414),p(.461),.129,vein,32)
        g.rod(p(.462),p(.464),.091,dark,32)
        g.rod(p(.463),p(.466),.085,m['void'],32)
    for i in range(36):
        a=2*pi*i/36
        ball(g,(x+.341*cos(a),y+.341*sin(a),.256),(.031,.031,.052),granite,6,5)
        g.rod((x+.161*cos(a),y+.161*sin(a),1.282),(x+.169*cos(a),y+.169*sin(a),1.435),.014,dark,7)
    revolve(g,x,y,[(1.138,.261),(1.177,.293),(1.194,.311),(1.218,.339),(1.254,.333),(1.27,.296),(1.27,.202),(1.299,.157),(1.419,.148),(1.466,.25),(1.475,.279),(1.502,.28),(1.521,.231),(1.542,.227)],granite)
    revolve(g,x,y,[(1.511,.207),(1.551,.231),(1.599,.2),(1.639,.186),(1.690,.162),(1.753,.095),(1.82,.067),(1.859,.09),(1.883,.09),(1.906,.058),(1.946,.05)],granite)
    ball(g,(x,y,1.984),(.071,.07,.082),vein,26,16)
    revolve(g,x,y,[(2.033,.035),(2.059,.046),(2.083,.034),(2.125,.015),(2.154,.001)],granite,32)
    for i in range(10):
        a=2*pi*i/10
        g.pipe([(x+.156*cos(a),y+.156*sin(a),1.66),(x+.219*cos(a),y+.219*sin(a),1.573),(x+.286*cos(a),y+.286*sin(a),1.54),(x+.313*cos(a),y+.313*sin(a),1.56)],.016,granite)
        ball(g,(x+.248*cos(a),y+.248*sin(a),1.214),(.033,.033,.041),vein)
    g.bake('宝瓶、束腰、五孔球身与莲花座')
def pagoda(m,x,y,z):
    split('12  ·  雷峰塔   │  五层八角与宝刹')
    def at(n,h,rough=.49,metal=.136,glow=0):
        return fogmat(material(n,h,rough,metal,em=glow),'ecb48e',3180,.49)
    roof=at('筒瓦','38404a',.333,.596)
    ridge=at('脊饰','5b554c',.344,.641)
    stone=at('廊柱与石栏','aaa29a')
    wall=at('塔身','cc9d73',.66)
    window=at('塔窗','2b302f',.38,.441)
    red=at('朱漆','662b1a',.382,.077)
    gold=at('塔刹','e8a03a',.21,.75,.14)
    bright=at('檐下暖光','ffbb7d',.35,.31,.739)
    g=Build()
    def p(w,ang,h):return(x+w*cos(ang),y+w*sin(ang),z+h)
    def ring(h,r,d,mt):
        g.rod((x,y,z+h),(x,y,z+h+d),r,mt,8,sm=False)
    def rooflayer(h,r,deep):
        for j in range(8):
            a=j*pi/4
            def edge(s,t):
                a0=V(p(s*r,a,h));a1=V(p(s*r,a+pi/4,h))
                pos=a0.lerp(a1,t)
                pos.z+=deep*(1-s)**1.63+2.4*(t-.5)**2*s*s*s
                return tuple(pos)
            for t in range(20):
                v=t/20;u=v+.05
                last=None
                for kk in range(8):
                    s=1.-.129*kk
                    start,end=edge(s,v),edge(s,u)
                    if last:
                        g.quad(last[0],last[1],end,start,roof,True)
                        if t%3==0:g.rod(last[0],start,.057,ridge,5)
                    else:
                        g.rod(start,end,.184,roof,7)
                        w=V((0,0,.44));g.quad(start,end,V(end)-w,V(start)-w,red)
                        g.rod(V(start)-w,V(end)-w,.047,bright,6)
                    last=(start,end)
            g.pipe([edge(1-j*.128,0)for j in range(8)],.159,ridge,7)
            p0=V(edge(1.,0));p1=p0+V((.64*cos(a),.64*sin(a),.516))
            g.rod(p0,p1,.218,ridge,7,.087)
            g.rod(p0,p0-V((0,0,1.211)),.033,gold,5);ball(g,p0-V((0,0,1.21)),.16,gold,7,5)
    ring(-4,21.5,9.8,stone);ring(4.6,21.9,.86,red)
    rooflayer(5.97,23.9,9.86)
    for k in range(5):
        h=9.4+k*7.44;r=14.2-k*.53
        ring(h-2.17,r-1.2,8.85,wall);ring(h+.26,r+1.107,.627,stone);ring(h+.917,r+1.211,.131,red)
        for j in range(8):
            a=j*pi/4;lst=None
            for nd in range(9):
                t=nd/8
                def on(rad,ht):return V(p(rad,a,ht)).lerp(V(p(rad,a+pi/4,ht)),t)
                low=on(r+.927,h+.897)
                g.rod(low,low+V((0,0,1.285)),.094,stone,6)
                if lst is not None:
                    for z0 in (.315,1.065):g.rod(lst+V((0,0,z0)),low+V((0,0,z0)),.076,stone,6)
                lst=low
                if nd%2==0:g.rod(on(r-.09,h+.933),on(r-.09,h+5.78),.233,red,7)
                if nd and nd!=8:
                    pos=on(r-1.07,h+2.771);rot=M.Rotation(a+pi/8,3,'Z')
                    g.box(*pos,.22,1.071,3.543,window if nd%3 else bright,rot)
        ring(h+5.317,r+.76,.895,red)
        rooflayer(h+6.008,r+3.136,6.29 if k<4 else 10.396)
    top=55.
    revolve(g,x,y,[(z+top+v,w) for v,w in [(-5.1,3.05),(-3.4,2.),(-2.21,2.14),(-1.2,1.1),(0,1.84),(1.7,.95),(2.4,.6),(8.93,.327),(11.63,.051)]],gold,18)
    for k in range(7):g.rod((x,y,z+top+2.03+k*.901),(x,y,z+top+2.426+k*.901),1.418-k*.126,gold,18)
    g.bake('八面重檐与鎏金塔刹')
def boat(m,x,y,scale=1):
    split('13  ·  湖上摇橹船')
    wood=material('朱红木舷','673622',.37,.124,.08,.006,4.2)
    canvas=material('乌篷竹席','62452f',.72,.023,.113,.003,8.6)
    edge=material('篷船檐边','a2714a',.49)
    black=material('防水篷布','2a2527',.45)
    o=empty('摇橹船')
    o.scale=(scale,scale,scale)
    g=Build()
    for i in range(31):
        t=i/15-1;a=t*4.118
        r=1-.828*t**4;h=.442+.364*t**4
        row=[(a,r*b1,c1)for b1,c1 in [(-.889,h),(-.753,.112),(-.496,-.212),(.496,-.212),(.753,.112),(.889,h)]]
        if i:
            g.join(pr,row,wood,False)
            g.rod(pr[0],row[0],.059,edge,7)
            g.rod(pr[-1],row[-1],.059,edge,7)
        pr=row
    g.box(0,0,.32,6.46,1.318,.077,wood)
    for x1 in [-2.23,-1.12,.21,1.42,2.111]:g.box(x1,0,.531,.368,1.464,.071,edge)
    for x1 in (-1.722,-.4,1.22):
        for sd in [-1,1]:g.rod((x1,sd*.78,.389),(x1,sd*.78,1.82),.041,wood,7)
    for j in range(9):
        x1=-2.11+j*.502
        arch=[(x1,.968*cos(pi*k/20),1.575+.469*sin(pi*k/20)) for k in range(21)]
        g.pipe(arch,.032,edge)
        if j:g.join(pr,arch,canvas,False,True)
        pr=arch
    g.box(-.113,0,2.039,4.096,.151,.043,black)
    q=Build();q.rod((.083,.082,.093),(-2.031,-.562,-1.721),.045,wood,8)
    q.rod((-1.521,-.418,-1.325),(-2.116,-.595,-1.897),.076,edge,8,.092)
    oar=q.bake('摇橹',o,location=(-2.845,-.597,1.477))
    anim(oar,lambda t:dict(rotation_euler=(.091*sin(7.61*t),.041*sin(7.61*t+.92),.171*sin(7.61*t))),range(A-1,Z+2))
    # Ferryman under a straw hat, balancing on the stern
    g.box(-2.973,0,.434,1.039,1.17,.05,edge)
    g.rod((-2.875,-.237,.46),(-2.796,-.184,1.168),.073,black,9,.114)
    g.rod((-2.566,-.456,.46),(-2.752,-.258,1.168),.079,black,9,.113)
    g.rod((-2.769,-.197,1.114),(-2.885,-.23,1.611),.174,wood,14,.238)
    ball(g,(-2.898,-.227,1.808),(.121,.116,.155),wood,16,10)
    g.rod((-2.898,-.22,1.875),(-2.898,-.22,2.074),.327,edge,26,.012)
    g.rod((-2.822,-.382,1.586),(-3.029,-.653,1.387),.061,black,9)
    g.rod((-2.78,-.17,1.536),(-2.737,-.571,1.578),.06,black,9)
    g.bake('船篷与木舷',o,.008)
    for k in range(7):
        t=k/6
        o.location=(x+2.581*t,y,.029*sin(7*t));o.rotation_euler=(.016*sin(8*t),.007*cos(7*t),-.04)
        o.keyframe_insert(data_path='location',frame=round(A+(Z-A)*t))
        o.keyframe_insert(data_path='rotation_euler',frame=round(A+(Z-A)*t))
    linear(o)
def build(m):
    daylight(89.54,4.66,.261,2.08,-1.94,.19,'ffb06b',2.21,.8)
    # Keep direct sunlight and the atmospheric solar disk coincident.
    for nt0 in scene.world.node_tree.nodes:
        if nt0.type=='TEX_SKY':
            nt0.sun_rotation=-nt0.sun_rotation
            nt0.sun_intensity=.054
    morning=opt('view','silk')
    if morning=='silk':
        sky('industrial_sunset_02_puresky',-124.811,.255,.426,-.26,'e0ebff',.943,-.0447)
        sun(88.85,4.63,1.73,'ffa462',1.014)
    if morning=='dawn':
        sky('industrial_sunset_02_puresky',-124.47,.388,.493,.118,None,.944,-.057)
        sun(88.57,5.36,1.371,'ffb778',1.374)
    if morning=='blue':
        sky('industrial_sunset_02_puresky',-125.54,.286,.313,-.21,'bfd6ff',.811,-.027)
        sun(89.6,3.58,2.219,'ff9d56',.838)
    if morning=='honey':
        sky('industrial_sunset_02_puresky',-124.47,.322,.349,.062,'ffe2b7',.91,-.076)
        sun(88.58,6.5,1.256,'ffae57',1.567)
    water('西湖',0,2020,'183342',True,.671,2.907,.073,(0,1),.13,45.)
    stone(m,1.65,0.)
    light('晨光的水面反射',(-1.61,-1.342,1.318),46.2,'ffdfb1',2.48,(1.66,0,.856),1.831)
    light('湖面天光',(1.63,-4.25,3.876),32,'becadc',4.35,(1.351,-.1,1.022),2.42)
    hills(0,'adb9c9',2244,1.1,[(1360,72),(1680,89),(2090,141),(2690,198)],seed=34)
    tree=woods('c8c9d0',2635,.686)
    x0=-149;y0=1016
    g=Build()
    land=material('山麓松柏','294032',.94)
    fogmat(land,'bdb9b8',2927,.566)
    def f(x,y):
        return 2.+23.2*exp(-((x-x0)/133)**2-((y-y0)/91)**2)+15.*exp(-((x-173)/122)**2-((y-1082)/112)**2)+2.*noise3.noise(V((x*.03,y*.044,43)))
    for j in range(41):
        y=866+10*j
        row=[(x,y+10.6*cos(.02*x),f(x,y)-(.0 if j else 15))for x in range(-703,711,6)]
        if j:g.join(p,row,land,False,True)
        p=row
    g.bake('湖畔与夕照山')
    for j in range(1444):
        x=rnd.uniform(-489,475);y=rnd.uniform(879,1155)
        if abs(x-x0)<18 and abs(y-y0)<26:continue
        tree(x,y,f(x,y)-1.7,rnd.uniform(6.84,19.33),rnd.uniform(.81,1.64))
    for j in range(343):
        x=rnd.uniform(-370,370);y=rnd.uniform(876,898)
        tree(x,y,f(x,y)-.457,rnd.uniform(1.865,6.746),rnd.uniform(1.02,2.417))
    pagoda(m,x0,y0,25.)
    from glide import haze,birds
    haze(.733,'515574','cd8473',.237);birds(m)
    boat(m,-7.5,65.17,.92)
    boat(m,52.55,186.18,1.14)
    def pose(t):
        p=(-1.199+1.329*t,-13.393+.773*t,1.061+.189*t)
        q=(-.196+.341*t,121,2.119+1.011*t)
        return p,q,54.7+2.46*t,14.88+25.1*t
    camera(pose,None,9.5,shutter=.48)
    scene.cycles.samples=34
