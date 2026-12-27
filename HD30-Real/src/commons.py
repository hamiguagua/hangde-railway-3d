from real import *
from people import pedestrians
def wetground(mt,amount=.31,factor=1.):
    # Break up broad specular highlights with coherent shallow puddle edges.
    nt=mt.node_tree;p=nt.nodes['Principled BSDF']
    texco=nod(nt,'TexCoord')
    scale=nod(nt,'VectorMath',operation='MULTIPLY')
    scale.inputs[1].default_value=(.79,1.341,.856);link(nt,texco,'Object',scale,0)
    n=nod(nt,'TexNoise');val(n,'Scale',.543*factor);val(n,'Detail',6.612);val(n,'Roughness',.679);val(n,'Distortion',.214)
    link(nt,scale,0,n,0)
    ramp=nod(nt,'MapRange');val(ramp,'From Min',.423);val(ramp,'From Max',.611);val(ramp,'To Min',0.02);val(ramp,'To Max',amount);link(nt,n,0,ramp,0)
    link(nt,ramp,0,p,'Coat Weight')
    rough=nod(nt,'MapRange');val(rough,'From Min',.497);val(rough,'From Max',.591);val(rough,'To Min',.242);val(rough,'To Max',.039);link(nt,n,0,rough,0)
    link(nt,rough,0,p,'Coat Roughness')
    if p.inputs['Base Color'].is_linked:
        sh=nod(nt,'MixRGB',blend_type='MULTIPLY');link(nt,ramp,0,sh,0)
        nt.links.new(p.inputs['Base Color'].links[0].from_socket,sh.inputs[1])
        sh.inputs[2].default_value=(.516,.529,.537,1)
        link(nt,sh,0,p,'Base Color')
        sh.location=(-522,1661)
    for i,node in enumerate([texco,scale,n,ramp,rough]):node.location=(-2582+321*i,1547)
    return mt

def cycle(g,m,paint,alloy,saddle,tyre,riding=False):
    # A commuter step-through bicycle including the cables, hub bearings, chain and a slatted basket.
    for j,x in enumerate([-.514,.514]):
        for radius,w,mm in [(.307,.023,tyre),(.285,.014,alloy),(.28,.005,m['iron'])]:
            q=[(x+radius*cos(k*pi/20),0,.33+radius*sin(k*pi/20)) for k in range(41)]
            g.pipe(q,w,mm,6)
        for i in range(0 if riding else 24):
            a=i*pi/12
            g.rod((x,(-1)**i*.041,.33),(x+.28*cos(a),0,.33+.28*sin(a)),.0027,alloy,4)
        g.rod((x,-.066,.33),(x,.066,.33),.04,alloy,10)
        for k in [-1,1]:
            g.rod((x,k*.057,.33),((-.162 if j==0 else .384),k*.016,.719),.015 if j==0 else .021,paint,7)
            if j==0:g.rod((x,k*.051,.33),(-.006,k*.019,.281),.014,paint)
        q=[(x+.347*cos(k*pi/19),0,.33+.347*sin(k*pi/19))for k in range(2 if j else 3,17 if j else 19)]
        for a,b0 in zip(q[:-1],q[1:]):
            g.beam(a,b0,.049,.011,alloy)
    g.rod((-.195,0,.865),(-.008,0,.274),.023,paint)
    g.rod((.433,0,.565),(.301,0,1.035),.025,paint)
    g.rod((.391,0,.671),(-.009,0,.283),.028,paint)
    g.rod((.352,0,.816),(-.091,0,.518),.019,paint)
    g.pipe([(.216,-.29,1.051),(.251,-.165,1.067),(.302,-.077,1.012),(.302,.077,1.012),(.251,.165,1.067),(.216,.29,1.051)],.018,alloy)
    g.pipe([(.242,-.15,1.065),(.383,-.164,.852),(.411,-.072,.708),(.468,0,.568)],.005,tyre,5)
    ball(g,(-.191,0,.908),(.143,.084,.041),saddle)
    g.rod((0,-.069,.271),(0,-.043,.271),.097,alloy,14)
    for k in [-1,1]:
        g.rod((.0,-.077,.271+.095*k),(-.514,-.076,.331+.056*k),.007,tyre)
        if not riding:
            g.rod((0,.09*k,.271),(.107*k,.09*k,.271+.094*k),.012,alloy)
            g.box(.107*k,.114*k,.271+.094*k,.047,.088,.021,tyre)
    for z in [.771,.821,.944]:
        for k in [-1,1]:
            g.box(.557+.139*k,0.,z,.011,.323,.012,saddle)
            g.box(.557,.161*k,z,.277,.011,.012,saddle)
    for i in range(7):
        for k in [-1,1]:
            g.box(.557+.139*k,.052*(i-3),.854,.006,.006,.182,saddle)
            g.box(.557+.043*(i-3),.161*k,.854,.006,.006,.182,saddle)
    if not riding:g.rod((-.194,-.05,.32),(-.186,-.246,0),.012,m['hub'])

