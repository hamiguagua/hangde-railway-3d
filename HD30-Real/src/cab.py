from coach import *
# local +Y is the driver's side when seen from ahead
def interp(z,keys):
    if z<=keys[0][0]:return keys[0][1]
    for (a,u),(q,v)in zip(keys,keys[1:]):
        if z<=q:return u+(z-a)*(v-u)/(q-a)
    return keys[-1][1]
def fx(z):
    return interp(z,[(.34,.34),(.82,.187),(1.112,.096),(1.586,.0),(2.10,.144),(3.26,.576),(3.409,.649),(3.557,.76),(3.691,.923),(3.773,1.096),(3.808,1.293)])
def ey(z):
    return interp(z,[(.33,1.24),(.88,1.19),(1.586,1.067),(3.362,1.014),(3.528,.986),(3.62,.897),(3.717,.718),(3.782,.421),(3.81,0.0)])
def shape(y,z,d=0):
    return fx(z)+.051*y*y-d,y,z
def screen(a,z,q,h,d=.0):return [shape(y,t,d)for y,t in [(a,q),(z,q),(z,h),(a,h)]]
def wedge(z,sd):
    # outer edge of the silver chamfer
    x=interp(z,[(.34,1.191),(.91,.806),(1.586,.531),(3.35,1.464),(3.394,1.501)])
    return x,sd*(span(z)-.004),z
def fascia(g,m):
    # Continuous rolled graphite skin with the two distinct openings cut directly into the surface.
    n=38
    for k in (-1,1):
        left,right=(.049,.881) if k==1 else (.203,.797)
        idx1,idx2=(3,32)if k==1 else (8,29)
        keys=[1.10,1.586,1.862,2.1,2.258,3.172,3.26,3.394,3.409,3.478,3.528,3.557,3.62,3.671,3.691,3.717,3.751,3.773,3.786,3.8,3.808]
        if opt('nose','')=='loft':keys=keys[:8]
        i0=len(g.verts)
        for j,h in enumerate(keys):
            for i in range(n+1):
                if i<=idx1:y=left*i/idx1
                elif i<=idx2:y=left+(right-left)*(i-idx1)/(idx2-idx1)
                else:y=right+(max(right+.01,ey(h))-right)*(i-idx2)/(n-idx2)
                if h>=3.394:y=(y if i<=idx2 else right+(ey(3.394)-right)*(i-idx2)/(n-idx2))*ey(h)/ey(3.394)
                g.verts.append(shape(k*y,h))
                if j*i and not(h==3.172 and idx1<i<=idx2):
                    t=i0+j*(n+1)+i
                    f=[t-n-2,t-n-1,t,t-1]
                    g.face(f if k==-1 else f[::-1],m['ink']if h<=1.586 else m['mask'],h>1.586)
