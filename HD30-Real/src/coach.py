from railcore import *
def span(z):
    if z<=1.61:return 1.507+(z-1.61)*.049
    return 1.507-(z-1.61)*.055
def wall(x,z,sd=1,depth=0):
    return (x,(span(z)+depth)*sd,z)
def around(pts,sd,d):
    return [wall(x,z,sd,d)for x,z in pts]
def shrink(pts,f=1,fx=None,fz=None):
    mid=sum((V(x)for x in pts),V((0.,0.)))/len(pts)
    return [(mid.x+(x-mid.x)*(fx or f),mid.y+(y-mid.y)*(fz or f)) for x,y in pts]
def panel(g,a,z,l,h,mt,sd,dp=0):
    if z<=a+.00001 or h<=l:return
    ind=[l,h] if not l<1.61<h else [l,1.61,h]
    for l,h in zip(ind,ind[1:]):
        g.poly(around([(a,l),(z,l),(z,h),(a,h)],sd,dp),mt)
def sidewalls(g,left,right,sd,m,lw=.905,hi=3.394,dp=0):
    for u,q,t in [(.905,1.605,'shell'),(1.605,1.892,'strip'),(1.892,3.277,'ink'),(3.277,3.36,'shell'),(3.36,3.394,'metal')]:
        panel(g,left,right,max(u,lw),min(q,hi),m[t],sd,dp)
def outline(g,pts,sd,m,d=.015,th=.008):
    p=[]
    for a,c in zip(pts,pts[1:]+pts[:1]):
        p.append(wall(*a,sd,d))
        if (a[1]-1.61)*(c[1]-1.61)<0:p.append(wall(a[0]+(c[0]-a[0])*(1.61-a[1])/(c[1]-a[1]),1.61,sd,d))
    g.pipe(p+[p[0]],th,m,6)
def window(g,sd,m):
    half=1.407
    for a,z in [(-half,-.967),(.967,half)]:sidewalls(g,a,z,sd,m)
    sidewalls(g,-.967,.967,sd,m,.905,2.005)
    sidewalls(g,-.967,.967,sd,m,3.094,3.394)
    out=rr(0,2.55,2.010,1.158,.131,6)
    a=rr(0,2.550,1.936,1.096,.105,6)
    z=rr(0,2.55,1.882,1.041,.085,6)
    g.join(around(out,sd,.002),around(a,sd,.018),m['mask'])
    g.join(around(a,sd,.018),around(z,sd,.007),m['seal'])
    g.join(around(z,sd,.007),around(z,sd,-.032),m['ink'])
    g.poly(around(z,sd,-.032),m['wglass'])
    panel(g,-.037,.037,1.205,1.283,m['red'],sd,.007)
    panel(g,-.014,.014,1.23,1.250,m['shell'],sd,.008)
    for k in [-1,1]:
        g.box(k*1.33,sd*1.344,2.35,.057,.07,1.87,m['ceiling'])
def rooftop(g,m,a,z):
    sect=[(span(3.394),3.394),(1.383,3.495),(1.337,3.585),(1.276,3.649),(1.195,3.693),(1.096,3.73),(.84,3.773),(.454,3.797),(0.,3.809)]
    if opt('nose','')=='loft':
        from noseform import girth
        sect=girth()
    sect+=[(-x,y) for x,y in sect[:-1][::-1]]
    g.join([(a,y,h) for y,h in sect],[(z,y,h) for y,h in sect],m['metal'],False,True)
    for sd in [-1,1]:
        for k in range(3):
            g.box((a+z)*.5,sd*(.829+.076*k),3.787-.010*k,z-a,.027,.013,m['hub'])
        g.box((a+z)*.5,sd*1.39,3.38,z-a,.021,.020,m['hub'])
def cooler(g,m,x,scale=1):
    if opt('nose','')=='loft':
        from noseform import ac
        return ac(g,m,x,scale)
    g.box(x,0,3.827,4.62*scale,1.49,.108,m['iron'])
    g.box(x,0,3.934,4.44*scale,1.466,.122,m['metal'])
    for t in (-1,1):
        g.box(x+2.22*t*scale,0,3.895,.4,1.466,.105,m['metal'],M.Rotation(.32*t,3,'Y'))
        for j in [-1,0,1]:
            q=x+1.38*j*scale
            g.box(q,t*.74,3.919,1.10*scale,.015,.088,m['void'])
            for i in range(-7,8):g.box(q+i*.071*scale,t*.751,3.915,.014,.014,.089,m['hub'])
        for j in [-1,1]:
            q=x+1.32*j*scale
            g.rod((q,t*.315,3.99),(q,t*.315,4.009),.266,m['seal'],24)
            for i in range(-4,5):
                g.box(q+i*.052,t*.315,4.011,.013,.50-.018*i*i,.009,m['iron'])
