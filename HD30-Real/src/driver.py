from real import *
def crew(g,m,par=None,observer=False):
    body=g
    if par:g=Build()
    # Seated operator. Local -X is the direction of travel. Cap, face mask and safety vest are individual meshes.
    skin=material('值乘人员  ·  肤色','b0785a',.612,micro=.00018,noise=158)
    hair=material('发色','201c1a',.753)
    navy=material('制服','122842',.72,micro=.00015,noise=226)
    shirt=material('长袖衬衣','9aafbc',.723,noise=7)
    jacket=material('背心  ·  荧光黄','dcd332',.552,.048,.036,noise=71)
    jacket2=material('背心  ·  橘红织带','eb602e',.587,.03,.036,noise=71)
    mask=material('口罩  ·  无纺布','9badb2',.736,noise=98)
    stitch=shade('口罩缝线','d2dbdc',.671)
    if observer:
        jacket,jacket2=jacket2,jacket
        shirt=material('添乘人员  ·  夹克','312c38',.728,noise=16)
        mask=material('添乘人员  ·  防护面罩','546072',.592,noise=59)
        skin=material('添乘人员  ·  肤色','91563d',.65,micro=.00015,noise=155)
    x0,y0=2.012,.475
    def p(x,y,z):return (x0+x,y0+y,z)
    last=None
    for z,a,d,w in [(2.738,-.061,.016,.042),(2.751,-.041,.063,.067),(2.81,-.019,.096,.086),(2.866,-.011,.104,.092),(2.881,-.004,.101,.094),(2.911,-.006,.107,.093),(2.946,.002,.112,.096),(2.984,.016,.098,.088),(3.02,.024,.053,.046)]:
        loop=[p(a+d*cos(i*pi/18),w*sin(i*pi/18),z) for i in range(36)]
        if last:g.join(last,loop,skin,True,True)
        last=loop
    ball(g,p(.057,0,2.921),(.082,.102,.113),hair,20,16)
    ball(g,p(-.115,0,2.859),(.024,.018,.041),skin,16,8)
    g.rod(p(0,0,2.675),p(.011,0,2.837),.062,skin,16)
    if not observer:
        ball(g,p(.003,0,2.972),(.133,.126,.051),navy,24,11)
        ball(g,p(-.122,0,2.931),(.082,.12,.012),m['seal'],24,9)
        g.rod(p(.011,0,2.919),p(.009,0,2.966),.114,navy,24,.127)
        g.rod(p(.012,0,2.927),p(.011,0,2.934),.116,m['grim'],28,.118)
        ball(g,p(-.115,-.004,2.966),(.008,.023,.022),m['hub'],14,7)
        ball(g,p(-.124,-.004,2.967),(.005,.014,.013),m['mark'],14,7)
    else:
        ball(g,p(.002,.0,2.973),(.125,.116,.074),hair,21,12)
        for k in [-1,1]:
            ball(g,p(.031,k*.086,2.916),(.079,.022,.069),hair,19,8)
            ball(g,p(-.047,k*.056,2.96),(.084,.046,.037),hair,17,9)
            q=p(-.115,k*.05,2.877)
            g.pipe([p(-.128,.0,2.887),p(-.126,k*.021,2.89),p(-.123,k*.073,2.89),p(-.113,k*.079,2.866),p(-.124,k*.026,2.863),p(-.126,k*.021,2.89)],.00218,m['grim'],7)
            g.pipe([p(-.121,k*.072,2.887),p(.003,k*.106,2.869)],.0023,m['seal'],7)
    for k in (-1,1):
        s=lambda x,y,z:p(x,k*y,z)
        ball(g,s(-.098,.042,2.879),(.007,.021,.006),hair,10,7)
        g.pipe([s(-.105,.014,2.892),s(-.108,.043,2.897),s(-.093,.067,2.894)],.0043,hair,6)
        ball(g,s(.007,.09,2.839),(.019,.016,.033),skin,10,8)
        g.pipe([s(-.068,.079,2.851),s(.007,.107,2.873),s(.027,.099,2.842),s(-.048,.078,2.783)],.0031,stitch,6)
        last=None
        for z,x,y in [(2.742,-.092,.048),(2.764,-.135,.074),(2.819,-.156,.087),(2.835,-.152,.087),(2.851,-.149,.082),(2.868,-.139,.071)]:
            loop=[s(x+.086*i**1.61/5**1.61,y*i/5,z-.008*i/5) for i in range(6)]
            if last:g.join(last,loop,mask,False,True)
            if z>2.8:g.pipe(loop,.00161,stitch,5)
            last=loop
    if par:
        # Only the head turns. The seated shoulders stay independent of the cab's suspension.
        reed=shade('帽檐缝边','262935',.621)
        for k in (() if observer else (-1,1)):
            g.pipe([p(-.097,k*.111,2.933),p(-.153,k*.094,2.933),p(-.197,k*.047,2.928),p(-.202,.0,2.929)],.0021,reed,6)
            g.pipe([p(-.115,k*.018,2.969),p(-.086,k*.073,2.978),p(-.047,k*.101,2.987),p(.039,k*.088,2.995)],.0019,reed,5)
            g.pipe([p(-.128,.0,2.867),p(-.108,k*.05,2.869),p(-.079,k*.079,2.861)],.00156,stitch,5)
        pivot=V(p(.011,0,2.701))
        head=g.bake('值乘司机  │  头部与防护用品',par,location=pivot)
        head.data.transform(M.Translation(-pivot))
        def pose(t):
            a=ramp((t-.187)/.269)-ramp((t-.538)/.307)
            if observer:
                a=ramp((t-.089)/.215)-ramp((t-.46)/.396)
                return dict(rotation_euler=(.025*sin(2.171*t),-.18+.126*a+.013*sin(7.*t),.447-.258*a+.026*cos(9.47*t)),location=pivot+V((-.023+.018*a,.012,.004*sin(4.321*t))))
            return dict(rotation_euler=(.017*sin(4.89*t+1.3),-.015-.055*a+.006*sin(10.24*t),-.062-.127*a+.019*sin(7.01*t)),location=pivot+V((.004*sin(6.169*t),-.004*a,.005*sin(5.942*t))))
        anim(head,pose)
        g=body
    # Vest, collar, shirt sleeves and hands resting on the console.
    last=None
    for z,x,d,w in [(2.215,.039,.123,.175),(2.424,.028,.14,.194),(2.571,.025,.135,.19),(2.641,.034,.1,.198),(2.693,.033,.091,.137),(2.725,.029,.078,.065)]:
        loop=[p(x+d*cos(i*pi/14),w*sin(i*pi/14),z) for i in range(28)]
        if last:g.join(last,loop,navy if z<2.4 else shirt,True,True)
        last=loop
    g.poly([p(-.039,.034,2.702),p(-.126,.014,2.446),p(-.126,-.021,2.452),p(-.04,-.029,2.709)],navy)
    for k in (-1,1):
        s=lambda x,y,z:p(x,k*y,z)
        ball(g,s(.036,.166,2.609),(.098,.082,.09),shirt,14,9)
        g.rod(s(.024,.178,2.594),s(-.098,.221,2.425),.077,shirt,14,.057)
        g.rod(s(-.098,.221,2.435),s(-.304,.195,2.421),.058,shirt,14,.035)
        ball(g,s(-.109,.217,2.424),.057,shirt,12,8)
        ball(g,s(-.308,.195,2.426),(.066,.042,.027),skin,12,8)
        for j in range(4):
            g.rod(s(-.341,.166+j*.018,2.418),s(-.367,.163+j*.018,2.393),.0095,skin)
        prev=None
        for x,y,z,r in [(-.124,.107,2.355,0),(-.12,.109,2.516,.014),(-.095,.127,2.632,.042),(-.049,.132,2.692,.054),(.038,.141,2.7,.043)]:
            v=[s(x+(i/6)**2*r,y-.048+.018*i,z-.008*(i/6)**2)for i in range(7)]
            if prev:
                for j in range(6):g.quad(prev[j],prev[j+1],v[j+1],v[j],jacket if j in [0,5]else jacket2,True)
            prev=v
        g.poly([s(-.063,.071,2.727),s(-.046,.111,2.688),s(-.123,.054,2.604),s(-.076,.002,2.685)],m['ceiling'])
        g.box(*s(-.121,.11,2.543),.018,.11,.023,m['hub'])

    if par:
        cable=shade('耳挂线与对讲机','202834',.483,.224,.031)
        silver=shade('反光织带','a19c76',.437,.216)
        g.pipe([p(-.122,-.018,2.681),p(-.138,.036,2.563),p(-.132,.077,2.504),p(-.146,.087,2.428)],.0045,cable)
        g.pipe([p(-.057,.052,2.717),p(-.107,.073,2.654),p(-.147,.084,2.612)],.0031,cable)
        g.box(*p(-.148,.093,2.578),.054,.074,.103,cable,(.034,.08,-.072))
        for j in range(5):g.box(*p(-.176,.095,2.559+.0081*j),.006,.058,.0023,m['grim'])
        g.box(*p(-.148,-.053,2.537),.011,.092,.041,navy)
        g.box(*p(-.154,-.053,2.54),.003,.066,.008,silver)
        for j in range(3):ball(g,p(-.139,0,2.56-.059*j),(.003,.006,.006),m['shell'],8,4)
        for k in [-1,1]:
            for i in range(6):
                z=2.44+.048*i;y=k*(.109+.008*max(0,i-3))
                g.box(*p(-.129+.01*max(0,i-3),y,z),.005,.04,.004, silver if i==1 else jacket2,(.054,.038,k*.09))
            g.box(*p(.016,k*.153,2.68),.105,.059,.01,navy,(.121*k,0,.144*k))
            g.box(*p(-.005,k*.171,2.691),.071,.018,.008,silver)
