from cinema import *
from nature import botanics
def rampfield(mat,vals,w=1.22,scale=(1,1,1),rough=.585,distort=.375,detail=5):
    nt=mat.node_tree;bs=nt.nodes['Principled BSDF']
    tc=nod(nt,'TexCoord');mp=nod(nt,'VectorMath',operation='MULTIPLY');mp.inputs[1].default_value=scale
    link(nt,tc,'Object',mp,0)
    n=nod(nt,'TexNoise');link(nt,mp,0,n,0);val(n,'Scale',w);val(n,'Detail',detail);val(n,'Roughness',rough);val(n,'Distortion',distort)
    ch=nod(nt,'ValToRGB');link(nt,n,'Fac',ch,0)
    e=ch.color_ramp.elements
    for i,(pos,co)in enumerate(vals):
        cur=e[i]if i<2 else e.new(pos)
        cur.position=pos;cur.color=col(co)
    link(nt,ch,'Color',bs,'Base Color')
    for i,q in enumerate((tc,mp,n,ch)):q.location=(-1420+330*i,610)
    return mat
def water(name='水面',z=0,sz=2150,hue='325759',animated=True,scale=1.,wind=.8,rough=.1,xy=(0,0),rot=0,nearfield=0):
    split('44  ·  水系与倒影')
    mt=material('水体 │ '+name,hue,rough,.34,.346)
    mtval(mt,'IOR',1.333);mtval(mt,'Coat IOR',1.33);mtval(mt,'Coat Roughness',rough*.72)
    nt=mt.node_tree;p=nt.nodes['Principled BSDF']
    tc=nod(nt,'TexCoord')
    # Layer travelling capillary ripples onto a displaced surface.
    last=None
    for j,(scale_x,scale_y,height,velocity,angle)in enumerate([(1.52,4.71,.011*wind,.433,.183),(.318,.936,.024*wind,.922,-.271),(7.3,19.2,.0027*wind,.109,.073)]):
        mp=nod(nt,'Mapping');link(nt,tc,'Object',mp,0)
        mp.inputs['Rotation'].default_value[2]=angle+rot
        mp.inputs['Scale'].default_value=(scale_x/scale,scale_y/scale,1)
        if animated:
            for k in (A,Z):
                mp.inputs['Location'].default_value=(.122*velocity*(k-A)/25,velocity*(A-k)/25,0)
                mp.inputs['Location'].keyframe_insert('default_value',frame=k)
            linear(nt)
        n=nod(nt,'TexNoise');link(nt,mp,0,n,0);val(n,'Scale',1.);val(n,'Roughness',.545);val(n,'Detail',2.5);val(n,'Distortion',.12)
        bn=nod(nt,'Bump');val(bn,'Distance',height*scale);val(bn,'Strength',.75)
        link(nt,n,0,bn,'Height')
        if last:link(nt,last,0,bn,'Normal')
        last=bn
        for i,k in enumerate((mp,n,bn)):k.location=(-1500+383*i,-415*j)
    link(nt,last,'Normal',p,'Normal');link(nt,last,'Normal',p,'Coat Normal')
    tc.location=(-1750,0)
    # Optical Fresnel term is stronger on the horizon.
    lw=nod(nt,'LayerWeight');val(lw,'Blend',.37)
    mul=nod(nt,'Math',operation='MULTIPLY_ADD');mul.inputs[1].default_value=.694;mul.inputs[2].default_value=.19
    if K=='tiaoxi':
        mul.inputs[1].default_value=.327;mul.inputs[2].default_value=.116;mtval(mt,'Coat Weight',.18)
    if K=='city':
        mul.inputs[1].default_value=.531;mul.inputs[2].default_value=.11;mtval(mt,'Coat Weight',.231)
    link(nt,lw,'Facing',mul,0);link(nt,mul,0,p,'Metallic')
    lw.location=(-772,395);mul.location=(-392,402)
    if nearfield:
        n0,n1=(318,468) if K=='lake' else ((202,512) if K=='tiaoxi' else (226,274))
        nn,mm=np.meshgrid(np.linspace(-1,1,n0),np.linspace(-1,1,n1))
        X=nearfield*nn*(.36+.64*np.abs(nn)**1.3)+xy[0]
        Y=nearfield*mm*(.36+.64*np.abs(mm)**1.3)+xy[1]
        if K=='lake':
            # Resolve the boat wake to 17 cm, then coarsen below the distant treeline.
            X=nearfield*nn*(.338+2.49*np.abs(nn)**2.14)+xy[0]
            v=np.linspace(0,1,n1)[:,None]
            Y=-12.+99.*v+215.*np.maximum(0.,(v-.813)/.187)**3.18+np.zeros_like(X)
            X=X+.56*np.sin(.166*Y)
        if K=='wetland':
            X=13.8*nn*(.371+.629*np.abs(nn)**1.285)
            Y=106.+16.*mm+21.378*np.minimum(0.,mm)**3
        if K=='tiaoxi':
            X=-30.+nn*42.6
            Y=-36.+mm*247.
            X=X-128*np.sin(np.minimum(pi,np.maximum(0.,-Y-54.)*.00501))**2-81*np.sin(np.minimum(pi/2,np.maximum(0.,-Y-54.)*.00185))**2
        geo=b.data.meshes.new(name)
        t=np.arange(n0*n1).reshape((n1,n0))[:-1,:-1].reshape(-1,1)
        faces=t+np.array([0,1,n0+1,n0])
        rng=np.random.default_rng(5210)
        waves=[]
        for i in range(10):
            a=rng.uniform(-1,1)+rot
            w=rng.uniform(1.16,5.5)*scale;f=2*pi/w
            waves.append((rng.uniform(.00087,.0036)*w*wind,f*(np.sin(a)*X+np.cos(a)*Y)+rng.uniform(0,6.28),math.sqrt(9.81*f)))
        def points(t):
            H=z+sum(h*np.sin(ang+v*t)for h,ang,v in waves)
            if K=='lake':
                radial=np.sqrt((X-1.65)**2+Y**2)
                H+=.0097*np.cos(radial*12.14-t*9.367)*np.exp(-.853*radial)
                stern=X-(-10.947+1.192*t)
                side=np.abs(Y-65.25)
                e=side-.285+stern*.277
                wake=.035*np.sin(e*8.914+np.sin(stern*.368))*np.exp(-.748*e**2-.0143*stern**2)
                H+=wake*np.clip(.48-stern*.35,0,1)
                H=H*np.clip((303-Y)/107,0,1)
            if K=='wetland':
                for x0,y0,k in [(1.52,107.057,8.21),(-1.342,105.729,6.03),(.27,104.35,7.46),(-1.83,99.83,3.14)]:
                    distance=np.sqrt((X-x0)**2+(Y-y0)**2)
                    H+=.0012*np.cos(distance*28.61-t*k)*np.exp(-distance*2.256)
                r=np.sqrt(((X+2.26)*.376)**2+(Y-81.49)**2)
                H+=.0141*np.sin(8.431*r-5.191*t)*np.exp(-r*.52)
                transition=np.clip((Y-69.)*.199,0.,1.)*np.clip((13.67-np.abs(X))*.597,0.,1.)
                H=z-.083+(H-z+.083)*transition
            if K=='tiaoxi':
                # Bow wave and diverging stern wake follow the ship's actual displacement.
                boatY=40.71+5.8*t*25/(Z-A)
                x0=X+30.11;y0=Y-boatY
                dx=np.abs(x0*.99899+y0*.044985);dy=y0*.99899-x0*.044985
                f=np.clip((24.-dy)*.266,0.,1.)
                at=dx-4.842+.283*(dy-16.)
                H+=.083*np.cos(4.96*at)*np.exp(-.067*at**2)*np.exp(-.000811*(dy-13.)**2)*f
                st=dx-4.63+.197*(dy+17.)
                H+=.073*np.cos(3.324*st)*np.exp(-.0859*st**2)*np.exp(-.00067*(dy+25.)**2)*np.clip((-14.-dy)*.281,0.,1.)
                H+=.063*np.sin(5.32*dy+t*8.52+np.cos(1.41*dx))*np.exp(-.0761*dx**2-.00346*(dy+25.)**2)
                blend=np.clip((245.21-np.abs(Y+36.))*.043,0.,1.)
                H=z-.083+(H-z+.083)*blend
            return np.column_stack((X.flatten(),Y.flatten(),H.flatten())).astype('f').flatten()
        geo.vertices.add(n0*n1);geo.vertices.foreach_set('co',points(0))
        geo.loops.add(faces.size);geo.loops.foreach_set('vertex_index',faces.astype('i').flatten())
        geo.polygons.add(len(faces));geo.polygons.foreach_set('loop_start',np.arange(0,faces.size,4,dtype='i'))
        geo.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
        geo.materials.append(mt)
        geo.update(calc_edges=True)
        obj=b.data.objects.new(name,geo);rc.deck.objects.link(obj)
        loc=obj.shape_key_add(name='初始波面',from_mix=False)
        for f in range(A+4,Z+5,4):
            sh=obj.shape_key_add(name='重力波 %d'%f,from_mix=False)
            sh.data.foreach_set('co',points((f-A)/25))
            for j in (-1,0,1):sh.value=1. if j==0 else 0.;sh.keyframe_insert(data_path='value',frame=f+4*j)
        linear(obj.data.shape_keys)
    g=Build();g.poly([(-sz,-sz,z-.079),(sz,-sz,z-.079),(sz,sz,z-.079),(-sz,sz,z-.079)],mt);g.bake('远水 │ '+name)
    return mt
