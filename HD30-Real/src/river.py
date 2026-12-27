from drive import *
from outdoors import *
from trackwork import cabview
from basin import BankBuild,curve_car,farms
def span(m):
    split('24  ·  A 形双塔   │   230 米主跨')
    # Keep running track, clips and fasteners intact; change the section on the main span.
    piers=[o for o in scene.objects if o.name.startswith('高架箱梁') and -224.<o.location.x+16<224.]
    ref=piers[0].data
    xy=[tuple(v.co)for v in ref.vertices]
    fs=[p for p in ref.polygons if min(xy[v][2]for v in p.vertices)>-3.459]
    me=b.data.meshes.new('斜拉主跨上部')
    me.from_pydata(xy,[],[tuple(p.vertices)for p in fs])
    for mat in ref.materials:me.materials.append(mat)
    me.polygons.foreach_set('material_index',[p.material_index for p in fs])
    me.polygons.foreach_set('use_smooth',[p.use_smooth for p in fs]);me.update()
    for o in piers:o.data=me
    white=material('主塔 │ 哑光氟碳涂层','dce0dc',.459,.053,.061,.0024,1.81)
    gray=material('索鞍','9ba3ab',.337,.47,.07,.0021,3.4)
    cable=material('高密度聚乙烯护套','f8f6f0',.257,.182,.137,.00026)
    black=material('拉索锚具','3e474d',.44,.57,.043,.0014,3.)
    deep=material('伸缩缝与排水管','4c595f',.439,.465,micro=.006)
    lightred=emit('夜航定位灯','ff1111',1.83)
    g=Build()
    cy=-2.36
    # Dual outboard walkways, anchor pockets, drains and fences.
    for s in [-1,1]:
        side=cy+s*6.784
        g.box(0,side,-.749,440,1.23,.736,m['con'])
        g.box(0,side,-1.144,440,1.471,.179,white)
        g.box(0,side,-.251,440,1.052,.249,m['pave'])
        g.box(0,side+s*.652,-.387,440,.17,1.129,white)
        g.box(0,side+s*.741,-.73,440,.053,.121,gray)
        for v in range(8):
            h=-.25+v*.21
            g.rod((-220,side-s*.51,h),(220,side-s*.51,h),.013 if v<6 else .026,gray,7)
        for j in range(-110,110):
            g.box(2*j,side-s*.51,.695,.067,.067,1.628,gray)
            g.box(2*j,side-s*.51,-.108,.212,.142,.085,m['iron'])
        for j in range(-55,55):g.beam((j*4,side,-1.026),(j*4,cy+3.522*s,-3.138),.173,.144,m['bed'])
        for j in range(12):
            v=cy+s*(3.91+.165*j)
            g.box(0,v,-.363,440,.115,.065,deep if j%2 else m['iron'])
    for st in [-1,1]:
        x=st*115
        g.box(x,cy,-15.25,11.8,32.226,3.1,m['bed'])
        g.box(x,cy,-4.811,7.8,25.21,3.661,m['con'])
        g.box(x,cy,31.812,3.743,13.531,2.704,white)
        g.box(x,cy,32.89,4.071,13.531,.246,m['con'])
        g.box(x,cy,32.624,3.821,13.18,.112,gray)
        for sd in (-1,1):
            def cross(z,d,w,y):
                tx=x;ty=cy+sd*y;r=min(w,d)*.27
                return [(tx+q,ty+c,z)for q,c in [(-d+r,-w),(d-r,-w),(d,-w+r),(d,w-r),(d-r,w),(-d+r,w),(-d,w-r),(-d,-w+r)]]
            rows=[(-15.45,4.012,2.69,10.81),(-12.,3.908,2.58,10.81),(-5.83,3.56,2.24,11.353),(-2.645,3.25,2.01,11.384),(1.12,2.997,1.91,10.679),(29.82,2.387,1.691,6.376),(51.33,2.07,1.524,3.247),(57.58,2.02,1.483,2.357),(64.22,2.135,1.457,1.49),(72.06,2.176,1.416,1.46),(74.6,2.063,1.369,1.393)]
            for u,v in zip(rows,rows[1:]):
                g.join(cross(*u),cross(*v),white)
                if u[0]>-2.68:
                    da,db=u[3],v[3]
                    for s0 in (-1,1):g.beam((x+s0*u[1]*.998,cy+sd*(da+.266),u[0]),(x+s0*v[1]*.998,cy+sd*(db+.266),v[0]),.063,.109,m['pave'])
            g.poly(cross(*rows[-1]),white)
            g.box(x,cy+sd*1.356,74.76,3.956,2.81,.254,white)
            g.rod((x,cy+sd*1.57,74.67),(x,cy+sd*1.57,75.296),.092,gray)
            g.rod((x,cy+sd*1.57,75.26),(x,cy+sd*1.57,75.55),.155,lightred)
            for end in (-1,1):
                for k in range(13):
                    # Inner fan reaches midspan and the two shorter fans stop at the expansion joint.
                    h=47.54+2.048*k
                    reach=16.78+((110.2 if end!=st else 99.74)-16.78)*k/12.
                    top=V((x+end*1.825,cy+sd*max(1.44,10.84-h*.148),h))
                    anchor=V((x+end*reach,cy+sd*6.932,-.213))
                    n=(top-anchor).normalized()
                    g.rod(anchor,top,.105,cable,12)
                    g.rod(anchor,anchor+n*1.348,.219,black,14,.186)
                    g.rod(anchor+n*.24,anchor+n*1.176,.253,gray,14,.229)
                    g.rod(anchor+n*.914,anchor+n*2.791,.179,cable,12,.113)
                    g.rod(top-n*1.186,top,.153,m['steel'],11,.211)
                    g.box(anchor.x,anchor.y,-.215,1.018,1.312,.787,white)
        g.box(x,cy,69.05,4.122,2.118,10.9,white)
        for j in range(12):
            g.box(x+2.082,cy,65.643+j*.476,.087,.853,.114,gray)
    for x in [-219.68,219.68]:
        g.box(x,cy,-9.4,3.765,6.345,12.31,m['con'])
    g.bake('主桥与斜拉索',bevel=.022,segments=1)
