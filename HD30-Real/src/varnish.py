from real import *
from cab import shape,fx,ey,wall,screen
def waves(mt,base=(.09,.16),s=(3.8,2.4,.91),warp=.0023,micro=.000042,flecks=0):
    nt=mt.node_tree;p=nt.nodes['Principled BSDF']
    tc=nod(nt,'TexCoord')
    mp=nod(nt,'VectorMath',operation='MULTIPLY');link(nt,tc,'Object',mp,0)
    mp.inputs[1].default_value=s
    broad=nod(nt,'TexNoise');link(nt,mp,0,broad,0);val(broad,'Scale',1.13);val(broad,'Detail',2.84);val(broad,'Roughness',.545)
    varnish=nod(nt,'TexNoise');link(nt,tc,'Object',varnish,0);val(varnish,'Scale',227);val(varnish,'Detail',2.9);val(varnish,'Roughness',.515)
    slope=nod(nt,'Bump');val(slope,'Distance',warp);val(slope,'Strength',.44);link(nt,broad,0,slope,'Height')
    fine=nod(nt,'Bump');val(fine,'Distance',micro);val(fine,'Strength',.185);link(nt,varnish,0,fine,'Height')
    link(nt,slope,'Normal',fine,'Normal');link(nt,fine,'Normal',p,'Normal');link(nt,slope,'Normal',p,'Coat Normal')
    f=nod(nt,'MixRGB',blend_type='MIX');f.inputs[0].default_value=.48
    link(nt,broad,0,f,1);link(nt,varnish,0,f,2)
    r=nod(nt,'MapRange');val(r,'From Min',.217);val(r,'From Max',.766)
    val(r,'To Min',base[0]);val(r,'To Max',base[1]);link(nt,f,0,r,0);link(nt,r,0,p,'Roughness')
    co=nod(nt,'Math',operation='MULTIPLY');link(nt,r,0,co,0);co.inputs[1].default_value=.594;link(nt,co,0,p,'Coat Roughness')
    if flecks:
        c=nod(nt,'MixRGB',blend_type='ADD')
        c.inputs[0].default_value=flecks;link(nt,varnish,0,c,2)
        if p.inputs['Base Color'].is_linked:nt.links.new(p.inputs['Base Color'].links[0].from_socket,c.inputs[1])
        else:c.inputs[1].default_value=p.inputs['Base Color'].default_value
        link(nt,c,0,p,'Base Color')
        c.location=(-470,439)
    for i,n in enumerate([tc,mp,broad,varnish,slope,fine,f,r,co]):n.location=(-2234+318*(i%5),-1170-630*(i//5))
def bodywork(m,roots):
    # Car paint response under oblique light. A broad waviness is independent of tiny orange-peel breakup.
    for key,lo,hi,warp,micro,flake in [
        ('front',.017,.053,.00168,.000041,0),('wglass',.018,.056,.00224,.000032,0),
        ('mask',.075,.194,.00381,.000067,.007),
        ('ink',.044,.163,.00417,.000082,.0026),
        ('metal',.113,.352,.00186,.000093,.041),
        ('shell',.108,.308,.00223,.000127,.014),
        ('strip',.094,.217,.0019,.000064,0),('mark',.116,.238,.00186,.000058,0)]:
        waves(m[key],(lo,hi),(3.1,1.98,1.22),warp,micro,flake)
    for key,weight in [('ink',.677),('mask',.677),('shell',.382),('metal',.524),('strip',.449),('mark',.549)]:
        mtval(m[key],'Coat Weight',weight)
    # Clear grey-green laminated panes. Each pane carries a different stretch of real surroundings.
    for key,fac,tint in [('front',.295,'b1c9c8'),('wglass',.32,'9fc6c5')]:
        nt=m[key].node_tree
        adj=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
        adj.inputs[2].default_value=fac;adj.inputs[1].default_value=.99-fac
        tr=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
        tr.inputs[0].default_value=col(tint)
    mtval(m['mask'],'Metallic',.28)
    mtval(m['ink'],'Metallic',.24)
    mtval(m['metal'],'Metallic',.553)
    mtval(m['led'],'Emission Strength',4.18 if K in ['arrival','head']else 1.94)
    mtval(m['hot'],'Emission Strength',13.06 if K in ['arrival','head']else 9.93)
    mtval(m['read'],'Emission Strength',7.11 if K in ['arrival','head']else 2.84)
    if K in ('eyes','windshield'):return
    blue=shade('车徽  ·  湖水蓝','367ca1',.21,.31)
    green=shade('车徽  ·  莫干青','699352',.23,.31)
    ring=shade('前灯烟灰色遮罩','242831',.192,.46)
    tex=shade('车号白色','eeeede',.297,.19,.33)
    split('13  ·  驾驶端铭牌、车钩软管与侧门')
    if K in ['hero','arrival','platform','head']:
        light('驾驶室灯组',(1.27,.29,3.377),8.43 if K=='hero' else 4.51,'e1f2ff',1.248,(2.26,.3,2.356),.291,parent=roots[0],gloss=.2)
        light('仪表照明',(1.312,.173,2.44),3.02 if K=='hero' else .87,'a7d9ff',.794,(1.864,.251,3.087),.213,parent=roots[0],gloss=.113)
    for root in [roots[0],roots[-1]]:
        g=Build()
        for sd in (-1,1):
            # Small metal strips, fastenings and gaskets inset into the escape door and side fairings.
            for i in range(7):
                z=.626+i*.037
                g.box(.436,sd*.925,z,.265,.287,.027,m['iron'])
                g.box(.303,sd*.925,z+.008,.027,.28,.011,m['hub'])
            for j in range(2):
                x=.141+.062*j
                g.pipe([(x,.264*sd,.849),(x-.124,.389*sd,.791),(x-.153,.517*sd,.608),(x-.036,.59*sd,.443),(x+.126,.627*sd,.429),(x+.22,.69*sd,.681)],.013,m['grim'],9)
            # Bolted, insulated jumper next to the coupler.
            for p in [.518,.582]:
                g.rod((.374,sd*p,.737),(.426,sd*p,.749),.026,m['wire'],10)
            g.rod((.814,sd*.196,.59),(.542,sd*.167,.586),.059,m['steel'],14)
            g.rod((.493,sd*.17,.58),(.464,sd*.17,.584),.068,m['grim'],14)
            for z in (1.19,1.42,2.05,3.226):
                for x in (1.907,2.59):
                    g.rod(wall(x,z,sd,.029),wall(x,z,sd,.036),.0068,m['steel'],9)
            for x in [2.902,3.036]:
                g.rod(wall(x,1.08,sd,.003),wall(x,1.08,sd,.007),.006,m['hub'])
            # recessed service door latch and emergency markings
            g.box(2.565,sd*1.496,1.917,.063,.021,.163,m['iron'],(-sd*.056,0,0))
            g.box(2.563,sd*1.504,1.907,.04,.019,.094,m['seal'])
            g.rod((2.576,sd*1.524,1.929),(2.576,sd*1.524,2.047),.009,m['chrome'],12)
            for i in range(4):g.rod(wall(2.677,2.279+i*.011,sd,.019),wall(2.743,2.279+i*.011,sd,.019),.0016,tex,5)
            for j in range(9):
                u=pi*2*j/9
                y=.767*sd+.118*cos(u);z=1.575+.118*sin(u)
                x=fx(1.575)+.051*.767**2-.055
                g.rod((x,y,z),(x-.008,y,z),.0043,m['hub'],8)
            g.rod((.001,.767*sd,1.575),(-.009,.767*sd,1.575),.134,ring,40)
            g.pipe([wall(x,z,sd,.026)for x,z in [(2.766,1.14),(2.78,1.61),(2.78,1.875),(2.77,3.267)]],.0028,m['grim'])
        # Centre emblem follows the plane of the tilted windshield.
        for j in range(4):
            outline=[]
            for i in range(27):
                k=i/26;yy=.135+(k-.5)*.198
                zz=1.749-.013*j+.007*sin(2*pi*k+j*.655)
                outline.append(shape(yy,zz,.046))
            g.pipe(outline,.00691,blue if j<2 else green)
        for j in range(18):
            y=.046+.0115*j
            g.rod(shape(y,1.75,.046),shape(y,1.764+.019*sin(pi*j/17),.046),.0044,m['iron'])
        logo=sign('DEQING 德清',shape(.133,1.67,.046),.24,.025,tex,'msyhbd.ttc',face='left',th=.0028,par=root)
        logo.rotation_euler.x=1.288
        g.bake('反光字、镀铬锁扣和防护套',root)
        if K in ('hero','arrival','platform','head'):
            wetting(m,root)
def wetting(m,root):
    # Small 3D droplets and partly drained glass. A wiped area remains clear in front of the driver.
    rr=random.Random(214)
    bead=shade('雨水珠  ·  高光','9fbbc5',.097,.71,.21)
    g=Build()
    for j in range(710):
        sd=rr.choice([1,-1]);y=rr.uniform(.068,.866) if sd==1 else rr.uniform(-.786,-.215)
        z=rr.uniform(2.276,3.151)
        if sd==1 and .14<y<.787 and z<3.096 and rr.random()<.94:continue
        x=fx(z)+.051*y*y-.006
        x-=.051*((y-.049)*(.881-y)if sd==1 else (y+.797)*(-.203-y))
        r=rr.uniform(.00046,.0026)
        ball(g,(x,y,z),(r*.62,r,r*rr.uniform(1.08,2.5)),bead,5,3)
    g.bake('残雨  ·  雨刮外缘',root)
