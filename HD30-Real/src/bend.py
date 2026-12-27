from real import *
from drive import train
from outdoors import woods,hills
from pave import pavers
R=float(opt('turn',570.))
CANT=float(opt('cant','0'))/1503.0
def way(s,y=0.,z=0.):
    return V(((R-y)*sin(s/R),R-(R-y)*cos(s/R),z))
def tracktrain(m):
    tr=train(m,0,19.55)
    tr.animation_data_clear();tr.location=(0,0,0)
    cars=[b.data.objects.get('车厢 %s'%i) for i in range(1,5)]
    joints=[b.data.objects.get('风挡 | 贯通道 %s'%i)for i in range(1,4)]
    def head(t):return 25.45-53.2*t
    for j,car in enumerate(cars):
        baseS=(12.672,35.472,58.272,81.072)[j]
        localS=(12.672,11.4,11.4,12.672)[j]
        def pose(t):
            s=baseS+head(t);y=R*(1-cos(7.85/R))
            th=s/R+(pi if j==3 else 0)
            v=way(s,y)-V((cos(th),sin(th),0))*localS
            return dict(location=v,rotation_euler=(CANT if j==3 else -CANT,0,th))
        anim(car,pose)
        for ob in car.children:
            if '轮半径' in ob or ob.name.startswith('转向架 '):
                q=ob.location[0]-localS
                if '轮半径'in ob:ob.animation_data_clear()
                if '轮半径'in ob:
                    # Separate wheel spin from yaw so it can't cut through the flange on the bend.
                    q0=7.85 if q>0 else -7.85
                    wheel=empty('轮轴 · 转弯角',car,(localS+q0,0,0))
                    wheel.rotation_euler.z=q0/R*(1 if j!=3 else -1)
                    ob.parent=wheel;ob.location.x=q-q0
                    anim(ob,lambda t:dict(rotation_euler=(0,head(t)/.421*(1 if j!=3 else -1),0)))
                else:ob.rotation_euler.z=q/R*(1 if j!=3 else -1)
    for j,conn in enumerate(joints):
        offset=(24.072,46.872,69.672)[j]
        anim(conn,lambda t:dict(location=way(offset+head(t),-.061),rotation_euler=(-CANT,0,(head(t)+offset)/R)))
        conn.scale.x=1.059
    return tr,head
def reshape(g):
    g.verts=[tuple(way(*v))for v in g.verts]
