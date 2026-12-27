from railcore import *
def bogie(m):
    g=Build()
    for side in [-1,1]:
        y=side*1.010
        g.box(0,y,.614,2.514,.215,.208,m['iron'])
        for x in [-1.25,1.25]:
            g.rod((x,y-.154,.422),(x,y+.154,.422),.155,m['grim'],18)
            g.rod((x,y+side*.154,.422),(x,y+side*.183,.422),.112,m['hub'],16)
            for j in range(6):
                a=x+.077*cos(j*pi/3);z=.422+.077*sin(j*pi/3)
                g.rod((a,y+side*.17,z),(a,y+side*.194,z),.011,m['chrome'],6)
            for k in [-1,1]:
                q=x+.205*k
                g.box(q,y,.499,.129,.193,.07,m['iron'])
                for j in range(4):
                    z=.547+j*.046;g.rod((q,y,z),(q,y,z+.027),.094,m['seal'],11)
            g.box(x,y,.774,.769,.235,.133,m['iron'])
            g.rod((x*.61,y,.808),(x*.49,y+.082*side,.385),.048,m['seal'])
            g.rod((x*.61,y,.808),(x*.55,y+.05*side,.56),.064,m['hub'])
            g.rod((x*.717,y+.173*side,.517),(x*.207,y+.173*side,.414),.036,m['iron'])
            g.rod((x*.717,y+.173*side,.517),(x*.383,y+.173*side,.456),.046,m['grim'])
        for j in range(3):g.rod((0,y,.656+j*.067),(0,y,.709+j*.067),.249,m['seal'],15)
        g.box(.116,y+.207*side,.55,.453,.097,.173,m['grim'])
        g.pipe([(-1.26,y+side*.154,.514),(-.917,y+side*.262,.29),(-.53,y+side*.236,.305),(.373,y+side*.251,.51),(1.35,y+side*.203,.331),(1.61,y,.646)],.017,m['void'])
    g.box(0,0,.631,1.65,1.734,.411,m['grim'])
    for x in [-1.247,1.247]:
        g.rod((x,-.98,.421),(x,.98,.421),.096,m['iron'],10)
        g.rod((x,-.54,.421),(x,.1,.421),.258,m['grim'],14)
    chassis=g.bake('转向架原型',bevel=.006,linkall=False,segments=1)
    t=Build()
    for i in [-1,1]:
        y=i*.748
        for r,y0,y1,a in [(.407,-.069,.069,'iron'),(.421,-.057,.077,'rail'),(.444,-.075,-.052,'iron'),(.361,.07,.088,'grim'),(.312,.088,.095,'iron'),(.21,.095,.101,'grim')]:
            t.rod((0,y+i*y0,0),(0,y+i*y1,0),r,m[a],32)
    wheels=t.bake('轮对',linkall=False)
    return chassis,wheels
def systems(m,roots):
    rack,axle=bogie(m)
    for n,c in enumerate(roots):
        ctr=12.672 if n in (0,3) else 11.40
        for j,x in enumerate((ctr-7.85,ctr+7.85)):
            instance(rack,'转向架 %d-%d'%(n+1,j+1),(x,0,0),c)
            for u in [-1,1]:
                a=instance(axle,'轮对 %d-%d'%(n+1,j+1),(x+u*1.25,0,.421),c)
                a['轮半径']=.421
        g=Build()
        for q in [-1,1]:
            for a,ln in [(-4.71,1.962),(-2.404,2.43),(0,2.193),(2.42,2.437),(4.593,1.63)]:
                x=ctr+a
                g.box(x,q*.728,.651,ln,1.06,.513,m['grim' if a<0 else 'iron'])
                g.box(x,q*1.262,.645,ln-.043,.042,.382,m['iron'])
                g.box(x,q*1.291,.655,.223,.004,.085,m['hub'])
                g.box(x+ln*.351,q*1.296,.655,.068,.008,.062,m['mark'])
                for t in [-1,1]:
                    g.box(x+ln*.4*t,q*1.289,.663,.021,.023,.453,m['grim'])
            for t in [-1,1]:
                for i in range(2):
                    a=ctr+7.85*t
                    g.pipe([(a-1.981,q*(1.04+.04*i),.77),(a-1.4,q*1.128,.671),(a-1,q*1.34,.595+i*.048),(a+1,q*1.33,.595+i*.048),(a+1.46,q*1.182,.812)],.016,m['seal'],6)
        g.bake('设备 | 变流箱和线束',c,bevel=.008,segments=1)
