from real import *
from outdoors import woods,hills
from uni import gate,faculty,land
from gateway import trim,hedges,finish_background,ground
from people import pedestrians
from pave import channel

def aged(mt,level=1.822,amt=.768,weather=1.):
    nt=mt.node_tree;p=nt.nodes['Principled BSDF']
    tc=nod(nt,'TexCoord')
    v=nod(nt,'VectorMath',operation='MULTIPLY');v.inputs[1].default_value=(5.236,4.423,.521)
    link(nt,tc,'Object',v,0)
    n=nod(nt,'TexNoise')
    val(n,'Scale',.92);val(n,'Detail',7.09);val(n,'Roughness',.708);val(n,'Distortion',.117)
    link(nt,v,0,n,0)
    xyz=nod(nt,'SeparateXYZ');link(nt,tc,'Object',xyz,0)
    sub=nod(nt,'MapRange');link(nt,xyz,'Z',sub,0)
    val(sub,'From Min',-.07);val(sub,'From Max',level);val(sub,'To Min',1.146);val(sub,'To Max',.273)
    spout=nod(nt,'MapRange');link(nt,n,0,spout,0)
    val(spout,'From Min',.461);val(spout,'From Max',.673);val(spout,'To Min',.071);val(spout,'To Max',1.104)
    st=nod(nt,'Math',operation='MULTIPLY');link(nt,sub,0,st,0);link(nt,spout,0,st,1)
    dirt=nod(nt,'MixRGB',blend_type='MULTIPLY')
    nt.links.new(p.inputs['Base Color'].links[0].from_socket,dirt.inputs[1])
    link(nt,st,0,dirt,0);dirt.inputs[2].default_value=(1.-amt,1.-amt*1.01,1.-amt*1.06,1.)
    link(nt,dirt,0,p,'Base Color')
    ao=nod(nt,'AmbientOcclusion');val(ao,'Distance',.651*weather);ao.samples=4;ao.only_local=False
    sh=nod(nt,'MixRGB',blend_type='MULTIPLY');sh.inputs[0].default_value=.45
    link(nt,dirt,0,sh,1);link(nt,ao,'AO',sh,2);link(nt,sh,0,p,'Base Color')
    for j,node in enumerate([tc,v,n,xyz,sub,spout,st,dirt,ao,sh]):node.location=(-2022+270*(j%5),-970-753*(j//5))
    return mt

def cladding(m):
    t={}
    t['L']=aged(scan('米白外墙板','e4e5e2','concrete_wall_009',4.56,.592,1.608,(.277,.534),.0021,.071,.045))
    t['S']=aged(scan('花岗石基座','adafac','concrete_floor_02',3.881,.788,1.924,(.241,.449),.0045),.851,.67)
    t['LC']=[aged(scan('石材  ·  色号 %s'%k,color,'concrete_wall_009',3.424+k*.34,.638,1.659,(.31,.627),.0026),1.632,.627) for k,color in enumerate(['d8d9d8','d5d9d7','dddcd6','dedfd9','d9dad3'])]
    # The real school's brick infill is much darker than its stone reveals. One real-world course is 72 mm.
    t['B']=aged(scan('红褐清水砖','733b38','brick_wall_11',(3.542,3.543,3.891),.935,3.337,(.402,.666),.00443,.027,.021),1.93,.458)
    t['R']=scan('深灰屋面','575960','concrete_tile_facade',2.47,.43,1.23,(.291,.57),.004,.164)
    t['D']=band(shade('铝方通  ·  铁灰','272829',.417,.489,.173),.298,.536,12.611,.00051)
    t['gl']=[band(shade('教学楼玻璃  ·  '+str(i),cl,.159,.754,.437),.06,.19,1.723,.0026)for i,cl in enumerate(['22303c','1b252c','395061','4a575f','273c4b','646768'])]
    for mt in [t['B'],t['R'],t['L'],t['D']]+t['gl']:fogmat(mt,'bec9d2',1281,.862)
    return t
def stonework(m):
    for ma in list(b.data.materials):
        name=ma.name
        if name.startswith('磨光石板'):
            project(ma,'concrete_floor_worn_02',6.227,.84,2.63,(.229,.642),.00426)
            mtval(ma,'Coat Weight',.057);mtval(ma,'Coat Roughness',.201)
        if name=='花岗岩':
            project(ma,'brushed_concrete',4.29,.767,2.082,(.141,.544),.00236)
        if name=='柏油':project(ma,'asphalt_03',3.831,.722,1.349,(.25,.629),.0052)
        if name=='大道拼花':project(ma,'concrete_floor_02',2.969,.77,1.569,(.276,.729),.00163)
    split('15  ·  尺度细节  │  门扇、伸缩缝与排水系统')
    g=Build();metal=m['steel'];stone=m['pave'];silver=m['chrome'];coal=m['grim']
    channel(g,0,-4.656,57.06,.01,metal,m['iron'])
    white=shade('灰白反光漆','d1ccc6',.31,.21)
    red=shade('伸缩门间隔反光带','932121',.338,.16)
    sunshade=shade('岗亭竖向百叶','534b46',.35,.359)
    steel=shade('轮缘与主机','71777a',.247,.798)
    plate=shade('外来访客导引','23345a',.305,.127)
    stone2=scan('浅色护角','d6dbdf','concrete_wall_009',4.385,.27,1.117,(.27,.478),.00177,.061)
    for sd in [-1,1]:
        # Stone returns either side of the main opening and short granite stairs
        x=sd*12.44
        for k in range(4):
            xx=x+sd*(1.331-.858*k)
            g.box(xx,-2.883,.524,.011,.092,.986,coal)
        for t in [-1,1]:
            for j in range(5):
                g.box(x+t*2.402,-2.27+j*1.13,.524,.072,.02,1.051,coal)
            for j in range(3):
                g.box(x+t*2.415,-.712+j*.601,9.176,.073,.487,3.091,sunshade)
                g.box(x+t*2.463,-.712+j*.601,9.176,.019,.409,2.984,m['ink'])
        for j in range(21):
            x0=sd*(.975+j*.234)
            g.box(x0,.04,.734,.065,.33,1.406,metal)
            g.box(x0,-.13,1.438,.111,.168,.077,steel)
            g.box(x0,-.141,.161,.079,.108,.102,steel)
            for z in (.178,.389,.961):
                g.box(x0,-.144,z,.146,.047,.073,red if j%3!=0 else white)
            g.rod((x0,-.152,.079),(x0,-.197,.079),.075,m['seal'],10)
            g.rod((x0,-.198,.079),(x0,-.21,.079),.039,steel,10)
            for d in (-1,1):
                g.beam((x0-d*.095,-.042,.168),(x0+d*.095,-.042,1.404),.025,.038,steel)
        g.box(3.449*sd,.079,1.477,5.19,.356,.073,metal)
        g.box(3.449*sd,-.136,.918,5.083,.071,.048,metal)
        g.box(3.449*sd,-.147,.197,5.094,.067,.049,metal)
        g.box(sd*.798,.0,.823,.309,.603,1.621,coal)
        g.box(sd*.79,-.309,.774,.252,.051,1.396,steel)
        g.box(sd*.79,-.347,1.248,.211,.025,.21,m['mask'])
        g.box(sd*.79,-.374,1.271,.148,.017,.044,m['back'])
        for zz in [.18,.311,1.485]:g.box(sd*.798,-.362,zz,.317,.041,.06,white)
        for j in range(4):
            xx=sd*(15.34+j*1.977)
            g.box(xx,-2.31,1.203,.361,.661,2.402,steel)
            g.box(xx,-2.641,1.301,.244,.065,.397,sunshade)
            g.box(xx,-2.696,1.393,.141,.042,.11,m['display'])
        for k in [0]:
            g.box(sd*22.648,-2.111,1.709,.761,.091,1.026,metal)
            g.box(sd*22.648,-2.192,1.706,.715,.086,.978,plate)
        sign('访客通道',(sd*22.648,-2.239,1.878),.546,.119,m['shell'])
        sign('VISITORS',(sd*22.648,-2.241,1.723),.455,.057,m['shell'],'arialbd.ttf')
        for k in range(2):g.box(sd*22.646,-2.241,1.418+k*.096,.548,.016,.024,white)
        # Inspection hatches, coping strip and light fixtures
        for k in [-1,1]:
            xx=sd*12.44+k*1.762
            g.box(xx,-2.794,.429,.551,.055,.494,steel)
            g.box(xx,-2.867,.429,.527,.036,.467,stone2)
            for a in [-1,1]:
                for b1 in [-1,1]:g.rod((xx+a*.194,-2.886,.432+b1*.181),(xx+a*.194,-2.891,.432+b1*.181),.011,m['hub'],7)
    g.bake('校园门卫室、闸机与拉闸',bevel=.003,segments=1)
def build(m):
    style=opt('day','rain')
    if style=='rain':
        sky('industrial_sunset_02_puresky',-134,.684,.427,.336,None,1.187,.051)
        sun(-30,19,2.12,'ffe7ca',10.81)
    elif style=='mist':
        sky('industrial_sunset_02_puresky',-152,.569,.311,.431,None,1.141,.114)
        sun(-39.,21.2,2.186,'ffe4c8',8.293)
    elif style=='shower':
        sky('industrial_sunset_02_puresky',-139,.557,.249,.428,None,1.151,.176)
        sun(-28,17.3,2.247,'ffedcf',8.43)
    elif style=='dew':
        sky('industrial_sunset_02_puresky',-173,.482,.315,.573,'bacedc',1.267,.071)
        sun(-56,23.,3.243,'ffddb0',6.741)
    elif style=='silver':
        sky('kloofendal_overcast_puresky',-139,.72,.856,.193,'d3e1ec',1.12,.085)
        sun(-14.,21.,2.497,'ffe8c6',7.166)
    elif style=='cloud':
        sky('kloofendal_overcast_puresky',-137,.668,.966,.231,None,1.251)
        sun(171,18,1.749,'fff0de',10.763)
    elif style=='clear':
        sky('kloofendal_overcast_puresky',21,.963,1.489,.35,None,1.058)
    elif style=='late':
        sky('qwantani_late_afternoon_puresky',20,.524,1.293,.301,None,1.212)
    else:
        sky('industrial_sunset_02_puresky',-151,.484,.702,.556,None,1.235)
        sun(-169,18,2.151,'ffe2c4',10.73)
    t=cladding(m)
    hills(-.126,'8da6b9',1097,.741,[(624.,56),(854,83),(1137,97),(1626,188)],.665,250)
    tree=woods('b4c9cd',1154,.812)
    gate(m,t);faculty(m,t);land(m,t,tree)
    pedestrians(m)
    trimstone=trim(m);hedges(trimstone);ground(m);finish_background(m)
    stonework(m)
    from commons import forecourt
    forecourt(m,t)
    if opt('flora','green')=='green':
        from axistrees import lindens
        lindens(m)
    from campus_roof import trim as metal_roof
    metal_roof(m,t)
    def drone(t):
        p=(28.674-16.411*t,-30.973-4.448*t,1.425+7.816*t+.12*sin(pi*t))
        q=(1.412-1.268*t,-.421+.954*t,7.274-.581*t)
        return p,q,29.81+1.311*t,(V(p)-V((.87,-2.38,8.8))).length
    if opt('lift','standard')=='high':
        def drone(t):
            p=(26.55-20.8*t,-28.841-5.672*t-.824*sin(pi*t),1.831+18.086*t*(.66+.34*t))
            q=(1.372-1.029*t,1.41+4.7*t*t,7.221+1.69*t*t)
            return p,q,28.196+1.726*t,(V(p)-V((.81,-2.11,8.853))).length,.368-.548*t
    if opt('lift','standard')=='long':
        def drone(t):
            p=(31.53-24.7*t,-32.763-6.243*t-.618*sin(pi*t),1.267+15.753*t*(.59+.41*t))
            q=(1.793-1.47*t,1.1+2.641*t*t,7.252+.394*t*t)
            return p,q,30.471+1.62*t,(V(p)-V((.96,-2.034,8.65))).length,.231-.4*t
    if opt('lift','standard')=='pass':
        def drone(t):
            zt=.353*t+.647*(t*t*(3.-2.*t))
            s=1.123*t-.123*t*t
            p=(28.244-23.439*s,-30.816-6.533*s-.732*sin(pi*s),1.671+17.754*zt*(.644+.356*zt))
            q=(1.521-.734*s,.711+4.26*zt*zt,7.295+2.154*zt*zt)
            return p,q,29.23+1.337*s,(V(p)-V((.76,-2.281,8.65))).length+1.643*zt,.244-.413*s
    def axial(t):
        p=(4.11-4.6*t,-69.5+17.76*t,30.83+3.811*t)
        q=(0.,63.9+43.03*t,3.19)
        return p,q,31.43+3.774*t,129.
    # The high angle is included for editors, the street-side take remains active by default.
    alt=camera(axial,fstop=7.1,shutter=.48);alt.name='备用机位  │  校门至图书馆中轴'
    main=camera(drone,fstop=6.165,shutter=.51);main.name='主机位  │  莫干山校区正门'
    scene.camera=alt if opt('cam','classic')=='axial' else main