def railbed(m):
    split('22  ·  小半径曲线、走道、钢轨与道床')
    u=rnd.uniform
    tie=scan('雨后的预制枕轨','a19e96','concrete_floor_worn_02',5.,.711,1.64,(.109,.459),.004)
    wet=scan('见水混凝土','8a8178','concrete_floor_02',4.,.711,1.36,(.043,.288),.003,.145,.435)
    rust=scan('轨腹氧化色','85624b','concrete_floor_worn_02',.717,.916,1.355,(.34,.71),.00183,.478)
    steel=band(shade('碾压轨面','b5b4ac',.21,.928),.127,.29,11,.000214)
    braid=scan('走道防滑板','969698','brushed_concrete',.941,.396,1.36,(.066,.344),.00134,.69)
    iron=scan('扣件  ·  铁黑','444341','smooth_concrete_floor',.491,.71,1.42,(.243,.579),.000938,.692)
    bolt=shade('弹条扣件','5e5b54',.315,.664)
    rain=shade('积水','a1a9ae',.086,.372,.57)
    rail=m['steel'];ins=m['iron']
    for i in range(-8,28):
        s=i*10.24+5.12
        g=Build()
        for j in range(4):
            x=s-3.84+j*2.56
            g.box(x,2.36,-1.44,2.568,12.357,2.044,tie)
            for k in (-1,1):
                y=2.36+k*5.835
                g.box(x,y,-.278,2.562,.492,.564,tie)
                g.box(x,y,.016,2.562,.541,.071,braid)
                g.box(x,y-k*.59,-.193,2.562,.663,.289,wet)
                g.box(x,y-k*.587,-.021,2.554,.637,.062,braid)
                g.box(x,y-k*.919,-.04,2.562,.085,.226,iron)
                for t in range(2):
                    u0=x-.64+1.28*t
                    g.box(u0,y,.108,.187,.164,.132,ins)
                    g.box(u0,y,.666,.067,.082,1.151,rail)
                    g.box(u0,y-k*.04,.172,.264,.178,.042,rail)
                    g.box(u0,y,1.184,.106,.099,.114,rail)
                    g.box(u0,y-k*.42,-.095,.081,.917,.115,ins)
                    for t1 in range(4):
                        g.box(u0+.157+t1*.299,y-k*.464,.03,.026,.718,.018,m['hub'])
                for h in [.389,.816,1.216]:g.rod((x-1.286,y,h),(x+1.286,y,h),.027,rail,8)
                g.rod((x-1.28,y-k*1.108,-.157),(x+1.28,y-k*1.108,-.157),.047,m['void'],6)
                g.rod((x-1.28,y-k*1.253,-.167),(x+1.28,y-k*1.253,-.167),.032,ins,6)
            g.box(x,2.36,-.306,2.548,.727,.22,wet)
            g.box(x,2.36,-.191,2.538,.676,.023,braid)
            for base in [0.,4.72]:
                id0=len(g.verts)
                g.box(x,base,-.331,2.567,3.064,.217,wet)
                g.box(x,base,-.217,2.56,1.786,.028,wet)
                for k in (-1,1):
                    y=base+k*.7515
                    g.box(x,y,-.213,2.565,.528,.081,tie)
                    g.box(x,y,-.151,2.565,.149,.028,rust)
                    g.box(x,y,-.098,2.565,.023,.104,rust)
                    g.box(x,y,-.039,2.565,.067,.049,rust)
                    g.box(x,y,-.008,2.565,.068,.016,steel)
                    g.rod((x-1.285,y-k*.028,-.009),(x+1.285,y-k*.028,-.009),.009,steel,6)
                    g.box(x,base+k*1.504,-.169,2.567,.146,.149,wet)
                    for t in range(4):
                        xx=x-.96+.64*t
                        g.box(xx,y,-.178,.274,.373,.025,ins)
                        for d in (-1,1):
                            yy=y+d*.132
                            g.box(xx,yy,-.133,.141,.096,.051,iron)
                            g.rod((xx,yy,-.134),(xx,yy,-.068),.028,bolt,6)
                            g.rod((xx,yy,-.069),(xx,yy,-.063),.017,m['hub'],8)
                            if -36<s<70:
                                g.pipe([(xx-.095,y+d*.063,-.132),(xx-.085,yy,-.062),(xx-.036,yy+d*.009,-.076),(xx-.013,y+d*.078,-.119),(xx+.04,y+d*.058,-.115),(xx+.075,yy,-.061),(xx+.108,yy,-.129)],.01,bolt,6)
                for t in range(4):
                    xx=x-.96+.64*t
                    g.box(xx,base,-.196,.226,2.362,.066,tie)
                    if u(0,1)<.741:g.box(xx+.32,base+u(-.038,.038),-.202,.407,u(.46,1.17),.007,rain)
                if CANT:
                    # Track slab rises towards the outside of the curve. Keep the bottom tied into the deck.
                    for n in range(id0,len(g.verts)):
                        u0,w0,z0=g.verts[n]
                        w=w0-base
                        if z0<-.421: continue
                        g.verts[n]=(u0,base+w*cos(CANT)+z0*sin(CANT),z0*cos(CANT)-w*sin(CANT))
        if i%3==0:
            g.box(s,2.36,-7.,2.749,3.686,10.461,tie)
            g.box(s,2.36,-2.682,2.766,6.,1.448,tie)
        reshape(g);g.bake('曲线轨道  │  区间 %d'%i)
    split('24  ·  防护栏、计轴与信号设备')
    g=Build()
    black=m['seal'];yel=m['mark']
    for x in [-16,34,68,146]:
        g.box(x,2.386,.011,.941,.678,.38,m['grim'])
        g.box(x,2.386,.19,.944,.681,.098,m['iron'])
        g.box(x-.201,2.386,.36,.259,.454,.278,m['mask'])
        for k in [-1,1]:
            g.box(x-.344,2.386+.089*k,.35,.121,.136,.072,yel)
            g.pipe([(x+.11,2.41,.181),(x+.536,2.564,.177),(x+.881,2.605,-.126),(x+1.723,2.51,-.147)],.03,black)
        g.rod((x-.764,2.263,-.16),(x-.764,2.263,.57),.049,m['steel'],10)
        for j in range(3):
            g.rod((x-.764,2.263,.279+j*.11),(x-.764,2.263,.376+j*.11),.054,[m['red'],yel,m['red']][j],9)
    for j in range(22):
        x=7.6*j-50
        u0=u(0,1)
        if u0<.76:continue
        y=2.41
        ht= u(.113,.431)
        g.box(x,y,ht/2-.114,.326,.451,ht,m['steel'])
        g.box(x,y,ht-.112,.345,.494,.034,iron)
        g.box(x-.178,y,ht-.238,.028,.187,.049,black)
        for sy in [-1,1]:g.rod((x,y+.154*sy,-.166),(x,y+.153*sy,-.321),.036,ins,8)
    reshape(g);g.bake('计轴设备及跳线')