def cabtrim(m,root):
    # Interior surfaces catch light through the door pane and the driver's windscreen.
    split('14  ·  驾驶室遮阳板、仪表台和线束')
    g=Build()
    vinyl=band(shade('控制台哑光纹理','242a2f',.32,.14),.149,.296,62.,.00011)
    shade1=band(shade('遮阳卷帘','3a4146',.667,.083),.334,.466,21.,.00036)
    teal=emit('仪表背光','32a696',1.185)
    amber=emit('蜂鸣器指示灯','ff992c',2.91)
    for j in range(4):
        y=.163+.296*j
        g.box(1.533,y,2.313,.334,.284,.148,vinyl,(0,-.039,0))
        g.box(1.533,y,2.391,.305,.261,.022,m['grim'])
        for i in range(5):g.box(1.557,y+.044*(i-2),2.403,.214,.018,.014,vinyl)
        if j<3:
            g.box(1.418,y,2.421,.143,.298,.143,vinyl,(0,-.341,0))
            g.box(1.493,y,2.461,.072,.19,.048,teal,(0,-.731,0))
    for i in range(5):
        y=-.018+i*.053
        g.rod((1.657,y,2.42),(1.657,y,2.451),.013,vinyl,10)
        g.rod((1.657,y,2.451),(1.657,y,2.459),.011,amber if i==4 else teal,9)
    g.box(1.397,.622,3.211,.042,1.137,.129,shade1)
    g.box(1.384,.622,3.148,.054,1.139,.018,vinyl)
    g.rod((1.436,.072,3.276),(1.436,1.226,3.276),.052,m['grim'],16)
    g.box(2.758,.598,2.498,.153,1.264,1.446,shade1)
    for j in range(17):g.box(2.661,.621,2.052+j*.064,.072,1.126,.041,vinyl)
    g.box(2.552,-.553,2.506,.077,.687,1.332,vinyl)
    g.box(2.496,-.496,2.69,.049,.514,.857,shade1)
    g.box(2.457,-.504,2.69,.054,.473,.811,m['mask'])
    for a in (-1,1):
        yy=-.494+a*.278
        g.box(2.436,yy,2.683,.063,.029,1.321,m['hub'])
    g.bake('驾驶舱附件',root,bevel=.0021,segments=1)
    for o in root.children:
        if o.type=='LIGHT':
            if o.name.startswith('驾驶室灯组'):o.data.energy*=.549
            if o.name.startswith('仪表照明'):o.data.energy*=.694
    nt=m['front'].node_tree
    f=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
    f.inputs[2].default_value=.367 if K=='hero' else .403
    f.inputs[1].default_value=.992-f.inputs[2].default_value
    pl=nt.nodes['Principled BSDF']
    p=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
    p.inputs[0].default_value=col('acb9b8')
    # A faint film of dirt on the exposed side of the front pane.
    texco=nod(nt,'TexCoord')
    n=nod(nt,'TexNoise');link(nt,texco,'Object',n,0);val(n,'Scale',29.63);val(n,'Detail',5.239);val(n,'Roughness',.673)
    q=nod(nt,'MapRange');link(nt,n,0,q,0);val(q,'From Min',.529);val(q,'From Max',.802);val(q,'To Min',0);val(q,'To Max',.54)
    mix=nod(nt,'MixRGB');link(nt,q,0,mix,0);mix.inputs[2].default_value=(.294,.281,.26,1)
    nt.links.new(pl.inputs['Roughness'].links[0].from_socket,mix.inputs[1])
    link(nt,mix,0,pl,'Roughness')
    for i,k in enumerate((texco,n,q,mix)):k.location=(-1783+322*i,1735)

