from cinema import *
from drive import train,rails
from landscape import land
def arch(m):
    split('25  ·  隔音廊  │  玻璃与环形钢骨')
    g=Build()
    # Four metre curved steel bays interleaved with smaller mullions.
    u=-2.36
    zpanel=material('防护板 · 蓝灰','75818a',.316,.51,.04,.002,3.2)
    ledges=material('隔音廊镀锌雪白','cbd0d1',.36,.57,.16,.001,5.)
    glass=material('青灰玻璃 · 吸声屏','a0b2c2',.112,.92,tint='b9d9e7')
    for sd in [-1,1]:
        y=u+6.26*sd
        g.box(2,y,1.05,3.98,.102,1.832,zpanel)
        for j in range(18):
            g.box(2,y+sd*.069,.33+.088*j,3.97,.04,.029,m['bed'])
        curve=[(6.31,.172),(6.31,1.895),(6.31,3.711),(6.31,5.47),(6.31,6.31)]
        for j in range(1,13):
            a=j*pi/24;curve.append((3.97+2.34*cos(a),6.31+2.34*sin(a)))
        curve.append((0,8.65))
        def fn(x):return [(x,u+sd*yy,z)for yy,z in curve]
        for j,x in enumerate([0,2]):
            for p,q in zip(fn(x),fn(x)[1:]):
                g.beam(p,q,.093,.16,ledges);g.beam((p[0]-.065,*p[1:]),(q[0]-.065,*q[1:]),.033,.25,ledges)
            g.join(fn(x)[1:],fn(x+2)[1:],glass,False,True)
        for j,(yy,zz)in enumerate(curve):
            if j%3 and j>4:continue
            g.box(2,u+sd*yy,zz,4,.078,.065,ledges)
        for y1 in [-.083,.083]:
            g.rod((.21,y+y1,.22),(.21,y+y1,.419),.031,m['iron'],7)
    g.box(0,u,7.26,.167,12.53,.235,ledges)
    g.box(0,u,7.407,.338,12.54,.059,m['steel'])
    g.box(0,u,7.121,.338,12.54,.062,m['steel'])
    for j in (-1,1):
        g.beam((0,u+j*4.68,7.39),(0,u+j*3.543,8.61),.136,.153,m['steel'])
        g.box(0,u+j*6.3,1.686,.302,.238,2.752,ledges)
        g.box(0,u+j*6.3,.349,.551,.325,.325,m['hub'])
    ob=g.bake('圆拱形隔音廊',linkall=False)
    for i in range(-1,24):instance(ob,'弧形吸声屏',(4*i,0,0))
def shrubs():
    # Three verdant banks, clusters of canopy, layered river verges. Reuse linked geometry.
    split('08  ·  光斑与近景林带')
    dense=next(o for o in b.data.objects if o.name=='岛屿阔叶树 · 精细')
    sparse=next(o for o in b.data.objects if o.name=='岛屿阔叶树 · 远景')
    u=rnd.uniform
    for k,(baseY,a,z,n)in enumerate([(-25,-88,286,158),(-62,-290,362,128),(-150,-121,440,159),(53,-220,330,120),(15,-148,241,80)]):
        for j in range(n):
            x=u(a,z);h=sin(x*.05)+.42*sin(x*.17+23.5)
            y=baseY+u(-6,6)*(.58 if k==4 else 1)+h*1.6
            sc=u(.67,1.45)+.12*h
            if k==0 and h<-.59:continue
            if k==4:sc*=.62
            if k==3:sc*=1.36
            if k==0 and x>60 and K=='finale':sc*=1.5
            sx=u(1.09,2.03);sz=u(1.62,3.45)
            instance(dense if k in(0,4)or abs(x)<174 and k==3 else sparse,'沿岸树丛',(x,y,-11.55),None,u(0,2*pi),(sx*sc,sx*sc*u(.9,1.4),sc*sz))
    # Additional varied grasses and reeds between the trackside paths.
    grass=[material('野草 · '+str(j),c,.74,em=.032)for j,c in enumerate(['586d24','99a841','bca14d','88722c','979e39','c1c664','899430'])]
    for i in range(6):
        g=Build()
        for j in range(310):
            x=u(-2.56,2.56);y=u(-.64,.64);h=u(.135,.87)
            a=u(0,6.28);w=u(.026,.108);s=sin(a);c=cos(a);mat=rnd.choice(grass)
            g.poly([(x-w*c,y+w*s,0),(x+w*c,y-w*s,0),(x+.07*c+s*.135,y-.07*s+.135*c,h*.68),(x+s*.29,y+c*.29,h)],mat)
        proto=g.bake('深草原型',linkall=False)
        for j in range(70):
            x=u(-180,251);y=rnd.choice([-9.78,-6.84,3.11,6.44,9.27])+u(-.35,.35)
            instance(proto,'路旁野草',(x,y,-11.55),None,u(-.48,.48),(u(1.,2.21),u(.9,1.14),u(.72,1.34)))
def build(m):
    from polders import weather,barrier,passing
    if K in ('viaduct','running'):weather(m)
    elif K=='finale':daylight(113,14,.276,4.6,-.05,.26,'ffe1bb',2.63)
    elif K=='running':daylight(160,17,.27,4.8,-.26,.26,'ffdfae',2.23)
    else:daylight(25,21,.296,5.05,-.34,.21,'ffe0ac',1.66)
    tr=train(m,-8. if K=='finale'else 0.,25.5)
    rails(m);land(m);shrubs()
    if K in ('viaduct','running'):
        barrier(m)
        from polders import treebelt
        treebelt(m)
    if K=='finale':
        # The cab clears the last mast at the end of the take.
        for o in list(scene.objects):
            if o.name.startswith('接触网支柱'):o.location.x+=8.4
        focus=empty('驾驶室',tr,(.87,.64,2.1))
        camera(lambda t:((-25+7.23*t,15.66-5.57*t,3.19-1.36*t),(6.08-2.19*t,0,1.43),72-7.3*t),tr,3.55,focus,.51)
    elif K=='viaduct':
        camera(lambda t:((-66+19*t,70+9*t,27+13*t),(33.,0,-2.4),42.8),tr,4.2)
    elif K=='running':
        arch(m)
        passing(m,b.data.objects['车厢 1'])
        camera(lambda t:((11.5-5.85*t,2.514+.15*t,1.43+1.071*t),(5.92-5.1*t,1.21,1.849+.41*t),39-8*t,4.72-1.1*t,-3.6+4.78*t),tr,4.7,shutter=.38)
