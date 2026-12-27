from outdoors import *
from roads import carlib
from district import facade,avenue,weather,foyer,drone
u=rnd.uniform
def dome(m,d):
    split('01  ·  凤栖湖国际会议中心')
    stainless=[]
    for i,h in enumerate(('bfc7d1','aeb8c1','c0c8cc','bcc4ce','c9d0d3','abbcc7','b1b6c3')):
        mt=material('银色三角板 '+str(i),h,u(.206,.284),u(.739,.902),.137,.00025)
        mtval(mt,'Anisotropic IOR Level',.247)
        stainless.append(mt)
    void=material('幕墙阴影','1a1d22',.266,.233)
    smoke=material('金属釉面','183140',.154,.532,.413)
    sunny=emit('中庭透光','f8c887',.853)
    warm=emit('入口灯光','ffb365',4.313)
    g=Build()
    def shell(side,t,a,inner=0):
        r=sin(t)*.957+.043
        x=side*(14.11+(1.34+4.821*(1.-cos(t)))*sin(a)**2+(112.1-inner)*r*cos(a))
        y=(68.42-inner)*r*sin(a)
        z=7.92+(32.842-inner)*cos(t)-.76*sin(a)**2+1.733*(1.-r)+.341*cos(a)
        return V((x,y,z))
    for s in [-1,1]:
        # Triangulated silver shell, patterned skylights and narrow panel joints.
        def tri(a,b,c,t,j,k):
            ctr=(a+b+c)/3.
            pts=[ctr+(v-ctr)*.981 for v in (a,b,c)]
            if s<0:pts.reverse()
            g.poly([(p.x*.9987,p.y*.9987,p.z-.13) for p in pts],void)
            c0=abs(ctr.y)/68.92
            lap=.315 if abs(t-.708)<.016 or abs(t-.768)<.02 else .023
            if .39<t<.63 and k%7 in (0,1) and j%2==0:lap+=.268
            if t>.857:lap=.207
            if t<.22:lap=.028
            mat=rnd.choice(stainless)
            if rnd.random()<lap:mat=smoke if rnd.random()>.147 else sunny
            if t>.943 and k%3:mat=smoke
            g.poly(pts,mat)
        n=104;rs=35
        for j in range(rs+1):
            t=j/rs
            line=[]
            for k in range(n+1):
                v=k+(.5 if j%2==0 and 0<k<n else 0)
                a=pi*(v/n-.5)
                line.append(shell(s,.023+t*1.649,a))
            if j:
                for k in range(n):
                    a,b,c,e=last[k],last[k+1],line[k+1],line[k]
                    if j%2:tri(a,e,c,t,j,k);tri(c,b,a,t,j,k)
                    else:tri(a,e,b,t,j,k);tri(b,e,c,t,j,k)
                if j%5==2:g.pipe(line,.047,m['chrome'],5)
            else:
                p=V((s*14.,0,42.61))
                for k in range(n):g.poly([p,line[k],line[k+1]],rnd.choice(stainless))
            if j==rs:
                g.pipe(line,.187,m['chrome'])
                g.pipe([v+V((0,0,-.194))for v in line],.077,warm)
            last=line
        # Recessed glazing below outer rim. Radial facade mullions.
        for k in range(110+1):
            a=pi*(k/110-.5)
            pos=V((s*(15.26+106.127*cos(a)),63.494*sin(a),0))
            up=pos+V((0,0,16.758))
            if k:
                g.poly([lp,pos,up,lu],sunny if k%4==2 else smoke)
                for zz in [4.35,10.451]:g.rod(lp+V((0,0,zz)),pos+V((0,0,zz)),.076,m['chrome'],6)
            g.rod(pos,up,.089,m['hub'],6)
            lp=pos;lu=up
        # Full-height arched interior elevation on the central passage.
        for j in range(105):
            phi=(j/104-.5)*pi
            p=shell(s,abs(phi)+.005,pi/2 if phi>=0. else -pi/2)
            if abs(phi)<.04:p.x=s*14.214
            p.x=s*(14.914+4.781*(1.-cos(phi)))
            pt=V((p.x,p.y,1.387))
            if j:
                g.poly([p0,p,pt,b0],d['glass'][1 if j%4 else 3])
                g.rod(p0,p,.292,m['metal'],10)
            if j%2==0:g.rod(pt,p,.128,m['chrome'],6)
            if j:
                for k in range(8):
                    z1=4.1+4.*k
                    if p.z>z1 and p0.z>z1:g.rod((p0.x,p0.y,z1),(p.x,p.y,z1),.086,m['hub'],5)
            p0=p;b0=pt
    g.bake('双瓣穹顶 │ 银幕墙与三角天窗')
    split('02  ·  玻璃连廊')
    g=Build()
    for j in range(37):
        y=-72.+4*j
        h=12.21+13.851*(1-(y/72.)**2)
        sec=[]
        for k in range(15):
            x=(k-7)*2.809
            z=h+2.279*cos(x*.145)
            sec.append(V((x,y,z)))
            if j:g.rod(sec[-1],prev[k],.096,m['steel'],6)
        if j:
            g.join(prev,sec,d['glass'][2],False)
            for k in range(14):g.rod(sec[k],prev[k+1],.066,m['steel'],5)
        g.pipe(sec,.106,m['shell'],6)
        prev=sec
    for s in [-1,1]:
        for k in range(14):
            x=(k-6.5)*2.815
            g.box(x,69.268*s,6.21,2.7,.31,11.482,d['glass'][k%4])
            g.box(x+1.403,69.473*s,6.34,.101,.284,11.308,m['steel'])
        for j in range(6):
            g.box(0,69.733*s,2.116+1.657*j,39,.29,.123,d['steel'])
        for k in range(17):
            g.box((k-8)*2.088,69.803*s,3.343,2.026,.341,2.887,d['glass'][2]if k%3 else sunny)
            g.box((k-8)*2.088,69.943*s,3.462,.119,.287,2.99,stainless[0])
        g.box(0,71.34*s,5.219,28.3,4.723,.427,stainless[1])
        g.box(0,73.737*s,5.123,28.02,.158,.128,warm)
        for i in range(15):
            a=pi*(i/14-.5)
            y=23.6*sin(a);r=123.637-4.583*abs(sin(a))
            p=V((s*r,y,3.213+10.739*cos(a)))
            q=V((s*(r+2.791),y,3.044+10.418*cos(a)))
            bottom=V((s*(r-1.1),y,1.88))
            if i:
                g.poly([p0,p,q,q0],stainless[3])
                g.poly([p0,p,bottom,b0],sunny if i%3 else smoke)
                g.rod(q,q0,.117,warm)
            g.rod(p,q,.165,m['steel'])
            g.rod(p,bottom,.116,m['steel'])
            p0=p;q0=q;b0=bottom
        for k in range(6):g.box(124.1*s,0,1.839-.147*k,5.374+1.169*k,26.701,.263,d['stone'])
    g.bake('连廊天幕和弧形主入口')