def fuselage(g,m):
    fascia(g,m)
    for k in [-1,1]:
        # softly curved pearl-metal cheeks
        for A,B in [(1.10,1.586),(1.586,3.394)]:
            u0=len(g.verts);nx=16;ny=46
            for iy in range(ny+1):
                h=A+(B-A)*iy/ny
                for ix in range(nx+1):
                    a=ix/nx
                    t=V(shape(k*ey(h),h)).lerp(V(wedge(h,k)),a)
                    q=(1-a)*a*4*.009
                    g.verts.append(tuple(t+V((-q,k*q,0))))
                    if iy and ix:
                        n=u0+iy*(nx+1)+ix
                        g.face([n-nx-2,n-nx-1,n,n-1],m['metal'],True)
        # roof wrap
        edge=[(1.501,k*span(3.394),3.394),(1.551,k*1.383,3.495),(1.579,k*1.337,3.585),(1.603,k*1.276,3.649),(1.622,k*1.195,3.693),(1.658,k*1.096,3.73),(1.690,k*.84,3.773),(1.739,k*.454,3.797),(1.80,0,3.809)]
        q=[3.394,3.409,3.525,3.557,3.62,3.691,3.745,3.773,3.808]
        if opt('nose','')=='loft':
            from noseform import brow
            if k==1:brow(g,m)
        else:
            g.join([shape(k*ey(h),h) for h in q],edge,m['metal'],False,True)
            g.join(edge,[(2.77,y,h) for x,y,h in edge],m['metal'],False,True)
        from optics import pattern
        pattern(g,k,m)
        for a,z in zip([.91,1.1,1.586,1.895,3.28],[1.1,1.586,1.895,3.28,3.394]):
            def side(x,h):return wall(x,h,k,.002)
            g.quad(wedge(a,k),side(2.77,a),side(2.77,z),wedge(z,k),m['shell'] if a<1.586 or a>=3.28 else m['ink'])
        # color break before the maintenance door
        g.poly(around([(.898,1.642),(1.768,3.265),(2.769,3.265),(2.769,1.12),(1.982,1.116),(1.316,1.115)],k,.008),m['ink'])
        g.poly(around([(1.635,1.118),(2.055,1.22),(2.461,1.716),(2.77,1.815),(2.77,1.109)],k,.015),m['shell'])
        g.poly(around([(1.991,1.214),(2.424,1.894),(2.77,1.894),(2.77,1.605),(2.45,1.605)],k,.019),m['strip'])
        for a,z,q,r in [(1.098,1.586,1.068,.795),(1.586,3.348,.795,1.679)]:
            g.poly(around([(wedge(a,k)[0],a),(q,a),(r,z),(wedge(z,k)[0],z)],k,.025),m['metal'])
            g.poly(around([(q,a),(q+.068,a),(r+.068,z),(r,z)],k,.026),m['shell'])
        g.poly(around([(.808,.915),(.932,1.134),(1.061,1.134),(1.782,.91)],k,.022),m['metal'])
        g.poly(around([(1.102,1.14),(1.916,1.14),(1.834,1.701),(.849,1.62)],k,.031),m['ink'])
        g.poly(around([(1.053,1.099),(2.161,1.099),(2.161,1.166),(1.053,1.166)],k,.034),m['shell'])
        # cab door with a tall narrow clear strip
        outline(g,rr(2.241,2.204,.739,2.248,.073),k,m['seal'],.033,.0115)
        outer=rr(2.241,2.636,.419,1.039,.081)
        inner=rr(2.241,2.636,.356,.986,.056)
        g.join(around(outer,k,.023),around(inner,k,.028),m['seal'])
        g.poly(around(inner,k,.029),m['front'])
        panel(g,2.586,2.646,2.256,2.367,m['red'],k,.035)
        panel(g,2.514,2.541,2.365,2.653,m['iron'],k,.036)
        # open coupler pocket and front side skirts
        for aa,zz in [(.406,.805),(.805,1.101)]:
            from optics import chin
            chin(g,k,m,aa,zz)
            g.quad(shape(k*ey(aa),aa),shape(k*1.087,aa),shape(k*1.047,zz),shape(k*ey(zz),zz),m['ink'])
            q=2.311+(aa-.42)*1.05;t=2.311+(zz-.42)*1.05
            g.quad(wedge(aa,k),wall(q,aa,k,-.014),wall(t,zz,k,-.014),wedge(zz,k),m['metal'])
        g.poly([wedge(.406,k),shape(k*1.074,.406),(.758,k*.921,.426),(2.38,k*1.357,.43),wall(2.311,.406,k,-.014)],m['grim'])
        g.poly(around([(1.882,.44),(2.31,.44),(2.802,.94),(1.853,.924)],k,.009),m['metal'])
        g.pipe([shape(k*.002,1.114,.009),shape(k*ey(1.114),1.114,.011),V(wedge(1.114,k))+V((-.007,k*.02,0)),wall(2.77,1.114,k,.024)],.006,m['void'],6)
        for h in [.579,.78]:
            g.poly(around(rr(2.014,h,.367,.123,.031),k,.027),m['iron'])
            g.poly(around(rr(2.019,h,.317,.082,.02),k,.031),m['void'])
        g.box(.829,k*.950,.828,.303,.221,.23,m['grim'])
        for h in range(4):g.box(.66,k*.95,.735+h*.059,.027,.222,.022,m['hub'])
    g.box(1.348,0,.965,.942,2.39,.211,m['grim'])
    g.box(2.711,0,2.233,.088,2.75,2.342,m['ceiling'])
    g.box(2.658,-.47,2.56,.052,.67,1.4,m['mask'])
    g.box(2.611,-.465,2.679,.067,.55,.886,m['blue'])
    g.box(2.641,.521,2.76,.061,.781,.462,m['iron'])
    for sx in (-1,1):
        g.rod((2.38,sx*.812,2.25),(2.38,sx*.812,3.51),.032,m['hub'],9)
        g.box(1.68,sx*1.274,2.87,.721,.07,.617,m['iron'])
        g.box(1.627,sx*1.227,2.851,.544,.067,.51,m['blue'])
    g.box(1.542,.32,3.476,.824,.21,.035,m['lit'])
    g.box(1.248,0,2.271,.311,2.034,.081,m['display'])
    g.box(1.559,0,2.209,1.262,2.341,.231,m['blue'])
    g.box(1.561,0,1.821,.618,1.424,.674,m['blue'])
    g.box(2.46,.386,2.468,.213,.472,.729,m['seal'])
    g.box(1.393,.453,2.337,.408,.607,.144,m['ink'])
    for center,w in [(.465,.832),(-.5,.594)]:
        n=22;off=len(g.verts)
        for j in range(4):
            for i in range(n+1):
                y=center-w/2+w*i/n;z=2.258+(3.172-2.258)*j/3
                x=fx(z)+.051*(center*center+w*w*.25+2*center*(y-center))
                g.verts.append((x-.004-.00192*(1.-(2*i/n-1.)**2),y,z))
                if j*i:
                    t=off+j*(n+1)+i
                    g.face([t-1,t,t-n-1,t-n-2],m['front'],True)
        g.join(screen(center-w/2,center+w/2,2.258,3.172,.011),screen(center-w/2-.009,center+w/2+.009,2.245,3.183,.012),m['seal'])
        g.join(screen(center-w/2-.009,center+w/2+.009,2.245,3.183,.012),screen(center-w/2-.057,center+w/2+.057,2.183,3.23,.011),m['mask'])
    # seam around escape panel
    pts=[shape(y,z,.022) for y,z in [(-.043,1.13),(-.043,1.586),(-.043,2.10),(-.043,3.266),(-.043,3.414),(-.471,3.414),(-.925,3.414),(-.925,3.26),(-.925,2.10),(-.925,1.586),(-.925,1.139)]]
    g.pipe(pts,.008,m['seal'])