def hills(floor=0,hz='b8c7d3',depth=1420,strength=1.2,levels=None,heights=1,seed=107):
    split('49  ·  远山与空气透视')
    if levels is None:levels=[(525,57),(890,104),(1470,158),(2050,213)]
    rn=random.Random(seed)
    noisy=noise3.fractal
    for i,(r,h)in enumerate(levels):
        c=['284332','314b43','31484d','3d5557'][i%4]
        mat=material('山峦 %d'%(i+1),c,.918)
        rampfield(mat,[(.31,'192d20'),(.47,c),(.711,'6d8049')],.116,(1,1,1.8))
        fogmat(mat,hz,depth,strength)
        n=(2688 if i<2 else 3179) if K=='lake' else (1536 if i<2 else 975)
        g=Build()
        phi0=rn.uniform(0,6.3)
        for j in range(-11,9):
            path=[]
            for a in range(n):
                ang=a*2*pi/n
                rt=r*(1.+.102*sin(ang*5+phi0)+.066*cos(ang*8+phi0*.7)+j*.024)
                x,y=cos(ang)*rt,sin(ang)*rt
                v=V((x/152,y/152,i*23+seed*.93))
                f=(.653+.32*cos(ang*4+phi0)+.326*noisy(v*.616,.91,2.1,6)+.043*noisy(v*2.1,.56,2.17,4))
                ht=max(.133,f)*h*heights*max(.0,1-(abs(j)/10.53)**1.413)+rn.uniform(-.739,1.29)
                path.append((x,y,floor+ht-5.632))
            if j>-11:g.join(last,path,mat,True,True)
            last=path
        g.bake('山脊起伏 '+str(i+1))