def interior(g,m,first,last,doors):
    middle=(first+last)/2;length=last-first
    g.box(middle,0,1.045,length,2.905,.13,m['floor'])
    g.box(middle,0,3.427,length,2.805,.051,m['ceiling'])
    for sd in [-1,1]:
        g.box(middle,sd*.907,3.363,length,.196,.023,m['lit'])
        for j1 in range(len(doors)-1):g.box(doors[j1]+2.28,sd*1.31,1.198,2.88,.093,.172,m['ceiling'])
        g.rod((first,sd*.696,3.003),(last,sd*.696,3.003),.021,m['hub'])
        for c in doors:
            for t in [-1,1]:
                g.box(c+t*.877,sd*1.310,2.22,.086,.13,2.2,m['ceiling'])
                g.pipe([(c+.932*t,sd*yy,zz)for yy,zz in [(1.27,1.545),(1.06,1.711),(.987,1.863),(.987,2.421),(1.095,2.619),(1.273,2.699)]],.019,m['chrome'],9)
                for j1 in range(13):
                    g.box(c+.832*t,sd*1.27,1.224+j1*.129,.021,.15,.041,m['mark'],(sd*.42,0,0))
            g.box(c,sd*1.192,3.198,1.666,.083,.185,m['ceiling'])
            g.box(c,sd*1.144,3.198,1.604,.01,.12,m['display'])
        for c in doors[:-1]:
            x=c+2.28
            g.box(x,sd*1.332,1.563,2.735,.062,.767,m['ceiling'])
            g.box(x,sd*1.144,1.559,2.547,.497,.092,m['seat'])
            g.box(x,sd*1.355,1.767,2.545,.056,.415,m['seat'],M.Rotation(-sd*.09,3,'X'))
            for j in range(6):
                a=x+(j-2.5)*.412
                g.box(a,sd*1.129,1.608,.34,.39,.015,m['seat'])
                g.rod((a,sd*.696,3.008),(a,sd*.696,2.88),.011,m['seal'],6)
                grip=rounded([(a-.019,2.886),(a+.019,2.886),(a+.116,2.781),(a+.062,2.745),(a-.062,2.745),(a-.116,2.781)],.047,3)
                g.pipe([(b1,sd*.696,c1)for b1,c1 in grip+grip[:1]],.014,m['mark'],7)
    for k in range(4):
        x0=doors[k]+2.28
        for sd in (-1,1):
            g.pipe([(x0,sd*yy,zz)for yy,zz in [(0,1.11),(0,1.35),(.137,1.541),(.137,2.781),(.089,2.941),(0,3.01),(0,3.394)]],.021,m['chrome'],9)
            g.box(x0,sd*1.301,3.152,2.7,.116,.132,m['ceiling'])
            for t in (-1,1):
                g.box(x0+1.1*t,sd*1.275,2.436,.152,.025,.214,m['red'])
    for i in range(int(length/.61)):
        g.box(first+.434+i*.61,0,3.39,.283,.283,.024,m['lit'],M.Rotation(pi*.25,3,'Z'))
    g.box(last-.105,0,2.27,.09,2.85,2.32,m['ceiling'])
    g.box(last-.189,0,2.18,.09,1.36,1.92,m['grim'])