def details(g,m,tail):
    light=m['back'if tail else 'led'];bulb=m['back'if tail else'hot']
    for sd in [-1,1]:
        a=.767;h=1.575
        blades=[[(.035,.083),(.101,.122),(.207,.413),(-.056,.096)],
                [(-.052,.112),(-.049,-.111),(-.382,-.025),(-.384,-.006)],
                [(-.034,-.091),(.113,-.052),(.158,-.237)]]
        for u in blades:
            g.poly([shape((a+y*1.07)*sd,h+1.08*z,.034)for y,z in u],m['iron'])
            g.poly([shape((a+y)*sd,h+z,.053)for y,z in u],light)
        x=fx(h)+.051*a*a
        for radius,dx,mat in [(.131,-.037,'ink'),(.115,-.045,'chrome'),(.098,-.055,'mask'),(.088,-.06,'chrome'),(.074,-.066,'led')]:
            g.rod((x+dx,a*sd,h),(x+dx-.006,a*sd,h),radius,m[mat]if mat!='led'else (light if tail else m['iron']),40)
        for i in range(7):
            xx=cos(i*pi/3)*.056 if i<6 else 0;zz=sin(i*pi/3)*.056 if i<6 else 0
            g.rod((x-.073,sd*a+xx,h+zz),(x-.085,sd*a+xx,h+zz),.0195,bulb,16)
    # blade, wiper pivot and parallel push rods
    hold=g
    if not tail and float(opt('cant',0)):g=Build()
    for j in [0,.041]:
        a=shape(.493+j,1.934,.069)
        v=shape(.205+j,2.658,.119)
        g.rod(a,v,.011,m['seal'])
        g.rod(shape(.493+j,1.934,.014),a,.023,m['iron'])
        g.rod(a,shape(.461+j,2.05,.097),.022,m['seal'])
    g.rod(shape(.206,2.348,.07),shape(.198,3.045,.07),.009,m['seal'])
    g.rod(shape(.206,2.461,.081),shape(.198,2.91,.081),.007,m['seal'])
    g.rod(shape(.197,2.655,.067),shape(.218,2.66,.127),.02,m['grim'])
    g=hold
    # one physical LED per bright dot, no texture or font dependency
    g.poly(screen(.098,.846,3.207,3.371,.025),m['void'])
    dots=json.loads((base/'dest.json').read_text('utf8'))
    for p in dots['b']:
        y=.818-(p%dots['size'][0])*.00623;z=3.354-(p//dots['size'][0])*.00603
        g.poly(screen(y-.00229,y+.00229,z-.00225,z+.00225,.047),m['read'])

def coupler(g,m):
    g.rod((.833,0,.72),(-.136,0,.72),.080,m['iron'],16)
    for i in range(6):
        a=.625-i*.069;g.rod((a,0,.72),(a-.044,0,.72),.129,m['seal'],16)
    g.box(-.123,0,.661,.233,.408,.148,m['grim'])
    g.box(-.163,0,.748,.192,.464,.337,m['hub'])
    g.box(-.25,0,.738,.079,.406,.271,m['iron'])
    g.rod((-.263,.086,.744),(-.388,.086,.744),.099,m['hub'],22,.061)
    g.rod((-.342,.084,.747),(-.395,.084,.747),.051,m['iron'],18)
    g.rod((-.282,-.094,.748),(-.295,-.094,.748),.101,m['void'],20)
    g.box(-.176,0,.564,.164,.254,.095,m['seal'])
    g.box(-.21,0,.558,.13,.158,.070,m['board'])
    for sd in [-1,1]:
        for h in [.612,.875]:
            g.rod((-.255,sd*.199,h),(-.282,sd*.199,h),.013,m['chrome'],8)
        g.box(.89,.554*sd,.679,.811,.22,.225,m['seal'])
        g.box(.455,.556*sd,.68,.153,.253,.236,m['iron'])
        g.pipe([(.831,.782*sd,.811),(.587,.716*sd,.645),(.284,.459*sd,.511),(.383,.278*sd,.445),(.756,.201*sd,.609)],.019,m['seal'],9)
        g.box(.214,sd*.894,.821,.169,.237,.227,m['iron'])
        g.box(.124,sd*.894,.821,.064,.233,.196,m['hub'])
        g.box(.085,sd*.931,.821,.034,.083,.178,m['red'])
        from optics import bumpers
        bumpers(g,sd,m)
        g.box(.088,sd*.833,.821,.034,.093,.172,m['seal'])
        for j in range(2):
            g.pipe([(.636,.129*sd,.731-j*.03),(.323,.256*sd,.643-j*.03),(.214,.433*sd,.487-j*.03),(.26,.574*sd,.375-j*.03),(.436,.638*sd,.287-j*.03),(.642,.748*sd,.297-j*.03),(.739,.82*sd,.556-j*.03),(.593,.89*sd,.727-j*.03)],.016,m['void'])
        for i in range(3):g.rod((-.24,sd*(.079-i*.029),.537),(-.281,sd*(.079-i*.029),.537),.011,m['mark'],6)
def cab(m,roots):
    for t,car in [(False,roots[0]),(True,roots[-1])]:
        g=Build();fuselage(g,m);g.bake('车头 | 折面、前风挡、侧围',car)
        g=Build();details(g,m,t);g.bake('灯组 | 雨刷、点阵与行车灯',car)
        g=Build();coupler(g,m);g.bake('前端 | 车钩总成',car,.008)