def waterfront(m,d,tree):
    split('04  ·  环湖广场')
    g=Build();ash=d['stone']
    def ring(x,y,z,n=236):return [V((x*cos(2*pi*k/n),y*sin(2*pi*k/n),z))for k in range(n)]
    vals=[(171,109,-1.57,ash),(170,108,.41,d['rock']),(167.4,105.4,.71,d['grass']),(157.1,98.3,1.25,d['grass']),(156.5,97.8,1.379,ash),(152.6,94.098,1.381,d['lime']),(152.21,93.89,1.94,ash),(149.88,91.81,1.941,ash),(149.74,91.67,1.82,ash),(141.21,85.97,1.826,d['road']),(140.11,85.54,2.026,d['lime']),(130.872,75.329,2.046,ash),(130.441,75.14,2.587,d['steel'])]
    for i,(x,y,z,c)in enumerate(vals):
        row=ring(x,y,z)
        if i:g.join(last,row,c)
        last=row
    g.poly(last,ash)
    light=emit('暖灯带','ffc785',3.911)
    for x,y,z,c,r in [(156.981,98.237,1.37,light,.06),(153.8,95.32,2.487,m['chrome'],.077),(153.8,95.32,2.081,m['hub'],.04),(130.66,75.27,2.528,light,.069),(141.34,86.023,1.875,d['lime'],.104),(149.05,91.306,1.887,d['lime'],.084),(145.91,88.92,1.869,d['yellow'],.092)]:
        pts=ring(x,y,z)
        for a0,b0 in zip(pts,pts[1:]+pts[:1]):
            if abs(a0.x+b0.x)>23.92 or x<141.1:g.rod(a0,b0,r,c,6)
    for j in range(260):
        a=2*pi*j/260
        x=153.8*cos(a);y=95.32*sin(a)
        if abs(x)>19:g.rod((x,y,1.276),(x,y,2.511),.042,m['iron'],6)
        if j%5==0 and abs(cos(a))>.121:
            x=150.731*cos(a);y=92.513*sin(a)
            g.rod((x,y,1.221),(x,y,6.88),.093,m['iron'],8,.051)
            g.rod((x,y,6.624),(x,y,7.136),.131,light,10,.229)
            g.rod((x,y,7.133),(x,y,7.281),.31,m['steel'],10,.091)
        if j%2==0:
            x=163.1*cos(a);y=101.973*sin(a)
            if abs(x)>25.4 and abs(y)>11:
                tree(x+u(-1.81,1.871),y+u(-.92,.937),.278,u(1.266,4.19),u(.837,1.517),j>=144)
    for a in (.1,pi+.097,pi+1.043,pi*2-.894,pi*.658,pi*.369):
        for j in range(24):
            w=a+u(-.074,.096)
            tree(136.954*cos(w)+u(-2.241,2.254),80.973*sin(w)+u(-1.071,1.014),1.673,u(2.648,6.657),u(.867,1.473),True)
    for j in range(130):
        a=pi+pi*j/130
        if abs(cos(a))<.117:continue
        x=159.1*cos(a);y=99.3*sin(a)
        g.rod((x,y,1.),(x,y,1.947),.081,m['iron'],6)
        g.rod((x,y,1.874),(x,y,2.016),.111,light,6)
    for k in range(265):
        a=u(0.,2*pi)
        if abs(cos(a))<.145 or abs(sin(a))<.164: continue
        tree(164.331*cos(a)+u(-1.33,1.66),103.063*sin(a)+u(-1.31,1.188),.32,u(.821,2.714),u(1.08,1.91),True)
    g.bake('环路、滨湖花园与分级亲水步道')
    split('05  ·  跨湖引桥与滨水路')
    p=carlib(m)
    g=Build()
    for a in (-1,1):
        y=193*a
        g.box(0,y,1.294,24.67,211.146,1.36,d['rock'])
        g.box(0,87.452*a,2.094,20.289,8.712,.216,d['road'])
        g.box(0,79.893*a,2.063,45.288,10.771,.281,d['stone'])
        for k in range(10):g.box((k-4.5)*1.832,84.52*a,2.222,.764,1.954,.059,d['lime'])
        g.box(0,y,2.068,21.28,211.161,.227,d['road'])
        for s in [-1,1]:
            g.box(11.274*s,y,2.12,1.956,211,.413,d['lime'])
            g.box(12.22*s,y,2.584,.46,211,.672,ash)
            g.box(12.22*s,y,2.984,.179,211,.08,light)
            g.box(9.997*s,y,2.191,.192,211,.038,d['lime'])
            g.box(.774*s,y,2.192,.138,211,.033,d['lime'])
            for j in range(21):
                for xf in (3.876,6.977):g.box(xf*s,(93.0+10*j)*a,2.192,.152,4.736,.033,d['lime'])
                if j%3==0:
                    yy=(97.+10*j)*a
                    g.box(7.176*s,yy,-.252,2.814,2.346,1.968,ash)
                    g.rod((11.624*s,yy,2.32),(11.624*s,yy,10.561),.112,d['steel'],7,.064)
                    g.box(10.731*s,yy,10.561,2.138,.171,.157,d['steel'])
                    g.box(10.002*s,yy,10.427,1.158,.226,.091,light)
            for j in range(4):
                p(s*rnd.choice([2.317,5.331,8.441]),a*(132+j*38+u(-10.,10.)),2.181,0 if s==1 else pi,rnd.choice([0,0,1,3,4,5]),u(9.62,14.015))
    g.box(0.,404.,1.614,21.28,211.09,1.128,d['road'])
    for s in [-1,1]:
        for j in range(21):
            y=303.+j*10.
            g.box(s*11.721,y,1.897,2.11,10.093,.652,d['stone'])
            for w in (3.876,6.977):g.box(w*s,y,2.196,.148,4.724,.033,d['lime'])
            g.box(s*10.098,y,2.187,.163,10.014,.036,d['lime'])
            g.box(s*.174,y,2.193,.141,10.014,.032,d['yellow'])
            if j%3==0:
                g.rod((s*11.64,y,2.21),(s*11.64,y,10.547),.123,d['steel'],7,.081)
                g.box(10.781*s,y,10.6,2.13,.27,.173,d['steel'])
                g.box(10.6*s,y,10.442,1.78,.224,.153,light)
            if j%5==1:p(s*5.35,y,2.18,0 if s==1 else pi,j%5,13.114)
    for i in range(6):
        y0=343.+i*29.7
        p((-1)**i*2.336,y0,2.181,0 if i%2==0 else pi,(i*3+1)%6,12.13)
    g.bake('桥梁与引道灯')
