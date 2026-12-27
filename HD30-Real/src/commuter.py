"""Unbranded road vehicle for the campus crossing, facing along local X."""
from real import *
def cubic(x,seq):
    if x<=seq[0][0]:return seq[0][1]
    if x>=seq[-1][0]:return seq[-1][1]
    for i in range(len(seq)-1):
        a,u=seq[i];b,v=seq[i+1]
        if x<=b:
            p,r=seq[max(0,i-1)];q,s=seq[min(len(seq)-1,i+2)]
            t=(x-a)/(b-a);w=1-t
            return u*w*w*(1+2*t)+v*t*t*(1+2*w)+(b-a)*w*t*((v-r)/(b-p)*w-(s-u)/(q-a)*t)
def sheet(g,grid,material,flip=False,cut=None):
    start=len(g.verts);n=len(grid[0])
    for j,line in enumerate(grid):
        assert len(line)==n
        for i,v in enumerate(line):
            k=len(g.verts);g.verts.append(v)
            if j*i:
                if cut and cut(j,i,v):continue
                face=(k-n-1,k-1,k,k-n)
                g.face(face[::-1] if flip else face,material,True)
def sedan(m):
    root=empty('校内通行  │  小客车')
    length=(Z-A)/25;v=6.78
    anim(root,lambda t:dict(location=(-16.92+t*length*v,15.9+.066*sin(t*2.55),-.0615),rotation_euler=(.0027*sin(t*12),.0014*cos(t*15.7),.006*cos(t*2.55))))
    lacquer=band(shade('车漆  │  石墨灰蓝','8b9098',.218,.498,.753),.138,.22,31.5,.00014)
    # thin laminated coloured glazing with an actual cabin behind
    win=glazing('轿车  │  隔热玻璃','475468',.455,.055,'868984',.00046,1.761)
    trim=shade('窗框  │  乌钢','11151a',.297,.508,.27)
    rubber=band(shade('轮胎  │  侧壁','1d1e1f',.628,.061),.384,.69,34.7,.00015)
    liner=shade('轮拱内衬','101113',.846,.0)
    chrome=shade('边条  │  铝合金','aeaeaa',.174,.859,.45)
    rim=shade('拉丝轮毂','a0a2a5',.247,.717,.23)
    dark=shade('卡钳与辐条','383735',.259,.742,.132)
    seats=shade('头枕与座椅','302a2a',.765)
    head=emit('近光灯冷白','dbf1ff',2.427)
    red=emit('红色尾灯','f1311a',.791)
    warm=emit('示宽灯','ed8731',1.618)
    plate=shade('新能源号牌底色','68bfa6',.32,.27)
    front=2.368;rear=-2.324
    def girth(x):
        return cubic(x,[(rear,.691),(-2.17,.847),(-1.86,.922),(-1.48,.94),(-.601,.924),(.5,.926),(1.413,.944),(1.99,.904),(2.239,.832),(front,.62)])
    def shoulder(x):
        return cubic(x,[(rear,.865),(-1.861,.94),(-1.58,.951),(-.98,.931),(.315,.898),(1.108,.873),(1.627,.849),(2.124,.75),(front,.651)])
    def centre(x):
        return cubic(x,[(rear,.941),(-2.06,.987),(-1.78,1.051),(-1.48,1.163),(-1.016,1.362),(-.557,1.473),(.193,1.459),(.469,1.403),(.812,1.173),(1.274,.943),(1.632,.887),(2.16,.797),(front,.698)])
    def curb(x):
        return .193+.008*sin(4*x)+max(0,abs(x)-1.962)*.224
    def arch(x):
        t=abs(abs(x)-1.454)
        return max(curb(x),.331+sqrt(max(0.,.386**2-t**2))if t<.386 else .338-2.98*(t-.386))
    def side(x,z,d=0):
        h=shoulder(x);t=min(1.,max(0.,(z-.192)/(h-.192)))
        return girth(x)-.061*(1.-t)**2-.011*t+.012*sin(pi*t*1.5)+.008*sin(t*3*pi)+d
    def point(x,k,t,d=0):
        q=lerp(arch(x),shoulder(x),t)
        return (x,k*side(x,q,d),q)
    def crown(x,t,up=0):
        sh=shoulder(x);h=centre(x)
        fraction=max(0.0,min(1.,(h-sh-.067)/.314))
        w=side(x,sh)*(.984-.183*fraction)
        return x,t*w,lerp(h,sh+(h-sh)*.81,t*t)+up
    def glass(x,k,t,d=0):
        a=V(point(x,k,1));b=V(crown(x,k))
        return tuple(a.lerp(b,t)+V((0,k*(d+.014*4*t*(1-t)),.009*4*t*(1-t))))
    g=Build();ax=[lerp(rear,front,i/186) for i in range(187)]
    def part(a,b,n=12):return [lerp(a,b,i/n)for i in range(n+1)]
    for k in [-1,1]:
        sheet(g,[[point(x,k,t) for t in part(0,1,12)] for x in ax],lacquer,k>0)
        def side_open(j,i,p):
            u=(i-.5)/17.
            x=.5*(ax[j-1]+ax[j])
            return .071<u<.947 and (-1.623+.329*u**1.36<x<-.287-.021*u or -.175+.017*u<x<1.065-.54*u**1.115)
        sheet(g,[[glass(x,k,t)for t in part(.0,1.,17)]for x in ax],lacquer,k>0,side_open)
        # Inset side windows, rubber gasket, sealing strips, front and rear quarter lights.
        for x0,x1,left,right in [(-1.65,-.273,.329,.021),(-.196,1.086,.017,.54)]:
            for offset,st,h0,h1,ma in [(.004,0,.021,.979,trim),(.009,.018,.079,.932,win)]:
                grid=[]
                for xstep in part(0,1,44):
                    path=[]
                    for t in part(h0,h1,12):
                        x=lerp(x0+st+left*t**1.36,x1-st-right*t**1.115,xstep)
                        path.append(glass(x,k,t,offset))
                    grid.append(path)
                sheet(g,grid,ma,k>0,(lambda j,i,v:1<j<44 and 1<i<12) if ma==trim else None)
        for s in [.061,.946]:
            g.pipe([glass(x,k,s,.014)for x in part(-1.618+.283*s,1.069-.517*s,33)],.0091,chrome,7)
        g.pipe([glass(-1.315+.153*s,k,s,.014)for s in part(.011,.966,9)],.011,trim,7)
        g.pipe([point(x,k,.018,.007) for x in ax],.019,trim)
        g.pipe([point(x,k,.973,.003)for x in ax],.0063,chrome)
        g.pipe([point(x,k,.104,.012) for x in part(-1.,.97,15)],.012,chrome)
        for x1 in [-1.32,-.252,1.036]:
            g.pipe([point(x1+.054*t-.071*t*t,k,t,.004)for t in part(0.,1.,22)],.0052,trim,5)
        for x1 in [-1.059,.004]:
            z=.802
            y=k*side(x1,z,.005)
            ball(g,(x1,y,z),(.111,.014,.019),trim,14,6)
            g.rod((x1-.074,y+k*.013,z),(x1+.078,y+k*.012,z),.0112,chrome,8)
        q=glass(.788,k,.152,.0)
        g.rod(q,(.786,k*1.041,.995),.031,trim,8,.022)
        ball(g,(.776,k*1.053,1.018),(.101,.112,.059),lacquer,16,10)
        ball(g,(.71,k*1.049,1.017),(.027,.087,.041),trim,12,7)
        for xp in [-1.454,1.454]:
            # Arches in the sheet follow the tyre cutouts, with a dark lining behind.
            arc=[point(x,k,.0)for x in part(xp-.465,xp+.465,44)]
            g.pipe(arc,.017,trim,7)
            g.join(arc,[(x,k*.62,z+.008)for x,y,z in arc],liner,False,True)
            g.rod((xp,k*.624,.342),(xp,k*.697,.342),.385,liner,30)
        for x1 in [2.11,-2.126]:
            fwd=x1>0
            xf=front if fwd else rear
            name=head if fwd else red
            for h1,s1,m1 in [(.015,.038,trim),(.028,.018,name)]:
                g.pipe([point(x,k,.805+h1,.014)for x in part(x1-.071 if fwd else x1+.014,xf,18)],s1,m1)
            g.pipe([(xf+.015*(1 if fwd else -1),k*y,shoulder(xf)-.067+.033*y)for y in part(.14,.614,11)],.021,name,10)
            if fwd:g.pipe([(2.354,k*.447,.363),(2.354,k*.582,.381)],.009,head)
            else:g.rod((-2.344,k*.001,.826),(-2.344,k*.37,.817),.014,red)
    def screen_open(j,i,p):
        u=abs((i-.5)/13.-1.)
        x=.5*(ax[j-1]+ax[j])
        return u<.962 and ((.479<x<1.226)or(-1.826<x<-.954))
    sheet(g,[[crown(x,t)for t in part(-1,1,26)]for x in ax],lacquer,False,screen_open)
    for x1,x2 in [(.466,1.255),(-1.854,-.937)]:
        for offset,st,ma in [(.004,.0,trim),(.008,.024,win)]:
            sheet(g,[[crown(x,t,offset)for t in part(-.977+st,.977-st,26)]for x in part(x1+st,x2-st,32)],ma,False,(lambda j,i,p:1<j<32 and 1<i<26)if ma==trim else None)
        for j in range(2):
            x=x2-.046-j*.063
            g.pipe([crown(x+.038*t,t+.009*j,.016)for t in part(-.91+j*.86,.055+j*.864,10)],.008,trim,6)
    sheet(g,[[crown(x,t,.007)for t in part(-.819,.819,16)]for x in part(-.917,.358,33)],trim)
    for k in [-1,1]:
        xf=front if k>0 else rear
        w=side(xf,shoulder(xf))
        points=[point(xf,-1,t)for t in part(0.,1.,12)]+[crown(xf,t)for t in part(-1,1,16)]+[point(xf,1,t)for t in part(1.,0.,12)]
        g.poly(points,lacquer)
        if k>0:
            g.box(xf+.006,0,.386,.028,1.213,.166,trim)
            for i in range(4):g.box(xf+.021,0,.344+.028*i,.013,1.064,.009,dark)
        g.box(xf+.031*k,0,.506,.04,.47,.161,trim)
        g.box(xf+.054*k,0,.506,.012,.437,.133,plate)
        for i in range(-3,4):
            g.box(xf+.061*k,.052*i,.512,.006,.026,.058,dark)
    g.box(0,0,.242,4.39,1.47,.11,liner)
    # Dash, parcel shelf, seats, headrests and a faint driver shape seen through laminated glass.
    g.box(.943,0,.852,.706,1.683,.131,trim)
    g.box(-1.396,0,.841,.735,1.577,.151,seats)
    g.box(0,0,.413,2.476,1.614,.234,liner)
    for x in (-.992,-.141):
        for k in [-1,1]:
            g.box(x,k*.399,.772,.174,.536,.579,seats,(0,-.17,0))
            ball(g,(x-.087,k*.393,1.142),(.099,.214,.121),seats,12,8)
    ball(g,(.184,.456,1.208),(.114,.112,.134),seats,12,8)
    ball(g,(.098,.456,.978),(.173,.239,.271),trim,12,8)
    # Components attached to each corner have independent moving tyres and brake hardware.
    g.bake('校园小客车  │  冲压车身、车窗与大灯',root)
    for s in [-1,1]:
        for k in [-1,1]:
            wh=Build()
            def circ(y,r):return [(r*cos(j*pi/28),k*y,r*sin(j*pi/28))for j in range(56)]
            section=[(.068,.222),(.105,.267),(.093,.316),(.073,.335),(-.082,.335),(-.114,.312),(-.122,.223),(.071,.219)]
            for a,b in zip(section,section[1:]):wh.join(circ(*a),circ(*b),rubber,True,True)
            wh.join(circ(.076,.239),circ(.082,.214),rim,True,True)
            wh.rod((0,k*.028,0),(0,k*.071,0),.221,dark,36)
            wh.rod((0,k*.07,0),(0,k*.085,0),.064,rim,18)
            for i in range(10):
                q=i*pi/5
                wh.beam((.054*cos(q),.071*k,.054*sin(q)),(.215*cos(q+.221),.079*k,.215*sin(q+.221)),.019,.027,rim)
                if i%2==0:wh.rod((.044*cos(q),.083*k,.044*sin(q)),(.044*cos(q),.091*k,.044*sin(q)),.008,trim,8)
            o=wh.bake('轮圈与制动盘',root,location=(s*1.454,k*.811,.336))
            anim(o,lambda t:dict(rotation_euler=(0,t*v*length/.335,0)),range(A-2,Z+3))
    return root
