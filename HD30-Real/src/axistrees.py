from real import *
from crown import secondary
from commons import cycle
def lindens(m):
    put=secondary('aec1c5',1501,.789,1.087)
    rng=random.Random(11382);u=rng.uniform
    support=scan('行道树木桩','867156','tree_small_02',1.523,.437,1.357,(.56,.742),.00231)
    wrap=shade('护树带','878374',.681,.023)
    ties=shade('固定带扎线','496245',.68)
    g=Build()
    # Replace broad, low-branched forms along the central axis by narrow upright trees like the campus planting.
    for o in list(scene.objects):
        if o.name.split('.')[0]!='林带':continue
        x,y,z=o.location
        if abs(x)<10 or abs(x)>73.:continue
        if y<0. and x>0 and abs(y)>24:continue
        axis=abs(x)<21 and 21.<y<230.
        fore=abs(x)<64 and abs(x)>21 and 24.<y<31.
        close=(abs(abs(x)-31.8)<.92 and y<7.1 and y> -24.)
        if axis or (fore and u(0,1)<.834) or (close and u(0,1)<.54):
            loc=(x,y,z)
            b.data.objects.remove(o,do_unlink=True)
            wd=u(.365,.594) if axis else u(.447,.957)
            h=u(7.673,10.844) if axis else u(6.23,10.2)
            put(x,y,z-.074,h,wd)
            if y<85:
                # Use the lower stem's measured lean to position the four posts.
                for i in range(4):
                    a=pi*.5*i+pi/4
                    c,s=cos(a),sin(a)
                    g.rod((x+c*.837,y+s*.82,z-.11),(x+c*.127,y+s*.131,z+1.671),.035,support,8,.031)
                    g.rod((x+c*.167,y+s*.171,z+1.581),(x+c*.138,y+s*.139,z+1.649),.038,ties,8)
                for z1 in (.862,1.313,1.528):
                    g.rod((x,y,z+z1),(x,y,z+z1+.081),.146,wrap,11)
        if axis and y<73. and abs(x)>14.1:
            for j in range(4):put(x+u(-1,1),y+u(-1,1),-.25,u(.56,1.56),u(.836,1.362),rng.choice([1,2]))
        if x<-29 and y<4. and y>-7.:put(x,y,z,u(2.774,4.776),u(.851,1.121),rng.choice([1,2]))
    g.bake('行道树四脚支架与护树带')
    split('29  ·  地被和绿篱')
    for sd in [-1,1]:
        for j in range(50):
            x=sd*u(31.42,36.827);y=u(-12.824,10.484)
            put(x,y,-.212,u(1.283,2.954),u(.81,1.38),rng.choice([1,2]))
        for j in range(52):
            x=sd*u(26.34,73.83);y=u(25.48,29.99)
            put(x,y,-.315,u(.83,1.917),u(.99,1.63),rng.choice([1,1,2]))
    g=Build()
    # Thin water marks run down the sides of the unpainted granite entry thresholds.
    for sd in (-1,1):
        u0=sd*14.31
        for y in (-3.118,-3.169):
            g.box(u0,y,.002,.578,.011,.008,m['iron'])
        for i in range(8):
            x=sd*10.44+sd*.514*i
            g.box(x,-3.05,.014,.105,.093,.011,m['hub'])
            g.rod((x,-3.05,.021),(x,-3.05,.024),.021,m['grim'],7)
    g.bake('门柱底脚')
    rider(m)

