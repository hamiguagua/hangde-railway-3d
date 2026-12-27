from cinema import *
def pit(m,a=-25,z=25):
    split('21  ·  轨道 │ 无砟道床')
    g=Build()
    pitch=.625;length=10
    dark=material('地面油污','313738',.529,.18,.018,.015,4.76)
    g.box(0,0,-.63,length,4.78,.616,m['bed'])
    g.box(0,0,-.295,length,.31,.104,dark)
    g.box(0,0,-.218,length,.284,.063,m['iron'])
    for k in [-1,1]:
        y=.7515*k
        g.box(0,y,-.028,length,.069,.056,m['rail'])
        g.box(0,y,-.004,length,.048,.012,m['chrome'])
        g.box(0,y,-.102,length,.026,.099,m['brown'])
        g.box(0,y,-.16,length,.134,.025,m['brown'])
        g.box(0,y,-.273,length,.632,.137,m['pave'])
        g.box(0,1.48*k,-.17,length,.17,.356,m['con'])
        g.box(0,1.28*k,-.313,length,.213,.048,dark)
        g.rod((-5,1.387*k,-.118),(5,1.387*k,-.118),.036,m['wire'])
        for i in range(16):
            x=pitch*(i-7.5)
            g.box(x,y,-.192,.238,.367,.031,m['grim'])
            g.box(x,y,-.17,.174,.294,.022,m['seal'])
            g.box(x,y,-.241,.252,1.047,.076,m['pave'])
            for j in (-1,1):
                py=y+.121*j
                g.rod((x,py,-.193),(x,py,-.113),.026,m['iron'],6)
                g.pipe([(x-.077,py,-.143),(x-.031,py,-.098),(x,py-.049*j,-.147),(x+.053,py-.049*j,-.147),(x+.084,py,-.125)],.013,m['brown'],5)
        for i in range(4):g.box(2.50*i-4,1.386*k,-.089,.088,.107,.035,m['hub'])
    ob=g.bake('扣件与排水沟',linkall=False)
    for i in range(a,z+1):instance(ob,'道床',(10*i,0,0))
def shell(m,start,end):
    split('22  ·  混凝土盾构环  │  管片与嵌缝')
    mu=rnd.uniform
    shades=[material('预制管片 '+str(i),clr,.673,.047,0,.0067,2.43)for i,clr in enumerate(['83807a','97928e','797972','898b89','858484'])]
    joint=material('管片止水缝','343638',.732)
    def pt(x,ang,r=3.073):return(x,cos(ang)*r,2.33+sin(ang)*r)
    g=Build()
    for k in range(4):
        x0=1.48*k
        for j in range(8):
            a=(j-.5+(k%2)*.34)*pi/4
            angles=[a+.004+(pi/4-.008)*i/12 for i in range(13)]
            mt=rnd.choice(shades)
            g.join([pt(x0+.007,u)for u in angles],[pt(x0+1.472,u)for u in angles],mt,False,True)
            g.join([pt(x0+.007,u,3.096)for u in angles],[pt(x0+.007,u)for u in angles],m['bed'],False)
            for f in [a+.142,a+.638]:
                for xi in (x0+.126,x0+1.353):
                    g.rod(pt(xi,f,3.077),pt(xi,f,3.067),.074,joint,8)
                    g.rod(pt(xi,f,3.068),pt(xi,f,3.054),.029,m['iron'],6)
        g.join([pt(x0,i*pi/48,3.097)for i in range(96)],[pt(x0+1.48,i*pi/48,3.097)for i in range(96)],joint,True,True)
    proto=g.bake('盾构环',linkall=False)
    for i in range(start,end):instance(proto,'管片 │ %03d'%i,(i*5.92,0,0))
    split('23  ·  强弱电与疏散通道')
    safron=material('接地铜线','b26929',.324,.44)
    pipe=material('消防水管','88221e',.37,.28)
    reflect=material('反光带','dbb256',.317,.45,em=.115)
    g=Build()
    for sd in [-1,1]:
        g.box(2.96,2.421*sd,.755,5.92,.87,.132,m['pave'])
        g.box(2.96,1.994*sd,.728,5.92,.049,.226,m['hub'])
        g.box(2.96,2.055*sd,.825,5.92,.107,.006,reflect)
        g.rod((0,2.704*sd,1.756),(5.92,2.704*sd,1.756),.026,m['steel'])
        g.rod((0,2.288*sd,.461),(5.92,2.288*sd,.461),.102,pipe,12)
        g.rod((0,2.284*sd,.461),(.132,2.284*sd,.461),.133,pipe,12)
        for i in range(8):
            y=(2.793+.118*(1-i%2))*sd;z=2.03+i*.041
            g.rod((0,y,z),(5.92,y,z),.026,m['seal']if i!=1 else safron,7)
        for j in range(4):
            z=2.564+.132*j
            g.rod((0,2.848*sd,z),(5.92,2.848*sd,z),.046,m['seal'],9)
            g.rod((0,2.85*sd,z),(.082,2.85*sd,z),.056,m['steel'],9)
        for j in range(4):
            x=.11+1.48*j
            g.box(x,2.985*sd,2.49,.054,.074,1.42,m['steel'])
            for z in (1.995,2.363,2.514,2.646,2.778,2.91):
                g.box(x,2.879*sd,z,.048,.361,.042,m['iron'])
            g.rod((x,2.716*sd,1.756),(x,3.052*sd,1.756),.021,m['hub'])
            g.beam((x,2.087*sd,.673),(x,2.306*sd,.268),.067,.051,m['iron'])
            g.box(x,2.327*sd,.678,.061,.72,.051,m['iron'])
        for j in range(3):
            y=(2.565-.07*j)*sd;h=3.613+.146*j
            g.rod((0,y,h),(5.92,y,h),.024,m['iron'],7)
            g.rod((0,y,h),(.065,y,h),.036,m['hub'],7)
    for k in [-1,1]:
        g.rod((0,k*.112,5.138),(5.92,k*.112,5.138),.008,m['wire'],6)
        g.box(2.96,k*.11,5.194,5.92,.058,.105,m['steel'])
        g.rod((2.96,k*.226,5.261),(2.96,k*.226,5.405),.066,m['insul'],9)
    g.box(2.96,0,5.254,.157,.799,.025,m['iron'])
    arm=g.bake('线缆与接触汇流排',linkall=False)
    for i in range(start,end):instance(arm,'检修通道',(i*5.92,0,0))