def portals(m):
    split('25  ·  门型接触网  │  拉线与绝缘子')
    pipe=scan('热浸镀锌','a5acac','concrete_wall_009',1.212,.496,1.172,(.196,.398),.001066,.643)
    clamp=shade('套管','777d7d',.38,.632)
    cmm=shade('接触网铜线','4b423c',.354,.617)
    wire=m['wire']
    seal=m['grim']
    board=shade('杆号蓝底','175794',.384,.19)
    for j in range(-3,12):
        s=3.21+j*26.88
        g=Build()
        for sd in [-1,1]:
            y=2.36+sd*5.433
            g.box(s,y,.198,.726,.711,.511,m['con'])
            g.box(s,y,.484,.653,.659,.086,seal)
            g.rod((s,y,.45),(s,y,6.694),.117,pipe,16,.084)
            for k in range(10):
                a=pi/2*k/10;d=pi/2*(k+1)/10
                g.rod((s,y-sd*(1.-cos(a))*.676,6.693+.676*sin(a)),(s,y-sd*(1.-cos(d))*.676,6.693+.676*sin(d)),.084,pipe,14)
            for h in [.598,1.113,4.835,6.571]:g.rod((s,y,h),(s,y,h+.074),.127,clamp,16)
            for t in [-1,1]:
                for p in [-1,1]:
                    g.rod((s+t*.204,y+p*.218,.496),(s+t*.204,y+p*.218,.652),.023,seal,6)
            g.box(s-.158,y,4.161,.029,.493,.273,board)
            if -82<s<174:
                sgn=sign('QH45-'+str(20+j),way(s-.178,y,4.161),.429,.131,m['shell'],'arialbd.ttf','left',th=.003)
                sgn.rotation_euler.z+=s/R
            g.box(s-.15,y,4.023,.061,.363,.028,clamp)
            # cantilever and triangular steady arm
            base=2.36+2.36*sd
            m0=base+sd*(-1)**j*.168
            def point(dx,y1,h):return (s+dx,base+y1*sd,h)
            for a1,a2 in [((0,2.963,5.25),(0,-.5,6.425)),((0,.61,7.37),(0,.63,5.205)),((0,1.992,5.622),(0,.63,5.236))]:
                g.rod(point(*a1),point(*a2),.037,pipe,10)
                p0=V(point(*a1));p1=V(point(*a2))
                for n in range(6):
                    f=.16+.019*n
                    g.rod(p0.lerp(p1,f),p0.lerp(p1,f+.012),.076,m['insul'],9)
            g.box(s,base+sd*.63,5.226,.081,.192,.084,seal)
            g.rod((s,base+.631*sd,5.221),(s,m0,5.169),.0145,clamp)
            g.rod((s,m0,6.262),(s,m0,5.151),.007,cmm,5)
            g.rod((s,base+.87*sd,7.352),(s+.012,base+.626*sd,5.243),.009,clamp)
            for n in range(13):
                v=n/13;v1=(n+1)/13
                def cat(v,h):
                    lateral=(m0-base)*(1-2*v)
                    if CANT and h<6.:
                        h=(h-lateral*sin(CANT))/cos(CANT)
                    return (s+v*26.88,base+lateral,h-.263*sin(v*pi)*(h>6.))
                g.rod(cat(v,5.141),cat(v1,5.141),.0107,cmm,8)
                g.rod(cat(v,6.269),cat(v1,6.269),.0092,wire,8)
                g.rod((s+v*26.88,y,5.02-.244*sin(v*pi)),(s+v1*26.88,y,5.02-.244*sin(v1*pi)),.015,wire)
                if n%2:
                    g.rod(cat(v,5.149),cat(v,6.269),.0055,seal,5)
                    g.box(*cat(v,5.162),.105,.039,.055,clamp)
            for k in (-1,1):
                yy=base+k*1.352
                g.rod((s,yy-.064,7.368),(s,yy+.064,7.368),.113,clamp,14)
        g.rod((s,-2.42,7.369),(s,7.14,7.369),.087,pipe,16)
        reshape(g);g.bake('拱形门架与承力索  %02d'%j)

