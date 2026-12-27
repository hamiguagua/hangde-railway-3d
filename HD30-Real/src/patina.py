from real import *
from cab import shape,wall,screen,fx
def hardware(m,root):
    split('15  ·  两端车钩、缓冲器与检修标记')
    g=Build()
    # Coupler casting with a machined silver face. The aperture is recessed and the centering horn is hollow.
    flatsteel=scan('自动车钩本体 · 机加工面','d4d2c7','smooth_concrete_floor',.366,.487,1.43,(.213,.465),.00054,.711,.173)
    side=scan('车钩铸造毛坯','a89d8d','concrete_floor_worn_02',.423,.736,1.694,(.34,.643),.00041,.589)
    grooved=band(shade('防爬器 · 磷化钢','383c41',.45,.49),.284,.67,11.33,.000563)
    wetiron=band(shade('润滑脂','443f3c',.251,.46),.135,.405,23.6,.000292)
    red=shade('检修铅封','be543c',.317,.351)
    white=shade('灰白编号','dddeda',.357,.258)
    for sd in (-1,1):
        y=sd*.9
        g.box(.076,y,.813,.213,.267,.221,grooved)
        for j in range(5):
            g.box(-.037,y,.723+.046*j,.054,.243,.021,m['iron'])
            g.box(-.064,y,.723+.046*j,.011,.238,.012,m['hub'])
        g.box(.218,y,1.063,.433,.263,.065,m['grim'])
        for k in (-1,1):
            g.box(.155,y+k*.133,.813,.389,.022,.191,grooved)
            g.box(.098,y+k*.129,.827,.19,.027,.108,grooved)
        y=sd*.452
        p=[(.546,y,.807),(.321,y+.02,.818),(.231,y+.051,.839),(.081,y,.847),(-.033,y*.714,.779),(-.046,y*.628,.776)]
        g.pipe(p,.026,m['void'],11)
        for k in range(4):
            g.rod((.106+k*.012,y+.008,.849),(.114+k*.012,y+.008,.849),.036,side,8)
        g.box(-.155,sd*.239,.734,.118,.041,.091,m['iron'])
        for z in (.686,.768):
            g.rod((-.209,sd*.226,z),(-.241,sd*.226,z),.016,m['steel'],7)
    def cast(x,sc):
        return [(x,u*sc,.746+v*sc)for u,v in [(-.24,-.116),(-.21,-.157),(.171,-.157),(.206,-.12),(.206,.098),(.166,.139),(-.194,.139),(-.24,.103)]]
    g.join(cast(-.301,1.016),cast(-.183,1.168),side)
    g.join(cast(-.301,1.016),cast(-.309,1.),flatsteel)
    g.poly(cast(-.309,1.),flatsteel)
    def tube(y,z,x,r,h,mat,n=44):
        g.rod((x,y,z),(x-h,y,z),r,mat,n)
    tube(-.095,.749,-.309,.116,.009,side);tube(-.095,.749,-.319,.104,.004,wetiron)
    tube(-.095,.749,-.324,.091,.003,m['void'])
    g.box(-.331,-.067,.779,.008,.051,.025,m['grim'])
    for k in range(7):
        a=k*pi*.28571
        tube(-.095+.109*cos(a),.749+.109*sin(a),-.32,.0076,.005,m['iron'],6)
    tube(.095,.746,-.309,.094,.012,side)
    g.rod((-.321,.095,.746),(-.404,.095,.746),.094,flatsteel,36,.061)
    tube(.095,.746,-.404,.055,.003,wetiron)
    tube(.095,.746,-.408,.047,.004,m['void'])
    g.box(-.416,.094,.728,.007,.091,.013,side)
    g.box(-.214,0,.562,.215,.249,.086,side)
    g.box(-.237,0,.509,.124,.288,.052,grooved)
    g.box(-.329,0,.527,.062,.205,.081,grooved)
    for i in range(7):
        y=(i-3)*.028
        tube(y,.537,-.359,.010,.014,m['mark'] if i%3 else side,8)
    for k in (-1,1):
        for zz in (.626,.856):
            tube(.162*k-.018,zz,-.309,.0161,.014,m['iron'],6)
            tube(.162*k-.018,zz,-.323,.009,.007,m['steel'],10)
        g.rod((-.073,.229*k,.742),(-.142,.268*k,.826),.012,m['mark'],9)
        for j in range(3):
            y=k*(.026+.042*j)
            g.box(-.123,y,.911,.094,.031,.022,flatsteel)
        # Pale blue panel on the inside, below the rubber glass seals.
        for y in (k*.111,k*.222):
            g.rod((.583,y,2.218),(.603,y,2.214),.013,m['steel'],12)
        for a in range(4):
            x=1.938+.167*a
            g.box(*wall(x,3.278,k,.013),.021,.01,.005,white)
    g.box(1.207,.441,2.315,.244,.997,.073,m['blue'],(0,-.061,0))
    g.box(1.072,.462,2.333,.153,.725,.015,m['board'],(0,-.151,.086))
    g.rod((1.169,.144,2.367),(1.168,.449,2.369),.0053,m['blue'])
    # Small fasteners on the escape panel and washer jets.
    for y in (-.904,-.063):
        for z in (1.182,1.494,2.082,3.267,3.374):
            g.rod(shape(y,z,.017),shape(y,z,.026),.0065,m['iron'],8)
    for y in [-.865,-.135,.857]:
        g.rod(shape(y,2.185,.013),shape(y,2.185,.046),.017,m['seal'],10)
        g.rod(shape(y,2.185,.046),shape(y,2.185,.056),.01,m['iron'],10)
    for i in range(3):
        g.rod(shape(-.924,1.49+.02*i,.013),shape(-.924,1.49+.02*i,.022),.0051,white,7)
    g.bake('自动车钩铸件与双侧防爬器',root,bevel=.0021,segments=1)