def forecourt(m,t):
    split('16  ·  门厅、通行设备和雨后地面')
    for mt in list(b.data.materials):
        if mt.name.startswith('磨光石板') or mt.name in ('花岗岩','花岗石基座'):wetground(mt,.621)
    warm=shade('象牙白铝板','efece2',.383,.143)
    bronze=band(shade('门厅金属格栅','403136',.48,.411),.271,.518,13.12,.001)
    alloy=shade('窗框','909293',.282,.673)
    membrane=shade('窗框嵌条','17191d',.448,.161)
    red=shade('红色铭牌','891816',.312,.318)
    slate=shade('值班室灯带背板','333943',.357,.191)
    glass=glazing('收发室玻璃','5b6b73',.496,.046,'99b6b9',.00184)
    paper=shade('门岗告示','eee7da',.792)
    lightband=emit('值班室灯光','ffe3b2',3.7)
    concrete=scan('迎宾厅花岗石','cbd0cd','granite_wall',3.994,.464,1.537,(.27,.658),.00221)
    signs=shade('校内导牌蓝','1d4167',.374,.192)
    g=Build()
    for sd in (-1,1):
        x=8.845*sd
        # The stone pilaster frames a set-back security desk facing the drive.
        g.box(x,.983,2.536,2.204,.163,5.048,t['B'])
        g.box(x,.226,.531,2.126,2.331,1.022,bronze)
        g.box(x,-.908,.552,2.11,.429,1.048,t['B'])
        g.box(x,-1.093,1.091,2.252,.438,.086,concrete)
        g.box(x,-1.106,2.236,2.096,.012,2.222,glass)
        g.box(x-sd*1.091,-.065,2.236,.014,1.975,2.226,glass)
        for side in [-1,1]:
            g.box(x+side*1.069,-1.104,2.256,.096,.122,2.344,alloy)
            for y in [-.02,.919]:
                g.box(x+side*1.062,y,2.224,.085,.067,2.24,bronze)
        for k in range(4):
            g.box(x+k*.69-1.034,-1.128,2.211,.041,.063,2.219,bronze)
        for z in (1.147,2.64,2.691,3.331):
            g.box(x,-1.118,z,2.18,.084,.042,alloy)
            g.box(x-1.101*sd,-.073,z,.05,2.125,.046,alloy)
        for j in range(8):
            g.box(x,-1.073,3.274-j*.064,2.122,.11,.028,warm,(.284,0,0))
        g.box(x,.104,3.738,2.277,2.428,.774,bronze)
        g.box(x,-1.212,3.442,2.33,.51,.092,alloy)
        for j in range(17):g.box(x+.128*(j-8),-1.137,3.768,.049,.061,.631,membrane)
        g.box(x,-1.179,3.747,1.43,.044,.383,slate)
        sign('门卫值班室',(x,-1.218,3.773),.872,.156,warm,th=.003,bevel=.001)
        g.box(x,.094,4.236,2.234,2.134,.276,bronze)
        g.box(x,.099,4.397,2.319,2.221,.074,alloy)
        g.box(x,.09,4.474,2.414,2.461,.103,concrete)
        for j in range(4):
            g.box(x,-.991,4.152+j*.055,2.196,.079,.022,membrane)
        g.box(x,-.949,4.541,2.447,.132,.029,alloy)
        for j in (-1,1):g.box(x+j*1.194,.048,4.551,.032,2.05,.087,bronze)
        g.box(x,.536,4.819,1.107,.754,.531,slate)
        for j in range(8):g.box(x,.149,4.626+j*.055,.956,.03,.032,membrane)
        g.rod((x+sd*.883,-1.136,4.37),(x+sd*.883,-1.136,6.314),.02,bronze)
        g.box(x-sd*.097,1.288,5.224,2.228,.194,2.231,t['B'])
        g.box(x,-.054,3.284,1.622,.143,.069,lightband)
        g.box(x-sd*.47,-1.136,1.642,.417,.022,.564,paper)
        for j in range(7):g.box(x-sd*.47,-1.153,1.829-j*.058,.311,.013,.032 if j==0 else .014,red if j==0 else slate)
        g.box(x+.155,-.554,1.34,.514,.093,.356,membrane)
        g.box(x+.155,-.554,1.117,.047,.091,.192,alloy)
        for j in range(5):g.box(x-.786+j*.3,.671,1.74,.252,.298,rnd.uniform(.321,.552),rnd.choice([red,warm,slate]))
        # A slim access kiosk, reader and traffic warning tape.
        x=sd*7.368
        g.box(x,-.775,.094,.386,.355,.18,concrete)
        g.box(x,-.775,.926,.263,.238,1.563,alloy)
        g.box(x,-.796,1.556,.309,.316,.51,membrane)
        g.box(x,-.956,1.536,.244,.025,.254,signs)
        g.box(x,-.973,1.766,.255,.028,.019,m['back'])
        g.box(x,-.969,1.387,.113,.034,.023,warm)
        g.box(x,-.895,1.11,.181,.024,.113,red)
        for xx in (x+.098,x-.098):g.rod((xx,-.947,1.716),(xx,-.983,1.716),.019,glass,10)
        g.box(sd*14.941,-.929,6.432,.105,1.048,5.934,bronze)
        for j in range(4):g.box(sd*14.998,-1.296+j*.276,6.432,.071,.038,5.792,alloy)
        for a in range(2):
            xx=sd*(11.12+a*2.61)
            g.rod((xx,-2.874,1.491),(xx,-2.888,1.491),.039,alloy,12)
        for a in range(7):
            g.box(sd*(1.09+a*.813),-.471,.003,.498,.038,.004,warm)
    g.bake('校园收发室与通行设备',bevel=.0031,segments=1)
    split('17  ·  停放的自行车')
    saddle=shade('坐垫','292429',.563,.016)
    tyre=shade('细纹轮胎','16171a',.682)
    for i,color in enumerate(('485771','e6d0a2','283132','39675f','8d4652','4e93b5')):
        paint=shade('单车漆 '+str(i),color,.219,.382,.416)
        g=Build();cycle(g,m,paint,alloy,saddle,tyre)
        proto=g.bake('校门口的自行车',linkall=False)
        for j in [-1,1]:
            x=j*([24.97,23.91,21.82,16.04,15.161,17.17][i]+rnd.uniform(-.129,.075))
            y=-4.997+rnd.uniform(-.264,.096) if i<3 else -5.437+rnd.uniform(-.75,-.25)
            if i>3 and j>0:continue
            instance(proto,'自行车',(x,y,.009),rot=1.117+rnd.uniform(-.296,.389))
    weeds(m)
    pedestrians(m,[(-4.37,4.02,1,2),(2.28,7.23,-1,1),(-16.69,7.07,-.432,2),(13.38,4.01,1,1),(-10.811,6.044,-1.741,1),(5.27,4.351,-1.246,2)],floor=-.04)