def center(m,d,tree):
    split('06  ·  地理信息小镇')
    g=Build();ash=d['stone'];lime=d['lime'];glass=d['glass']
    for sd in [-1,1]:
        g.box(sd*883,158,-.853,1265,1351,4.016,d['grass'])
        g.box(sd*248.16,126,.216,8.338,728.,2.552,lime)
        g.box(sd*264.17,94.,1.21,15.768,608.,.161,d['road'])
        g.box(sd*264.16,94.,1.298,.149,609.,.029,d['yellow'])
        g.box(sd*286.15,31.,1.482,21,451,.852,ash)
        g.box(sd*89.686,521.,1.062,16.721,524.,.497,d['road'])
        g.box(sd*91.2,521.,1.301,.168,524.,.075,d['yellow'])
        g.box(sd*142.18,226.,1.582,5.95,85.,.251,ash)
        for v in [-1,1]:g.box(sd*89.686+5.*v,521.,1.317,.116,524.,.041,lime)
    g.box(0,747.,-1.425,1331,1128,4.902,d['grass'])
    g.box(0,189.,.685,501.,17.46,1.858,lime)
    g.box(0,208.,1.146,511.,18.55,.369,d['road'])
    g.box(0,208.,1.334,511.,.176,.042,d['yellow'])
    g.box(0.,229.,1.013,481,18.99,.656,ash)
    for i in range(0,6):
        g.box(0.,252.+88.176*i,1.147,798,12.171,.393,d['road'])
    for sd in [-1,1]:
        for k in range(84):
            x=sd*u(22,241);y=rnd.choice([u(191.409,199.02),u(224.2,229.3),u(241.,246.)])
            tree(x,y,.54,u(3.98,9.247),u(.73,1.38),k%3==0)
        for j in range(89):
            y=-172.+6.281*j
            for v in [251.09,274.413,285.67]:
                tree(sd*(v+u(-1.14,1.944)),y+u(-1.95,1.46),.672,u(4.753,11.461),u(.849,1.378))
        for j in range(37):
            for xx in [81.,98.]:
                tree(sd*xx,251.563+6.432*j,.5,u(5.071,9.581),u(.818,1.361))
    for j in range(5):
        x=53.*(j-2);y=182.-u(8.4,12.7)
        if abs(x)<18:continue
        revolve(g,x,y,[(-.73,14.724),(.468,14.761),(.74,13.925),(1.163,13.282)],ash,23)
        revolve(g,x,y,[(1.15,10.736),(5.653,10.291),(6.872,11.973)],glass[1],25)
        revolve(g,x,y,[(6.43,12.472),(7.029,12.711),(7.753,10.946),(8.614,7.418),(8.94,1.334)],lime,25)
        g.box(x,181,.692,9.53,21.32,1.89,ash)
    for j in range(1433):
        x=u(-343.,463.);y=u(242.,598.)
        if abs(x)<22 or 68<abs(x)<104:continue
        if abs(x)>224 and y<301:continue
        tree(x,y,1.1,u(4.3,19.37),u(.93,1.86))
    for j in range(327):
        x=u(282.,412.);y=u(-38.,243.)
        tree(x,y,.7,u(4.14,14.27),u(.871,1.62))
    g.bake('天际线前的绿地与滨水露台')
    split('07  ·  湖岸写字楼与城市远景')
    towers=[fogmat(material('幕墙高光 '+str(i),c,.211,.639,.186,.00056),'94abbf',2598,.392 if opt('day','gold')!='night' else .173)for i,c in enumerate(['4f6973','6a7781','4e5964','5f737a','5d676c','526375'])]
    inwalls=[fogmat(material('浅色涂料 '+str(i),c,.46,.053,noise=1.641),'9eb6ca',2193,.428 if opt('day','gold')!='night' else .186)for i,c in enumerate(['afaa9e','d9d1c4','a6a59f','d3d3d0','e1e2e3'])]
    light=emit('城市灯光','ffda96',.946)
    wr=random.Random(154630)
    wt=[emit('办公楼内灯 '+str(i),c,n) for i,(c,n) in enumerate([('ffdb9f',.747),('ffe9cd',.832),('ffcc84',.893),('d1e4fb',.601),('ffcd9b',.457)])]
    g=Build()
    def block(x,y,w,dz,n,kind):
        color=rnd.choice(inwalls);slab=rnd.choice(inwalls)
        tint=rnd.choice(towers);fn=3.854 if kind else 3.31
        ht=n*fn;bas=1.121
        g.box(x,y,ht*.5+bas,w,dz,ht,tint if kind else color)
        if not kind:
            for i in range(7):
                g.box(x+(i-3)*w*.14,y,ht*.5+bas,1.33,dz+1.48,ht,slab)
                if i%3:
                    g.box(x+(i-3)*w*.14,y,ht*.5+bas,3.721,dz+1.312,ht,rnd.choice(towers))
            for j in range(5):
                g.box(x,y+(j-2)*dz*.17,ht*.5+bas,w+.99,.92,ht,slab)
        g.box(x,y,ht+bas+.541,w+.374,dz+.315,1.163,slab)
        g.box(x+1.48,y-.771,ht+2.5,w*.621,dz*.658,3.1,slab)
        g.box(x-1.47,y+1.216,ht+4.36,w*.456,dz*.32,.842,tint)
        for sd in [-1,1]:
            if kind:
                for i in range(3):
                    g.box(x+sd*(w*.5-1.041-i*1.352),y,ht*.51+bas,.459,dz+1.236,ht*1.02,lime)
                    g.box(x,y+sd*(dz*.5-1.141-i*1.521),ht*.51+bas,w+1.428,.511,ht*1.02,lime)
                for i in range(12):
                    g.box(x+(i-5.5)*(w-8.)/12.,y+sd*(dz*.5+.094),ht*.5+bas,.103,.254,ht,slab)
            else:
                for i in range(4):
                    g.box(x+sd*(w*.5+.217),y+(i-1.5)*dz*.22,ht*.5+bas,.523,.447,ht,slab)
        for i in range(n):
            z=bas+(i+.55)*fn
            if wr.random()<(.466 if kind else .164):
                for k in [-1,1]:
                    if wr.random()<.423:
                        lit=wr.choice(wt)
                        right=wr.random()<.423
                        for x0 in range(wr.randint(1,4)):
                            a=.29*(-1 if right else 1)+.067*x0
                            if wr.random()<.21:continue
                            if k<0:g.box(x+w*a,y-.5*dz-.331,z,1.94,.117,1.672,lit)
                            else:g.box(x-.5*w-.352,y+a*dz,z,.121,2.23,1.737,lit)
            if kind:
                g.box(x,y,z-1.642,w+.361,dz+.366,.204,slab)
                for sd in [-1,1]:
                    if rnd.random()<.174:
                        g.box(x+u(-.314,.32)*w,y+sd*(dz*.5+.1),z,u(2.13,6.53),.127,1.85,light)
            else:
                for sd in [-1,1]:
                    g.box(x+sd*(w*.5+.099),y,z,.193,dz*.88,1.979,tint)
                    for v in (-1,1):
                        g.box(x+v*w*.232,y+sd*(dz*.5+.078),z,w*.394,.186,1.98,rnd.choice(towers))
        if kind:
            g.box(x,y,3.68,w+7.6,dz+8.37,5.47,tint)
            g.box(x,y,6.672,w+7.79,dz+8.363,.436,lime)
            for k in range(2):
                g.rod((x+4.4*k,y,ht),(x+4.4*k,y,ht+8.8),.094,slab,6)
        if abs(x)<357. or y<263 or y>513 and abs(x)<465.:
            facade(g,m,d,x,y,w,dz,n,kind,fn,bas,ht,towers,inwalls)
    for sd in [-1,1]:
        for k in range(2):
            block(sd*147.4,295.+k*126.48,41.937,31.78,24-5*k,True)
            block(sd*212.,318.+k*103.,39.12,36.489,8+4*k,True)
        for k in range(6):
            block(sd*(326.+u(-6,8)),39.+72.561*k,49.,36.987,rnd.choice([7,9,15,21]),rnd.random()<.623)
        for xi in range(6):
            for yi in range(6):
                x=sd*(406.39+xi*69.724+u(-4.841,5.92));y=-84.72+97.381*yi+u(-13.91,12.229)
                block(x,y,u(32.,52.),u(21.,36.),rnd.choice([4,6,7,9,12,14,18,20,23,26]),False)
    for j in range(-10,11):
        for k in range(3):
            block(j*71.238+u(-11,9),525.+k*86.2+u(-24.3,18.),u(32.,55.),u(26.,43.),rnd.choice([6,7,9,11,13,15,18,19,23,26,29]),rnd.random()<.32)
    g.bake('群楼 · 玻璃幕墙和楼间灯火')