def verge(m):
    from outdoors import rampfield
    split('41  ·  路旁与远处的村落')
    u=rnd.uniform
    grass=shade('沿线植被','4b5930',.81)
    rampfield(grass,[(.163,'263519'),(.47,'646537'),(.847,'a0a243')],.16)
    g=Build();g.box(0,0,-11.91,1206,1206,1.7,grass)
    g.bake('沿线平原')
    tree=woods('bfced1',720,.669)
    for sd in [-1,1]:
        for j in range(378):
            x=u(-112,349);y=sd*u(25. if sd==1 else 19.,131)
            h=u(7.25,15.5) if -100<x<125 else u(8.4,18.74)
            tree(*way(x,y,-11.12),h,u(.74,1.27),abs(y)<39 and -65<x<118)
    hills(-11,'c6dadf',1023,.962,[(366,19),(700,48),(1100,81)],1.0,6134)
    split('45  ·  杭州北与德清城郊')
    wall=scan('浅灰抹灰外墙','d5d0c7','concrete_wall_009',4.3,.531,1.384)
    glazing0=shade('窗玻璃','5f7277',.271,.632)
    roof=shade('屋顶瓦','3a3b40',.691)
    for a in (wall,glazing0,roof):fogmat(a,'c3d6e1',924,.789)
    g=Build()
    for i in range(103):
        x=u(237,322);y=u(-206,112)
        if abs(y-(x*x/2/R))<30:continue
        z=u(-2.88,5.46)
        g.box(x,y,z-11.532,12,17.782,22.83,wall)
        for j in range(3):
            for l in range(5):
                g.box(x-6.026,y-6.+3.05*l,z-1.84-3.407*j,.09,1.64,1.923,glazing0)
        for k in [-1,1]:g.box(x+3.193*k,y,z+.891,6.93,18.73,.296,roof,(0,.283*k,0))
    g.bake('房舍')
