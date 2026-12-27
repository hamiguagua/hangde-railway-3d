from real import *
def leaves(ob,haze='bccbd3',dist=978.,strength=.761,depth=.8):
    for ix,mt in enumerate(ob.data.materials):
        if mt.get('sprig'):continue
        mt['sprig']='按树丛着色'
        n=mt.node_tree
        for v in n.nodes:
            if v.type=='EMISSION':
                val(v,'Color',col(haze));val(v,'Strength',strength)
            if v.type=='MATH'and v.operation=='MULTIPLY'and v.inputs[1].default_value<0:v.inputs[1].default_value=-1/dist
        if not ix:
            project(mt,'tree_small_02',1.551,.67,1.641,(.379,.919),.0127)
            continue
        p=n.nodes['Principled BSDF'];t=next(o for o in n.nodes if o.type=='BSDF_TRANSLUCENT')
        h=tuple(q*depth for q in mt.diffuse_color[:3])+(1.,)
        seed=nod(n,'ObjectInfo')
        v=nod(n,'ValToRGB');link(n,seed,'Random',v,0)
        l,r=v.color_ramp.elements
        l.position=.064;l.color=(.245,.524,.749,1)
        r.position=.972;r.color=(1.884,1.31,.746,1)
        for a,c in [(.324,(.687,.915,.714,1)),(.73,(1.317,1.313,.967,1)),(.89,(.529,.691,.813,1))]:
            e=v.color_ramp.elements.new(a);e.color=c
        q=nod(n,'MixRGB',blend_type='MULTIPLY');q.inputs[1].default_value=h;link(n,v,0,q,2);q.inputs[0].default_value=1.
        link(n,q,0,p,'Base Color');link(n,q,0,t,'Color');link(n,q,0,p,'Emission Color')
        val(p,'Emission Strength',.023);val(p,'Roughness',.521);val(p,'Specular IOR Level',.224)
        for j,o in enumerate([seed,v,q]):o.location=(-1749+j*312,-791)
def secondary(haze='bbc8cf',dist=1025,strength=.709,depth=.86,lightweight=False):
    old=b.data.objects['岛屿阔叶树 · 精细']
    leaves(old,haze,dist,strength,depth)
    mat=list(old.data.materials)
    split('48  ·  混合树带、行道树和灌丛')
    def make(src,name,twig=0):
        data=np.load(base/'trees'/(src+'.npz'))
        vs=data['pos'];faces=data['face'];mm=data['mm']
        me=b.data.meshes.new(name)
        for m in mat:me.materials.append(m)
        me.vertices.add(len(vs));me.vertices.foreach_set('co',vs.ravel())
        me.loops.add(faces.size);me.loops.foreach_set('vertex_index',faces.ravel())
        me.polygons.add(len(faces));me.polygons.foreach_set('loop_start',np.arange(0,faces.size,3,dtype='int32'))
        me.polygons.foreach_set('material_index',mm)
        me.polygons.foreach_set('use_smooth',mm==0)
        me.update(calc_edges=True)
        o=b.data.objects.new(name,me)
        o['来源']='Poly Haven · '+('Searsia Lucida' if twig else 'Tree Small 02')+' · CC0'
        return o
    hq=[make('dawn','林木 · 细枝高冠'),make('shrub0','混生常绿灌木',1)]
    if not lightweight:hq.append(make('shrub1','混生浅叶灌木',1))
    heights=[4.547,2.315,1.978];u=random.Random(88693).uniform
    def place(x,y,z,h,w=1.,kind=0,turn=None):
        s=h/heights[kind]
        return instance(hq[kind],'混生乔木'if not kind else '岸边灌丛',(x,y,z),None,turn if turn is not None else u(0,6.283),(s*w*u(.874,1.265),s*w*u(.871,1.271),s))
    return place
def roadscape(m,way):
    put=secondary('c5d5db',971,.689,.791)
    r=random.Random(6719);u=r.uniform
    for sd in [-1,1]:
        # Keep the far horizon visible in the gaps between the nearer tree crowns.
        for j in range(118):
            s=u(-20,218)
            y=sd*(u(26,103)if sd==1 else u(17,76))
            x,y,z=way(s,y,-11.286)
            h=13.164+3.86*sin(.061*s-1.153)+2.836*cos(.044*s-.23*y)+u(-3.71,3.27)
            put(x,y,z,h,u(.637,.971))
        for j in range(94):
            s=u(-60,189)
            y=sd*u(11.4,24.7)
            if sd<0:
                hh=u(7.2,12.7)+1.16*cos(.193*s)+sin(1.7+s*.079)
                put(*way(s,y,-11.342),hh,u(.521,.901),r.choice([1,2]))
            else:
                put(*way(s,y,-11.342),u(4.7,10.892),u(.583,.873),r.choice([1,2]))
    split('44  ·  信号线、走道接缝及附近电力线')
    g=Build()
    steel=scan('浸锌管 · 湿面','8b8e91','brushed_concrete',1.621,.329,1.25,(.211,.451),.00184,.732)
    dark1=shade('包胶连接器','3b3837',.376,.617)
    label=shade('机务黄','d4a332',.36,.191)
    for j in range(-7,9):
        s=3.21+j*26.88
        for k in (-1,1):
            y=2.36+k*5.433
            for zz in [.662,.837,.889,1.923,1.971,2.037,3.289,3.334,4.449]:
                g.rod((s,y,zz),(s,y,zz+.019),.137,steel,12)
            for z in (2.213,3.186,3.398):
                g.box(s,y+.112*k,z,.293,.061,.037,steel)
                for t in (-1,1):g.rod((s+.107*t,y+k*.118,z),(s+.107*t,y+k*.162,z),.017,dark1,7)
            g.box(s-.123,y,2.194,.014,.129,.253,steel)
            for jj in range(3):g.box(s-.132,y,2.157+.033*jj,.002,.082,.01,dark1)
            for sd in (-1,1):
                a=s+sd*.085
                g.rod((a,y-.049*k,2.296),(a,y-.049*k,3.337),.021,steel)
            if k<0 and j%3==0:
                # Route-side cabinets keep their scale as the camera moves.
                y=-3.084
                g.box(s+1.449,y,.495,1.183,.485,.938,m['hub'])
                g.box(s+1.449,y,.982,1.26,.511,.057,steel)
                g.box(s+1.449,y,.121,1.193,.496,.163,dark1)
                for x in (s+1.156,s+1.747):
                    g.box(x,y+.245,.494,.557,.013,.672,steel)
                    g.box(x-.212,y+.276,.55,.017,.072,.171,dark1)
                    g.box(x,y+.26,.71,.254,.022,.037,label)
                    for jj in range(5):g.box(x,y+.266,.229+.024*jj,.345,.031,.012,dark1)
    from bend import reshape
    reshape(g);g.bake('抱箍、地线、检修箱和扶手')
