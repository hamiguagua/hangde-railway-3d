"""Rolled front shell and laminated destination glass for the telephoto cab pass."""
from real import *
from cab import shape,ey,wedge,span,fx
H=3.394
W=ey(H)
L=span(H)
# Stations along half the bonnet crown. Slopes are dz/dy towards the side.
profile=[(.0,3.809,0.),(.454,3.797,-.044),(.84,3.773,-.103),(1.096,3.73,-.255),
    (1.195,3.693,-.476),(1.276,3.649,-.725),(1.337,3.585,-1.39),(1.383,3.495,-2.83),(L,H,-5.25)]
def roof(y):
    y=abs(y)
    for (a,u,p),(c,v,q) in zip(profile,profile[1:]):
        if y<=c:
            t=(y-a)/(c-a);w=1-t
            return u*(1+2*t)*w*w+v*(1+2*w)*t*t+(c-a)*t*w*(p*w-q*t)
    return H
def girth():
    return [(L*i/96,roof(L*i/96)) for i in range(96,-1,-1)]
def bt(a,b,c,d,t):
    s=1-t
    return a*(s**3)+b*(3*t*s*s)+c*(3*t*t*s)+d*(t**3)
def brow(g,m):
    # One smooth surface. The graphite-to-silver break is a material boundary.
    # Increasing U towards the visible side and V over the roof to avoid a polar fan.
    def cross(side,k):
        if k<=42:return shape(side*W*k/42,H)
        v=(k-42)/28
        q=V(shape(side*W,H)).lerp(V(wedge(H,side)),v)
        return tuple(q+V((-1,side,0))*(v*(1-v)*.036))
    def point(k,t):
        s=-1 if k<0 else 1
        x,y,z=cross(s,abs(k))
        q=max(0.,(abs(k)-42)/28)
        target=(abs(k)/42*W if abs(k)<=42 else W+(L-W)*q)
        # A thin black crown, with the silver wing following the outer shoulder.
        peak=roof(target)
        end=1.52+.296*(target/L)**2
        if t>1:
            return lerp(end,2.77,t-1),s*target,peak
        h=peak-z
        handle=.589*h
        hin=min(handle*.49,(end-x)*.335)
        p=bt(x,x+hin,end-.526*(end-x),end,t)
        y0=bt(abs(y),abs(y)-(.032+.025*q)*handle,target,target,t)
        return p,s*y0,bt(z,z+handle,peak,peak,t)
    lines=[i/42 for i in range(43)]+[1.07,1.23,1.52,1.80,2.]
    a=len(g.verts);stride=141
    for j,t in enumerate(lines):
        for k in range(-70,71):
            ix=len(g.verts)
            g.verts.append(point(k,t))
            if j and k>-70:
                # X grows as Z grows, hence reverse normal towards travel at the front.
                g.face([ix-stride-1,ix-1,ix,ix-stride],m['mask'] if -42<k<=42 and t<=1 else m['metal'],True)
    # The very narrow step at the curved tip of the coach sits behind the fairing.
    for sd in [-1,1]:
        pt=[point(70*sd,t)for t in lines]
        g.join(pt,[(x,y-(.009*sd),z-.004)for x,y,z in pt],m['metal'],False,True)
def ac(g,m,x,scale):
    # A rounded intake lip at the forward end of each module, drain pan and folded perimeter.
    hut=scale<.4
    half=2.23*scale
    h=3.903 if hut else 3.973
    w=.63 if hut else .739
    z0=3.827
    film=m['metal']; lip=m['hub'];shadow=m['iron']
    g.box(x,0,3.805,half*1.92,w*1.95,.062,shadow)
    def perimeter(z,off,rad):
        path=[]
        for di,dj,t0 in [(1,1,0.),(-1,1,pi*.5),(-1,-1,pi),(1,-1,1.5*pi)]:
            for j in range(8):
                a=t0+j*pi/14
                path.append((x+di*(half-off-rad)+cos(a)*rad,dj*(w-off-rad)+sin(a)*rad,z))
        return path
    r=.094 if hut else .119
    prev=None
    for z,off in [(3.807,0.),(z0,.0),(h-.043,.031),(h-.019,.05),(h-.006,.073),(h,.112)]:
        loop=perimeter(z,off,r)
        if prev:g.join(prev,loop,film if z>z0 else shadow,True,True)
        prev=loop
    g.poly(prev,film)
    g.pipe(perimeter(h-.022,.052,r),.0068,lip,6)
    g.pipe(perimeter(z0-.003,-.001,r),.0061,m['grim'],6)
    for k in (-1,1):
        for j in range(5):
            g.box(x+half*.395*(j-2),k*w*.96,3.813,.082,.103,.037,m['hub'])
        for j in range(3):
            g.rod((x-half+.157,k*.302-.3+j*.3,h-.003),(x+half-.154,k*.302-.3+j*.3,h-.003),.009,film)
        g.rod((x-.829*half,k*(w+.07),3.784),(x+.872*half,k*(w+.07),3.784),.017,lip,8)
        for j in range(13):
            z=h-.046-0.005*j
            if z<z0+.004:break
            g.box(x-k*(half-.034+.002*j),0,z,.016,1.01,.0038,shadow)
        for i in range(9):
            y=(i-4)*.138
            g.rod((x-k*(half-.051),y,h-.026),(x-k*(half-.037),y,h-.026),.0074,lip,8)
    if hut:
        for k in (-1,1):
            g.box(x,k*.28,h+.003,.845,.423,.013,lip)
            for i in range(-11,12):
                g.box(x+.032*i,k*.28,h+.011,.019,.361,.008,shadow)
        for i in range(3):
            g.rod((x-.1,.252+.17*i,h+.006),(x+.389,.252+.17*i,h+.006),.009,m['metal'],8)
        return
    for s in (-1,1):
        for j in (-1,1):
            q=x+1.139*j
            g.rod((q,s*.3,h-.009),(q,s*.3,h+.012),.252,m['iron'],36)
            for i in range(-8,9):
                g.box(q+.027*i,s*.3,h+.014,.009,.446-.0033*i*i,.009,lip)
        for i in (-1,0,1):
            q=x+1.356*i
            g.box(q,s*(w-.009),h-.094,1.174,.032,.081,shadow)
            for j in range(-9,10):g.box(q+.06*j,s*w,h-.101,.013,.036,.092,lip)
        for q in (-.632,0.,.692):
            g.box(x+q,0,h+.003,.015,1.192,.007,lip)