def build(m):
    style=opt('day','beam')
    if style=='beam':
        sky('kloofendal_overcast_puresky',-137,.573,2.32,.286,None,1.273)
        sun(58,24,3.16,'ffe3bc',3.651)
    elif style=='gold':
        sky('qwantani_late_afternoon_puresky',-91,.489,1.624,.451,None,1.036)
    elif style=='warm':sky('qwantani_late_afternoon_puresky',-165,.619,1.66,.432,None,1.08)
    elif style=='clear':sky('kloofendal_overcast_puresky',-149,.91,1.765,.467,None,1.08)
    elif style=='back':
        sky('industrial_sunset_02_puresky',-77,.621,1.326,.161,None,1.06)
        sun(51,21,3.04,'ffe4bf',2.77)
    else:
        sky('kloofendal_overcast_puresky',-86,.783,1.676,.123,None,1.154)
        sun(145,27,1.02,'ffe9cf',16.)
    tr,head=tracktrain(m)
    railbed(m);portals(m);throughway(m);verge(m)
    if opt('county','on')=='on':
        from crown import roadscape
        roadscape(m,way)
    def shot(t):
        h=head(t)
        p=way(h-69.3+27.36*t,6.721-.62*t,3.217-1.131*t)
        target=way(h,2.429-.841*t,2.30-.48*t)
        return p,target,145.4+11.6*t,(p-way(h)).length+.994,-.369+.38*t
    if opt('trim','normal')=='rain':
        from apron import weather
        weather(m,way,reshape)
        if CANT:
            from sweep import finish
            finish(m)
        v=opt('angle','close')
        def shot(t):
            h=head(t)
            if v=='full':
                p=way(h-72.8+23.3*t,7.103-.62*t,3.928-1.16*t)
                target=way(h,2.911-.83*t,2.16-.13*t)
                return p,target,144.6+10.9*t,(p-way(h)).length+1.13,-.437+.61*t
            if v=='wide':
                p=way(h-70.71+27.8*t,6.919-.32*t,3.687-1.18*t)
                target=way(h,2.86-1.22*t,2.166-.329*t)
                return p,target,148.591+5.69*t,(p-way(h)).length+1.13,-.216+.412*t
            p=way(h-61.4+24.67*t,6.838-.24*t,3.15-1.403*t)
            target=way(h,2.073-.811*t,2.47-.636*t)
            return p,target,135.9-1.72*t,(p-way(h)).length+1.11,-.338+.53*t
    if 'inspect' in args:
        def shot(t):
            s=head(t)
            p=way(s+1.7,6.41,2.124)
            q=way(s+4.76,1.5,2.13)
            return p,q,46.1,(p-q).length
    camera(shot,fstop=2.47,shutter=.468,blades=11)