def pantograph(m,parent,pos,direction):
    g=Build()
    for sd in (-1,1):
        g.box(0,sd*.481,3.858,1.62,.128,.113,m['iron'])
        for u in [-.62,.62]:
            g.rod((u,sd*.481,3.865),(u,sd*.481,4.044),.041,m['seal'])
            for j in range(4):
                h=3.9+.035*j;g.rod((u,sd*.481,h),(u,sd*.481,h+.017),.092,m['insul'],10)
        g.box(0,sd*.435,4.076,1.49,.165,.084,m['grim'])
        g.rod((-.50,sd*.378,4.15),(.404,sd*.302,4.69),.042,m['red'],10)
        g.rod((.40,sd*.295,4.69),(-.71,sd*.135,5.071),.029,m['red'],10)
        g.rod((.09,sd*.26,4.156),(.627,sd*.224,4.622),.023,m['iron'])
        g.rod((.627,sd*.224,4.622),(-.746,sd*.16,5.026),.018,m['red'])
        for u in [-.83,-.59]:
            g.pipe([(u,sd*.5,5.10),(u,sd*.735,5.087),(u,sd*.942,4.966)],.016,m['iron'])
    for x,z in ((-.50,4.15),(.405,4.69),(-.712,5.04)):
        g.rod((x,-.412,z),(x,.412,z),.044,m['red'],12)
    for u in [-.83,-.59]:
        g.box(u,0,5.105,.056,1.367,.03,m['void'])
        g.box(u,0,5.125,.046,1.342,.012,m['chrome'])
    o=g.bake('红色单臂受电弓 | 5.131 m',parent,location=(pos,0,0))
    if direction<0:o.rotation_euler.z=pi
def number(g,m,s,origin,sd):
    # seven-segment industrial number at the cab door
    seg={'0':'abcedf','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abfgcd'}
    for i,l in enumerate(s):
        x=origin-sd*(i-2.5)*.072;z=1.425
        pts={'a':(-.021,.055,.021,.055),'b':(.021,.055,.021,0),'c':(.021,0,.021,-.055),'d':(-.021,-.055,.021,-.055),'e':(-.021,0,-.021,-.055),'f':(-.021,0,-.021,.055),'g':(-.021,0,.021,0)}
        for u in seg[l]:
            a,q,c,d=pts[u]
            g.rod(wall(x-sd*a,z+q,sd,.007),wall(x-sd*c,z+d,sd,.007),.005,m['grim'],5)
def coaches(m,roots):
    g=Build();f=Build()
    for sd in [-1,1]:
        window(f,sd,m)
    from plugs import doorbuilder
    doors=doorbuilder(m)
    win=f.bake('客窗原型',linkall=False)
    for j,car in enumerate(roots):
        lead=j in [0,3]
        a,z=(2.77,23.612) if lead else (.46,22.34)
        ds=[(4.202 if lead else 2.28)+i*4.56 for i in range(5)]
        outer=Build();inner=Build();rf=Build()
        for sd in [-1,1]:
            sidewalls(outer,a,ds[0]-.873,sd,m)
            sidewalls(outer,ds[-1]+.873,z,sd,m)
            if lead:
                from real import sign
                code=sign('100201'if j==0 else '100204',wall(3.036,1.432,sd,.006),.427,.105,m['grim'],'arial.ttf','back' if sd==1 else 'front',.002,par=car)
                code.rotation_euler.x+=.049
            for x in [z-.29] if lead else [a+.264,z-.29]:
                panel(outer,x-.004,x+.004,.917,3.379,m['iron'],sd,.003)
                panel(outer,x-.06,x+.06,1.325,1.385,m['hub'],sd,.006)
        for i,q in enumerate(ds):
            doors(j,i,q,car)
            if i!=4:instance(win,'车身 | 客窗 %d'%(i+1),(q+2.28,0,0),car)
        rooftop(outer,m,a,z)
        for x in ([8.403,18.353] if lead else [6.88,16.01]):cooler(rf,m,x)
        if lead:cooler(rf,m,3.766,.254)
        if not lead:
            pantograph(m,car,1.9 if j==1 else 20.9,1 if j==1 else -1)
        interior(inner,m,a,z,ds)
        outer.box((a+z)/2,0,.924,z-a,2.891,.094,m['iron'])
        for x in ([z]if lead else[a,z]):outer.box(x,0,2.242,.084,2.814,2.665,m['iron'])
        outer.bake('结构 | 银白车体与黄腰线',car)
        inner.bake('内装 | 黄座、吊环、灯阵',car,bevel=.004)
        rf.bake('车顶 | 空调与进气栅',car,bevel=.004)
    for i,x in enumerate([24.072,46.872,69.672]):
        g=Build();g.box(0,0,2.29,.873,2.741,2.645,m['void'])
        for j in range(9):
            r=(j-4)*.084
            g.box(r,0,2.301,.035,2.784,2.727,m['grim'])
        g.box(0,0,.842,1.107,1.06,.181,m['iron'])
        g.bake('风挡 | 贯通道 %d'%(i+1),roots[0].parent,.008,location=(x,0,0))