def roadlight(m,lo,hi):
    split('24  ·  分区照明  │  应急灯与信号标')
    icy=emit('隧道条形灯','d9efff',17.);tungsten=emit('路侧琥珀灯','ffae53',9.3);warning=emit('示廓灯','70ffb7',9.)
    for i in range(lo,hi):
        x=i*9.868
        g=Build()
        for sd in [-1,1]:
            u=x+(3.26 if sd==1 else 0)
            tall=3.464 if sd==1 else 3.26
            color='c3e4ff'if sd==1 else 'ffd298'
            g.box(u,sd*2.761,tall,2.07,.167,.157,m['hub'])
            g.box(u,sd*2.667,tall,1.974,.062,.095,icy if sd==1 else tungsten)
            g.box(u,sd*2.682,tall-.072,1.982,.134,.025,icy)
            g.box(u,sd*2.583,.958,.563,.093,.241,m['iron'])
            g.box(u,sd*2.521,.968,.497,.042,.159,m['board'])
            for n in [-1,0,1]:
                g.box(u+.114*n,sd*2.482,.974,.059,.033,.087,warning)
            if -100<u<74:
                lamp=light('隧道壁灯',(u,sd*2.604,tall-.05),162 if sd==1 else 85,color,1.96,(u,0,1.428),.152)
                # align rectangular lights with track
            if i%3==1:
                g.box(u-2.56,sd*2.754,2.56,.433,.216,.624,m['steel'])
                g.box(u-2.56,sd*2.637,2.57,.36,.043,.535,m['bed'])
                g.box(u-2.56,sd*2.612,2.619,.295,.013,.053,m['mark'])
        if i%5==0:
            for j in [0,1]:
                y=-2.372;h=1.522+.235*j
                g.rod((x+.11,y,h),(x-.127,y,h),.117,m['seal'],18)
                g.rod((x+.114,y,h),(x+.12,y,h),.088,warning if j else m['void'],16)
            g.rod((x,-2.37,.795),(x,-2.37,1.483),.063,m['iron'])
        g.bake('洞内配电与线灯')
def spots(m,tr):
    for sd in (-1,1):
        obj=light('列车前照灯',(-.122,sd*.771,1.588),1460,'e4f5ff',.065,(-18.,sd*1.76,.348),typ='SPOT',parent=tr)
        obj.data.spot_size=.823;obj.data.spot_blend=.72
        obj=light('泛光雾灯',(-.131,sd*.771,1.577),90,'fcfdff',.128,(-9,sd*1.825,.57),typ='SPOT',parent=tr)
        obj.data.spot_size=1.824;obj.data.spot_blend=.89
    for k,w in [('led',16.),('hot',255.),('read',3.2)]:mtval(m[k],'Emission Strength',w)
def cabview(m,tr,view='eyes'):
    # Driver's eye, a narrow sliver of the real cabin frame and wiper.
    nt=m['front'].node_tree
    gl=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
    gl.inputs[0].default_value=col('e2eded')
    a=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
    a.inputs[2].default_value=.044
    if view=='eyes':
        camera(lambda t:((1.146-.163*t,.542-.039*t,2.676+.018*sin(8.75*t)),(-24,-.326,2.248+.064*sin(7*t)),29.62+2.4*t,16.),tr,5.4,shutter=.44)
    else:
        camera(lambda t:((1.036-.072*t,.554-.015*t,2.685+.008*sin(14*t)),(-24,-.396,3.75+2.1*t),25.1+1.8*t,42),tr,6.3,shutter=.47)