def throughway(m):
    # Grating, insulating ladders, bolted inspection panels, conduit junctions and tie wires
    split('26  ·  明沟与步道检修构造')
    dirt=scan('潮湿沟壁','847e74','concrete_floor_worn_02',1.66,.72,1.55,(.139,.507),.00217,.116,.039)
    tin=band(shade('银灰色护栏','9a9c94',.31,.747),.209,.362,5.81,.0013)
    edge=scan('滴水挂污','989a9a','concrete_wall_009',1.78,.87,1.935,(.293,.666),.00188,.219)
    bolt=m['iron'];b1=m['seal'];zinc=m['hub']
    g=Build()
    u=random.Random(8637).uniform
    for j in range(-37,145):
        x=j*1.28
        for k,y in [(-1,-3.55),(1,8.23)]:
            g.box(x,y-k*.119,.079,1.24,.246,.032,tin)
            g.box(x,y+k*.29,-.422,1.268,.207,1.082,edge)
            for v in [-1,1]:
                g.box(x+v*.486,y+k*.274,.013,.082,.438,.14,bolt)
                g.rod((x+v*.486,y+k*.191,.078),(x+v*.486,y+k*.191,.139),.026,tin,7)
            for z in (.336,.729,1.115):g.rod((x-.64,y-.086*k,z),(x+.642,y-.086*k,z),.008,b1,6)
            g.box(x+.627,y+k*.056,.648,.045,.049,.936,tin)
            g.box(x+.636,y+k*.262,-.822,.216,.26,.16,m['grim'])
            if k==1:
                # outboard maintenance path visible on the inside of the bend
                g.box(x,8.855,-.316,1.255,1.344,.056,tin)
                g.box(x,8.752,-.561,.089,1.44,.206,m['steel'])
                g.beam((x,8.551,-1.52),(x,9.409,-.42),.104,.095,bolt)
                g.box(x,9.406,.264,.046,.041,1.162,tin)
                for z in [-.182,.203,.804]:
                    g.rod((x-.644,9.406,z),(x+.644,9.406,z),.016,tin,6)
                for k0 in range(6):g.box(x+.08+k0*.104,8.866,-.271,.031,1.027,.046,m['iron'])
        g.box(x,2.35,-.213,1.255,.769,.057,dirt)
        for k in (-1,1):
            y=2.36+k*.468
            g.box(x,y,-.296,1.28,.28,.248,dirt)
            g.rod((x-.641,y,-.137),(x+.641,y,-.137),.0196,b1)
            g.rod((x-.641,y+k*.061,-.143),(x+.641,y+k*.061,-.143),.0164,m['iron'])
            g.box(x,y,-.128,.072,.193,.101,bolt)
            g.box(x,y,-.089,.057,.183,.027,zinc)
            if j%3==0:
                g.box(x,2.36,-.14,1.261,.928,.039,edge)
                for a in [x-.46,x+.46]:
                    g.box(a,2.356,-.112,.029,.223,.016,bolt)
            if k==-1 and u(0,1)<.067:
                g.pipe([(x,2.069,-.116),(x+.067,1.931,.032),(x+.455,1.74,.018),(x+.716,1.668,-.15),(x+.798,1.55,-.163)],.021,b1)
        for k in [-1,1]:
            for y in (0,4.72):
                a=y+.241*k;h=u(-.17,-.151)
                g.box(x,a,-.211,1.276,.452,.018,edge)
                g.box(x,y+1.117*k,-.196,1.275,.078,.081,edge)
        if j%3==0:
            g.box(x,8.015,.791,.097,.087,1.237,tin)
            g.box(x,8.009,1.42,.181,.134,.05,m['iron'])
    reshape(g);g.bake('走道外挑钢结构、绝缘片与电缆槽')
    split('27  ·  承力索吊夹与回流接地')
    g=Build()
    for j in range(-3,9):
        s=3.21+j*26.88
        for sd in (-1,1):
            y=2.36+sd*5.433
            for ii in range(-2,3):
                zz=6.633+.062*ii
                g.rod((s,y,zz),(s,y,zz+.036),.115,tin,14)
                a=pi*(ii+2)*.106
                pp=V((s,y-sd*.676+.676*sd*cos(a),6.693+.676*sin(a)))
                g.rod(pp,pp+V((0,-sd*.056*sin(a),.056*cos(a))),.089,tin,12)
            g.box(s+.109,y-sd*.075,4.672,.152,.113,.386,zinc)
            g.pipe([(s+.119,y,4.67),(s+.157,y+.108,4.41),(s+.152,y+.111,3.191),(s+.14,y+.136,.533),(s+.323,y+.344,.218)],.013,b1)
            b2=2.36+sd*2.36
            g.rod((s,y,6.657),(s,b2+sd*.628,5.522),.015,bolt)
            g.rod((s-.004,b2-sd*.491,6.423),(s+.002,b2+sd*.421,7.369),.011,bolt)
            g.rod((s,b2+.703*sd,7.355),(s,b2+.253*sd,5.223),.006,tin,6)
            g.rod((s,b2+sd*.303,6.237),(s,b2+sd*.406,5.398),.0111,m['wire'],6)
            g.box(s-.118,y,5.28,.116,.274,.248,tin)
            for k in range(4):
                g.rod((s-.125,y+.088*(-1)**k,5.211+(k//2)*.142),(s-.201,y+.088*(-1)**k,5.211+(k//2)*.142),.014,m['grim'],7)
    reshape(g);g.bake('馈线与悬臂连接件')