def woods(haze='c4d2d9',dist=1743,strength=.864):
    split('47  ·  枝干与树冠')
    dense,sparse=botanics()
    for mt in dense.data.materials:
        n=mt.node_tree
        for v in n.nodes:
            if v.type=='EMISSION':
                val(v,'Color',col(haze));val(v,'Strength',strength)
            if v.type=='MATH'and v.operation=='MULTIPLY'and -.0011<v.inputs[1].default_value<0:v.inputs[1].default_value=-1/dist
    def tree(x,y,z,h,wide=1,near=False):
        sc=h/3.45
        obj=dense if near else sparse
        return instance(obj,'林带',(x,y,z),None,rnd.random()*2*pi,(sc*wide*rnd.uniform(.88,1.129),sc*wide*rnd.uniform(.76,1.16),sc))
    return tree
def banc(g,p,q,width,h1,h0,ground):
    a=V(p);z=V(q)
    dx=V((z.y-a.y,a.x-z.x,0)).normalized()*width
    g.beam(p,q,width,h1-h0,ground)
def reedbed():
    leaves=[material('芦叶 · %d'%i,c,.567,em=.06)for i,c in enumerate(['685b2c','819238','92a54c','917c36','516e28','454d20','a79b5c','c7aa63'])]
    tuft=material('芦花','e2bc73',.788,em=.115)
    clusters=[]
    u=rnd.uniform
    for k in range(5):
        g=Build()
        for j in range(80):
            x=u(-2.2,2.2);y=u(-.68,.68)
            ang=u(0,6.28);h=u(.57,1.99);dx=.111+u(-.16,.43)
            c=rnd.choice(leaves)
            a=x+dx;b1=y+u(-.145,.145)
            g.rod((x,y,0),(a,b1,h),.0101,c,4,.0042)
            if rnd.random()<.45:
                g.rod((a,b1,h),(a+.078,b1,h+.195),.036,tuft,4,.007)
            for i in range(5):
                t=.21+i*.135;aa=ang+2.4*i;w=u(.016,.051)
                o=V((lerp(x,a,t),lerp(y,b1,t),h*t))
                m=V((cos(aa),sin(aa),0));n=V((-sin(aa),cos(aa),0))*w
                e=o+m*.163+V((0,0,.226))
                g.poly([o,e-n,e*1.0+m*.26+V((0,0,u(-.093,.274))),e+n],c)
        clusters.append(g.bake('芦苇丛',linkall=False))
    def reeds(x,y,z,sz=1):
        instance(rnd.choice(clusters),'水边芦花',(x,y,z),None,u(-.61,.61),(sz*u(.81,1.212),sz,sz*u(.8,1.15)))
    return reeds