def smears(mt,amount,distance=3.,hue='8e8677'):
    nt=mt.node_tree;pl=nt.nodes['Principled BSDF']
    co=nod(nt,'TexCoord');mp=nod(nt,'VectorMath',operation='MULTIPLY')
    mp.inputs[1].default_value=(4.19,5.86,.857)
    link(nt,co,'Object',mp,0);a=nod(nt,'TexNoise');link(nt,mp,0,a,0)
    val(a,'Scale',distance);val(a,'Detail',6.341);val(a,'Roughness',.693)
    r=nod(nt,'MapRange');val(r,'From Min',.458);val(r,'From Max',.764)
    val(r,'To Max',amount);link(nt,a,0,r,0)
    colv=nod(nt,'MixRGB')
    if pl.inputs['Base Color'].is_linked:nt.links.new(pl.inputs['Base Color'].links[0].from_socket,colv.inputs[1])
    else:colv.inputs[1].default_value=pl.inputs['Base Color'].default_value
    colv.inputs[2].default_value=col(hue)
    link(nt,r,0,colv,0); link(nt,colv,0,pl,'Base Color')
    for i,n in enumerate([co,mp,a,r,colv]):n.location=(-2130+339*i,2479)
def finish(m,roots):
    for k in [0,3]:hardware(m,roots[k])
    for k,fac,hue in [('ink',.084,'48484a'),('mask',.075,'565a60'),('shell',.121,'827967'),('strip',.064,'8f7a45'),('metal',.096,'7c7063')]:
        smears(m[k],fac,4.913,hue)
    # Restrained dirt-streaks on the paint, yellow film and gloss of adjacent dark panels.
    if K=='hero':
        mtval(m['ink'],'Coat Weight',.494)
        mtval(m['metal'],'Coat Weight',.364)
        mtval(m['mask'],'Coat Weight',.587)
        mtval(m['front'],'Base Color',col('a4b3bd'))
        mtval(m['read'],'Emission Strength',2.127)
        mtval(m['led'],'Emission Strength',3.41)
        mtval(m['hot'],'Emission Strength',18.6)
    if K=='head':
        mtval(m['hot'],'Emission Strength',21.45)
        mtval(m['read'],'Emission Strength',4.336)
        mtval(m['led'],'Emission Strength',6.81)