def barge(z,xx,yy):
    split('51  ·  溪上货船')
    hull=material('货船钢板','303d42',.314,.314,.052,.067,1.8)
    mark=material('船舷氧化红','944635',.56,micro=.036,noise=1.2)
    house=material('船楼','e3ded2',.47)
    glass=material('驾驶舱窗','234356',.18,.62)
    o=empty('内河货船')
    g=Build()
    for row,z1,r,h in [(0,-1.73,3.53,19.7),(1,.5,4.92,21.9),(2,1.77,5.26,22.76),(3,2.015,5.33,22.81)]:
        d=[(-r,-h+2,z1),(-r+.47,-h,z1),(.79*r,-h,z1),(r,-h+2,z1),(r,h-6,z1),(r*.8,h-1,z1),(0,h,z1),(-r*.81,h-1,z1),(-r,h-5,z1)]
        if row:g.join(prev,d,mark if row!=2 else hull)
        prev=d
    g.poly(d,hull)
    g.box(0,.3,2.136,8.53,25.844,.32,mark)
    for j in range(24):
        g.box(0,-11+j,2.323,8.612,.121,.257,hull)
    for k in (-1,1):g.box(k*4.207,.34,2.77,.36,26.105,.825,mark)
    g.box(0,-16.342,3.58,8.896,5.684,3.15,house)
    g.box(0,-16.321,5.194,9.382,6.134,.343,hull)
    g.box(0,-15.284,6.323,7.057,4.202,2.223,house)
    g.box(0,-15.284,6.661,7.189,4.223,1.045,glass)
    g.box(0,-15.284,7.553,7.68,4.56,.249,house)
    g.rod((0,-15.34,7.57),(0,-15.34,10.22),.081,hull)
    for k in (-1,1):
        for j in range(9):g.rod((k*5.148,-18+4.2*j,1.66),(k*5.363,-18+4.2*j,1.66),.61,hull,11)
    g.bake('船身及驾驶楼',o)
    filmcurve(o,'location',[(A,(xx,yy,z)),(Z,(xx,yy+5.8,z))])
    o.rotation_euler.z=.045