def build(m):
    weather(m)
    for n in scene.world.node_tree.nodes:
        if n.type=='TEX_SKY':n.sun_rotation=-n.sun_rotation
    d=dict(stone=material('步道','ada798',.411,.103,.146,.029,1.25),steel=m['steel'],yellow=m['mark'],rock=material('湖石','7a7067',.593,.037,.124,.05,1.219),lime=material('浅色石灰石','e7e5dc',.361,.027,.162,.021,3.32),road=material('沥青','53565b',.58,noise=3.843),grass=material('绿篱','637d33',.783,micro=.041,noise=1.07))
    d['glass']=[material('幕墙 '+str(i),c,.181,.519,.23,.00042) for i,c in enumerate(['224254','4a6373','566670','304857'])]
    tree=woods('8aa1b3',3234,.314)
    hills(0,'8fa3b5' if opt('day','gold')!='night' else '65799b',1463,.619 if opt('day','gold')!='night'else .311,[(948,112),(1413,163),(1908,191)],.671,277)
    water('凤栖湖',.0,1795,'496c59',True,1.141,1.254,.134,rot=.183)
    dome(m,d);waterfront(m,d,tree);center(m,d,tree)
    avenue(m,d)
    foyer(m,d)
    from district import terrace
    terrace(m,d)
    drone()
    scene.cycles.samples=36