def rider(m,start=-10.86,y=10.667,v=3.671):
    split('32  ·  横穿校园的自行车')
    root=empty('骑行的学生')
    s=(Z-A)/25
    anim(root,lambda t:dict(location=(start+s*t*v,y+.277*sin(t*2.81),-.041),rotation_euler=(.022*sin(t*5.),0,.056*cos(t*2.81))))
    saddle=shade('坐垫包皮','312923',.563,.016)
    tyre=shade('细纹轮胎橡胶','171a1c',.682)
    paint=shade('单车漆 · 暗红','91332c',.293,.286,.47)
    alloy=shade('轮圈漆','a5ada8',.312,.632)
    g=Build()
    cycle(g,m,paint,alloy,saddle,tyre,True)
    g.bake('车架',root)
    for x in (-.514,.514):
        g=Build()
        for i in range(24):
            a=i*pi/12
            g.rod((0,(-1)**i*.042,0),(.28*cos(a),0,.28*sin(a)),.0022,alloy,4)
        g.box(.228,-.022,0,.035,.035,.054,m['mark'])
        o=g.bake('轮辐与反光块',root,location=(x,0,.33))
        anim(o,lambda t:dict(rotation_euler=(0,v*t*s/.33,0)),range(A-1,Z+2))
    # Crank cadence is geared to the rear wheel speed. Inverse kinematics keeps both shoes on the pedals.
    crank=empty('五通与曲柄',root,(0,0,.271))
    g=Build()
    for k in (-1,1):
        g.rod((0,k*.092,0),(.151*k,k*.092,0),.013,alloy)
        g.rod((.151*k,k*.084,0),(.151*k,k*.141,0),.014,m['grim'])
    g.bake('曲柄组',crank)
    def angle(t):return t*s*v/(.33*2.156)-2.31
    anim(crank,lambda t:dict(rotation_euler=(0,angle(t),0)))
    cotton=band(shade('薄外套','d4dad3',.711),.57,.821,139,.00047)
    navy=shade('休闲裤','273244',.598)
    pocket=shade('书包','365576',.574)
    skin=shade('肤色','cd9174',.563)
    hair=shade('发与眉','271f1c',.66)
    shoe=shade('运动鞋','d9d1b7',.663)
    back=shade('书包背带','21283b',.64)
    g=Build()
    ball(g,(-.188,0,1.016),(.146,.166,.121),navy,14,9)
    g.bake('坐姿',root)
    for k in (-1,1):
        hip=V((-.173,.102*k,1.011))
        def solve(t):
            a=angle(t)
            p=V((k*.151*cos(a),k*.119,.271-.151*k*sin(a)))
            ankle=p+V((-.072,0,.094))
            f=ankle-hip;length=f.length
            perp=V((-f.z,.0,f.x)).normalized()
            knee=(ankle+hip)*.5+perp*sqrt(max(.017,.443*.443-(length*.5)**2))
            return p,ankle,knee
        for j in (0,1):
            g=Build()
            g.rod((0,0,.014),(0,0,-.433),.094 if not j else .071,navy,12,.071 if not j else .047)
            ball(g,(0,0,-.418),.069 if not j else .048,navy)
            q=g.bake('大腿'if not j else '小腿',root)
            def position(t):
                p,ankle,knee=solve(t)
                a,z=(knee,ankle) if j else (hip,knee)
                return dict(location=a,rotation_euler=(z-a).to_track_quat('-Z','Y').to_euler(),scale=(1,1,(z-a).length/.433))
            anim(q,position,range(A-1,Z+2))
        g=Build()
        g.box(0,0,0,.078,.097,.024,tyre)
        ball(g,(-.018,0,.052),(.131,.049,.044),shoe)
        ball(g,(-.071,0,.079),(.055,.054,.054),shoe)
        q=g.bake('鞋与踏板',root)
        anim(q,lambda t:dict(location=solve(t)[0],rotation_euler=(0,.136*sin(angle(t))*k,0)),range(A-1,Z+2))
    g=Build()
    def ring(x,z,w,d):
        return [(x+d*cos(j*pi/8),w*sin(j*pi/8),z)for j in range(16)]
    q=[(-.193,1.023,.179,.137),(-.163,1.061,.174,.147),(-.159,1.083,.168,.131),(-.12,1.141,.169,.14),(-.077,1.279,.183,.122),(-.025,1.384,.21,.123),(-.021,1.411,.184,.111),(-.008,1.437,.088,.082)]
    for a,z in zip(q,q[1:]):g.join(ring(*a),ring(*z),cotton,True,True)
    g.rod((0,0,1.38),(.047,0,1.539),.067,skin,10)
    if opt('life','')=='take2':
        from wardrobe import head
        index=len(g.verts)
        head(g,m,hair,skin,11,True)
        tr=M.Rotation(.091,3,'Y')@M.Rotation(-pi/2-.078,3,'Z')
        for i in range(index,len(g.verts)):g.verts[i]=tuple(tr@V(g.verts[i])+V((.043,.003,1.446)))
        g.box(-.386,0,1.283,.012,.031,.061,m['hub'],(0,.284,0))
    else:
        ball(g,(.069,.001,1.566),(.108,.089,.129),skin,20,14)
        ball(g,(.007,.002,1.616),(.114,.101,.124),hair,18,12)
        ball(g,(.06,.002,1.659),(.119,.098,.091),hair,18,12)
        ball(g,(.173,0,1.556),(.021,.018,.031),skin,9,7)
    ball(g,(-.257,0,1.253),(.122,.161,.21),pocket)
    g.box(-.351,0,1.216,.059,.23,.211,pocket,(0,.284,0))
    g.box(-.382,0,1.232,.006,.134,.018,back,(0,.284,0))
    for k in (-1,1):
        if opt('life','')!='take2':
            g.rod((.155,k*.069,1.586),(.099,k*.092,1.595),.006,hair,6)
            ball(g,(.151,k*.062,1.576),.007,hair,9,4)
            ball(g,(.032,k*.084,1.555),(.016,.015,.029),skin)
        g.pipe([(-.234,k*.103,1.38),(-.081,k*.131,1.435),(.043,k*.137,1.379),(.015,k*.148,1.303),(-.123,k*.154,1.113),(-.272,k*.122,1.102)],.023,back)
        elbow=(.066,k*.225,1.211)
        wrist=(.223,k*.222,1.071)
        g.rod((-.028,k*.173,1.381),elbow,.078,cotton,11,.06)
        ball(g,(-.008,k*.175,1.356),.085,cotton)
        ball(g,elbow,.061,cotton)
        g.rod(elbow,wrist,.061,cotton,11,.035)
        g.rod(wrist,(.243,k*.222,1.05),.039,skin)
        ball(g,(.233,k*.222,1.054),(.051,.034,.041),skin)
    q=g.bake('衣着、书包和扶把',root)
    anim(q,lambda t:dict(rotation_euler=(.011*cos(angle(t)),.0041*sin(angle(t)*2),0),location=(0,.0145*cos(angle(t)),.0043*cos(angle(t)*2))))