def bridge(m):
    # two tracks on a precast prestressed concrete viaduct
    g=Build();width=12.52;mid=-2.36
    shape=[(-6.26,-.442),(6.26,-.442),(6.26,-.823),(4.36,-1.188),(3.379,-1.415),(2.991,-3.263),(2.683,-3.436),(-2.683,-3.436),(-2.991,-3.263),(-3.379,-1.415),(-4.36,-1.188),(-6.26,-.823)]
    perim=lambda x:[(x,y+mid,z)for y,z in shape]
    g.join(perim(-15.987),perim(15.987),m['con'])
    g.poly(perim(-15.987),m['bed']);g.poly(perim(15.987),m['bed'])
    for sd in [-1,1]:
        y=mid+sd*5.981
        g.box(0,y,-.147,31.973,.526,.659,m['con']);g.box(0,y,.213,31.973,.56,.094,m['pave'])
        g.box(0,y-sd*.516,-.304,31.97,.556,.323,m['pave'])
        g.box(0,y-sd*.802,-.298,31.995,.072,.135,m['iron'])
        g.box(0,y-sd*.883,-.347,31.995,.042,.096,m['iron'])
        g.box(0,y+sd*.274,.0,31.94,.018,.026,m['pave'])
        g.box(0,y+sd*.29,-.766,31.93,.023,.022,m['bed'])
        for i in range(-7,8):
            g.box(2*i,y+sd*.269,-.149,.011,.005,.640,m['bed'])
        for j in range(32):
            g.box(j-15.5,y-sd*.16,.25,.067,.067,.096,m['iron'])
        g.box(15.87,mid+sd*1.795,-3.691,.97,.804,.46,m['iron'])
    for rail in [0,-4.72]:
        g.box(0,rail,-.361,31.95,2.822,.145,m['bed'])
        for v in [-1,1]:
            y=rail+v*.7515
            g.box(0,y,-.026,32,.068,.052,m['rail']);g.box(0,y,-.092,32,.024,.103,m['brown'])
            g.box(0,y,-.157,32,.13,.028,m['brown'])
            g.box(0,y,-.24,32,.611,.102,m['pave'])
            for j in range(50):
                x=(j-24.5)*.64
                g.box(x,y,-.181,.25,.345,.029,m['grim'])
                for d in [-1,1]:g.box(x,y+d*.095,-.137,.121,.061,.048,m['iron'])
        for j in range(50):
            x=(j-24.5)*.64
            g.box(x,rail,-.254,.233,2.373,.083,m['pave'])
        for t in [-1,1]:
            y=rail+t*1.47
            g.box(0,y,-.382,31.988,.105,.123,m['pave'])
    g.box(0,mid,-.283,31.98,.867,.266,m['bed'])
    for j in range(16):
        g.box(j*2-15,mid,-.122,1.971,.784,.065,m['pave'])
    # safety rail along the far track
    for j in range(32):
        g.box(j-15.5,mid-5.835,.656,.067,.048,.873,m['steel'])
        g.box(j-15.5,mid-5.835,.278,.152,.097,.029,m['iron'])
    for h in (.456,.694,1.092):g.rod((-16,mid-5.835,h),(16,mid-5.835,h),.026,m['steel'],8)
    # pier and elastomeric pad
    def ring(z,l,w):return [(16+a,mid+b,z)for a,b in [(-l,-w+.31),(-l+.31,-w),(l-.31,-w),(l,-w+.31),(l,w-.31),(l-.31,w),(-l+.31,w),(-l,w-.31)]]
    levels=[(-13.16,1.362,1.98),(-6.8,1.14,1.884),(-5.63,1.176,1.907),(-4.262,1.259,2.738),(-3.86,1.254,2.751)]
    for u,v in zip(levels,levels[1:]):g.join(ring(*u),ring(*v),m['con'])
    g.poly(ring(*levels[-1]),m['con'])
    g.box(16,mid,-12.3,3.77,4.26,1.209,m['bed'])
    for sd in [-1,1]:
        g.rod((15.424,mid+sd*2.344,-1.15),(15.424,mid+sd*2.125,-11.96),.056,m['pave'])
    ob=g.bake('标准梁段原型',linkall=False)
    for i in range(-11,24):instance(ob,'高架箱梁 %02d'%i,(32*i,0,0))
def wires(m):
    g=Build()
    for sd in [-1,1]:
        y=3.016 if sd==1 else -7.736
        center=0 if sd==1 else -4.72
        g.box(0,y,.066,.631,.665,.817,m['con'])
        g.box(0,y,.502,.538,.5,.072,m['iron'])
        g.rod((0,y,.54),(0,y,6.816),.127,m['steel'],12,.087)
        for z in [.567,.601,4.74,6.321]:g.rod((0,y,z),(0,y,z+.077),.143,m['hub'],14)
        for x in [-1,1]:
            for k in [-1,1]:g.rod((x*.181,y+k*.173,.52),(x*.181,y+k*.173,.625),.023,m['grim'],6)
        def v(y,z,x=0):return (x,center+y*sd,z)
        pairs=[(v(2.953,4.776),v(.758,6.35)),(v(2.959,6.36),v(-.461,6.36)),(v(1.776,5.609),v(.051,5.141)),(v(1.731,5.616),v(.257,5.6))]
        for i,(a,q)in enumerate(pairs):
            g.rod(a,q,.039 if i<2 else .021,m['steel'],9)
            if i<2:
                a=V(a);vec=(V(q)-a).normalized()
                for u in range(8):
                    p=a+vec*(.273+u*.039)
                    g.rod(p,p+vec*.017,.101,m['insul'],9)
                g.rod(a+vec*.206,a+vec*.628,.059,m['insul'],8)
        g.rod(v(.019,6.389),v(.019,6.203),.025,m['iron'])
        g.rod(v(1.04,6.389),v(1.04,5.41),.008,m['wire'])
        g.box(.101,y,5.922,.027,.421,.204,m['board'])
        for j in range(4):g.box(.119,y+.079*(j-1.5),5.942,.009,.042,.085,m['facet'])
        # actual contact points at same height as both moving collectors
        for u in [-.11,.12]:
            g.rod((0,center+u,5.138),(40,center+u,5.138),.007,m['wire'],6)
            g.rod((0,y+.017,6.701+u),(40,y+.017,6.701+u),.006,m['wire'],6)
        top=lambda x:6.333-.693*4*x*(40-x)/1600
        for j in range(16):
            x=2.5*j
            g.rod((x,center,top(x)),(x+2.5,center,top(x+2.5)),.010,m['wire'],6)
            if j%2==1:g.rod((x,center,5.142),(x,center,top(x)),.0055,m['wire'],5)
    obj=g.bake('接触网原型',linkall=False)
    for i in range(-8,18):instance(obj,'接触网支柱 %02d'%i,(i*40+10,0,0))