def plate(m,car):
    smoked=glazing('前窗  │  点阵显示屏夹层','999ca1',.184,.082,'cadedf',.00056,1.07)
    tint=material('前窗  │  控制台蓝色倒影','619bc7',.148,.27,.63,em=.24)
    aluminium=band(shade('面罩拉丝收边','424550',.265,.66),.127,.315,47.3,.000056)
    # A real curved outer pane so that the sky carries over the LEDs.
    g=Build()
    def strip(a,b,lo,hi,off,ma,n=24):
        r1=[shape(lerp(a,b,i/n),lo,off)for i in range(n+1)]
        r2=[shape(lerp(a,b,i/n),hi,off)for i in range(n+1)]
        g.join(r2,r1,ma,False,True)
    strip(.093,.85,3.205,3.375,.051,smoked)
    for h in (3.204,3.374):
        strip(.093,.85,h-.0031,h+.0032,.052,aluminium)
    for a,b in [(.056,.874),(-.79,-.21)]:
        strip(a,b,2.268,2.295,-.031,tint)
        strip(a,b,2.299,2.306,-.031,m['hub'])
    # Fluted acrylic light covers around the round reflectors.
    skin=glazing('前照灯  │  凸面灯罩','d2e1eb',.118,.081,'f3fbff',.00012,4.1)
    diffuser=material('前照灯  │  散射内圈','b9d4db',.186,.21,.381,em=1.472)
    for s in [-1,1]:
        y=.767*s;z=1.575;x=fx(z)+.051*y*y
        def ring(r,off):return [(x-off,y+r*cos(i*pi/32),z+r*sin(i*pi/32))for i in range(64)]
        g.join(ring(.089,.077),ring(.078,.087),diffuser)
        for k in range(10):
            def skinring(i):
                t=pi/2*(.996-i/10.)
                return ring(.096*cos(t),.082+.028*sin(t))
            g.join(skinring(k),skinring(k+1),skin,True,True)
        g.join(ring(.097,.077),ring(.093,.083),aluminium)
        # The ribbed area behind the two narrow running boards.
        for j in range(6):
            h=.543+j*.0515
            g.box(.27,.933*s,h,.017,.207,.014,m['hub'])
    g.bake('前窗夹层、信号灯透镜与日行灯散射环',car)
def finaltouch(m):
    split('16  ·  一体成型面罩与灯罩')
    car=b.data.objects['车厢 1']
    plate(m,car)
    observer(m,car)
    if K!='hero':return
    mtval(m['read'],'Emission Strength',.844)
    mtval(m['read'],'Emission Color',col('ff3a1a'))
    mtval(m['hot'],'Emission Strength',18.163)
    mtval(m['led'],'Emission Strength',1.38)
    nt=m['front'].node_tree
    ramp=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
    ramp.inputs[2].default_value=.338
    ramp.inputs[1].default_value=.988-.338
    pane=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
    pane.inputs[0].default_value=col('abb6b2')
    from patina import smears
    smears(m['metal'],.118,7.23,'756863')
    smears(m['hub'],.265,6.28,'8b775d')
    smears(m['iron'],.293,3.98,'624f3c')
    smears(m['mask'],.093,6.13,'605855')
    for child in car.children:
        if child.type=='LIGHT'and child.name.startswith('驾驶舱天光'):child.data.energy*=1.56
def observer(m,car):
    if opt('staff','')=='pair':
        from driver import crew
        shift=empty('司机室  │  添乘人员座椅',car)
        g=Build()
        crew(g,m,shift,True)
        g.bake('添乘人员  │  反光背心',shift)
        shift.rotation_euler.z=-.143
        shift.location=(.075,{'head':-.861,'arrival':-.647}.get(K,-.879),-.032)
        for c in shift.children:
            if c.name.startswith('值乘司机'):c.name='添乘人员  │  防护用品'