def shore(m):
    z=-14.14
    u=rnd.uniform
    water('东苕溪',z,2300,'5a6a4f',True,1.243,1.18,.127,(-23,16),1.215,128 if K=='tiaoxi' else 0)
    hills(-15,hz='b6cbd1',depth=1584,strength=.954,levels=[(1550,48),(1990,94),(2280,132),(2839,146)])
    tree=woods()
    split('50  ·  两岸与沿堤路')
    grass=material('河滩草坡','627432',.73,.0,.013,.025,.65)
    rampfield(grass,[(.277,'40552c'),(.513,'6a793c'),(.67,'969045')],.207,(.224,.61,.14))
    green=[material('沿岸农田 %d'%i,k,.782,micro=.045,noise=.282,fog=1520)for i,k in enumerate(['b4a342','607933','8c993f','b8a24c','ad9e43','b3a662'])]
    pave=material('沿线道路','535251',.697,noise=3.14)
    wall=material('护岸块石','8b8981',.61,.012,.062,.026,1.84)
    fogmat(grass,'9db5bc',1202,.73)
    g=BankBuild()
    for sign,margin in [(-1,-69),(1,9)]:
        w0=margin+sign*896
        g.box(w0,0,z-1.843,1792,2843,5.62,grass)
        g.box(margin+1.088*sign,0,z+.663,3.128,2176,2.055,wall)
        g.box(margin+sign*3.641,0,z+1.981,7.77,2133,.283,m['pave'])
        g.box(margin+sign*5.61,0,z+1.813,6.334,2105,.524,grass)
        g.box(margin+sign*11.,0,z+1.832,6.,2072,.412,m['bed'])
        for j in range(-53,54):
            y=j*10
            g.box(margin+sign*.178,y,z+1.23,.367,.437,2.031,m['con'])
            g.rod((margin+sign*.178,y-5,z+2.665),(margin+sign*.178,y+5,z+2.665),.037,m['iron'])
            g.rod((margin+sign*.178,y,z+1.789),(margin+sign*.178,y,z+2.674),.045,m['steel'])
        for j in range(-74,73):
            if -2<j<2:continue
            tree(margin+sign*u(4.21,7.12),j*7.+u(-1.55,1.55),z+1.22,u(5.74,11.651),u(.89,1.28),abs(j)<21)
        if sign==1:
            g.box(42,0,z+1.18,20.85,2100,.34,pave)
            for xx in [32.317,41.82,42.19,51.812]:g.box(xx,0,z+1.365,.147,2100,.026,m['shell'])
            for i in range(-91,90):
                for xx in [36.865,47.065]:g.box(xx,6.166*i,z+1.358,.132,2.533,.028,m['shell'])
                if i%5==0:
                    g.rod((41.997,6.166*i,z+1.31),(41.997,6.166*i,z+9.54),.083,m['steel'],8,.053)
                    g.box(42,6.166*i,z+9.55,2.555,.127,.104,m['steel'])
        for i in range(19):
            tx=margin+sign*((57 if sign==1 else 16)+19.+40*i)
            y=-853.
            while y<482:
                height=u(37.,91.)
                g.box(tx,y+height*.5,z+1.114,38.829,height-1.37,.148,rnd.choice(green))
                if rnd.random()<.164 and abs(tx)>126:
                    g.box(tx,y+height*.5,z+1.193,38.48,height-1.72,.079,material('鱼塘'+str(i),'4b7279',.152,.677,fog=1024))
                if rnd.random()<.451 and abs(tx)<533:
                    for k in range(7):
                        tree(tx+u(-18.,18.),y+u(-1,2),z+1.,u(3.7,10.32),u(.941,1.29))
                y+=height
    g.bake('大堤 │ 双侧护栏与捷径')
    # Zhejiang white-walled farmhouses arranged around the villages.
    house=fogmat(material('粉墙','e2dfd6',.56),'b8ceea',1790)
    roof=fogmat(material('灰瓦','43464d',.512),'b8ceea',1690)
    dark=material('窗沿','31373a',.32,.37)
    g=BankBuild()
    for a,y0 in [(-221,-245),(-374,-78),(206,-291),(184,-404),(176,136),(-339,149),(335,-156),(-241,-403)]:
        for j in range(25):
            x=a+18*(j%6)+u(-1.51,1.07);y=y0+17*(j//6)+u(-1.9,1.97)
            if rnd.random()<.232:continue
            h=rnd.choice([6.4,9.31,9.58,11.7]);w=u(10.1,13.05)
            x+=u(-2.8,2.8);y+=u(-3,3)
            g.box(x,y,z+1.1+h*.5,w,9.53,h,house)
            for sd in (-1,1):
                g.box(x,y+sd*2.67,z+h+1.923,w+1.242,5.731,.417,roof,M.Rotation(-sd*.28,3,'X'))
                for k in range(round(h/3)):
                    for i in [-1,0,1]:g.box(x+w*i*.337,y+sd*4.774,z+2.783+k*2.925,2.15,.071,1.517,dark)
                    g.box(x+sd*(w/2+.04),y,z+2.503+k*2.925,.12,2.052,1.38,dark)
            tree(x+w*.6,y+4.6,z+1.,u(4.,8.78))
    g.bake('聚落与远岸')
    barge(z,-30.11,40.71)
    # Break up the individual flat fields along the valley.
    for i in range(1360):
        x=u(-482,395);y=u(-484,84)
        if -74<x<17 or 26<x<54:continue
        if abs(y)<8:continue
        if x>0 and x<120 and y>-86:continue
        if i<380:y=-u(265,317)
        if i>840:y=-u(46,203)
        H=6.78+5.26*abs(cos(y*.015+x*.061))+u(-1.18,7.5)
        tree(x,y,z+.34,H,u(.79,1.416),abs(x)<175 and abs(y)<136)
    for x0 in (-74.,18.36,25.8,55.63,60.,-128.,-145.):
        for k in range(166):
            y0=-660.+k*5.081
            if abs(y0)<9:continue
            tree(x0+u(-2.3,2.3),y0+u(-1.47,1.42),z+.97,u(4.322,12.38),u(.847,1.88),abs(y0)<95.)
    g=BankBuild()
    g.box(-28,-392,z+6.92,238,11.276,1.743,m['con'])
    for x in [-76,-35,6,47,94]:
        g.box(x,-392,z+2.,2.142,8.282,9.374,m['con'])
    for i in [-1,1]:g.box(-28,-392+5.486*i,z+7.732,238,.21,.74,m['pave'])
    g.bake('下游公路桥')
    from roads import carlib
    park=carlib(m)
    for j,x0 in enumerate([34.59,39.31,44.76,49.54]):
        for i in range(-6,4):
            curve_car(park,x0,i*52+u(-18.,18.),z+1.361,0 if j<2 else pi,rnd.choice([0,0,1,3,4,4,5,6]),18.645+j*1.14)
def build(m):
    from waterside import weather,details
    weather(m)
    tr=train(m,32 if K=='windshield' else -37.5,29.5)
    rails(m);span(m);shore(m);details(m);farms(m)
    if K=='windshield':
        cabview(m,tr,'bridge')
    elif opt('lens','river')=='glide':
        def broad(t):
            p=(7.231-49.5*t,244.4-6.13*t,88.83-18.811*t)
            q=(.982-8.46*t,1.846,16.61-.46*t)
            return p,q,30.12+.39*t,(V(q)-V(p)).length,-.171+.327*t
        camera(broad,fstop=6.413,shutter=.461)
    elif opt('lens','river')=='track':
        def wide(t):
            p=(-85.-30.*t,221.-14.6*t,78.88-14.03*t)
            q=(-17.-14.*t,.54,18.-3.4*t)
            return p,q,26.2+.64*t,(V(p)-V(q)).length,-.42+.433*t
        camera(wide,fstop=5.8,shutter=.45)
    elif opt('lens','river')=='river':
        def photo(t):
            p=(-42.-42.6*t,244.57-15.81*t,86.35-15.97*t)
            q=(4.167-18.43*t,2.71,19.72-4.51*t)
            return p,q,27.81+.54*t,(V(q)-V(p)).length,-.393+.416*t
        camera(photo,fstop=6.42,shutter=.45)
    elif opt('lens','crossing')=='crossing':
        # A loose oblique view includes the near A-tower, the train and the bow wave.
        def crossing(t):
            p=(-87.21-35.49*t,203.22-42.56*t,56.731-11.27*t)
            q=(-8.13-25.853*t,.01,14.941-5.132*t)
            return p,q,29.719+1.351*t,(V(q)-V(p)).length,-1.16+.856*t
        camera(crossing,fstop=5.93,shutter=.451)
    elif opt('lens','crossing')=='span':
        camera(lambda t:((-72.-40*t,275.-36*t,93.2-14.*t),(5.12-17.*t,-.26,18.3-3.3*t),29.21+1.61*t),None,5.613,shutter=.433)
    else:
        camera(lambda t:((-119.-25*t,156.-54*t,40.23-21.37*t),(-7.-35*t,-.83,9.75-5.1*t),31.52+1.56*t),None,5.6,shutter=.423)
    scene.cycles.samples=32