def weeds(m):
    split('18  ·  墙脚植物、香樟落叶和角落石屑')
    rn=random.Random(3857);u=rn.uniform
    leaf=[shade('路缘草 '+str(i),c,.589,.005)for i,c in enumerate(('798736','374617','435524','233618','9b944c','6f882b','627332'))]
    fall=[shade('落叶 '+str(i),c,.637,.003)for i,c in enumerate(('a16821','765636','68572e','482f15','b98539','6a702b'))]
    g=Build()
    for sd in [-1,1]:
        for x0,y0,wide in [(14.612,-2.989,.641),(11.921,-2.956,.183),(13.342,-2.991,.24),(10.498,-2.992,.177),(22.934,-3.217,.557),(15.926,-3.33,.258),(26.99,-4.32,.651)]:
            for j in range(round(24*wide)):
                x=x0*sd+u(-wide,wide);y=y0+u(-.144,.038)
                h=u(.081,.313)*(1 if wide<.3 else 1.518)
                o=V((x,y,.004))
                for k in range(13):
                    a=u(0.,6.28);b0=u(.24,.99);c=cos(a);s=sin(a)
                    v=V((-s,c,0));d=V((c,s,0))*h*b0
                    mid=o+d*.42+V((0,0,h*u(.47,.794)));tip=o+d+V((0,0,h*u(.68,1.233)))
                    w=u(.007,.032)
                    mat=rn.choice(leaf);g.poly([o,mid+v*w,tip,mid-v*w],mat)
            for i in range(32):
                x=sd*x0+u(-.854,.854);y=y0+u(-.537,.182)
                ball(g,(x,y,.002),(u(.003,.019),u(.003,.014),u(.002,.008)),rn.choice(fall),5,3)
    for i in range(276):
        x=u(-30,30);y=u(-21.,-2.27)
        if abs(x)<11.64 and rn.random()<.733:continue
        a=u(0.,6.28);v=V((cos(a),sin(a),0));d=V((-v.y,v.x,0));c=V((x,y,.0061))
        t=u(.028,.076);w=t*u(.341,.614)
        mid=c+V((0,0,u(.002,.016)));tip=c+v*t
        mt=rn.choice(fall+leaf)
        for s in [-1,1]:
            g.poly([c-v*t*.851,c+d*w*s,tip,mid],mt)
            g.rod(c-v*t*.887,c-v*t*1.305,.0016,mt,4)
    g.bake('墙缝和路缘的小植被')

