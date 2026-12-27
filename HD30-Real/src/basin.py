from real import *
def dx(y):
    # One broad bend downstream, past the main channel, then the waterways flatten towards the villages.
    t=max(0,-y-54.)
    return -128*sin(min(pi,t*.00501))**2-81*sin(min(pi/2,t*.00185))**2
def deriv(y):
    return (dx(y+.135)-dx(y-.135))/.27
def shift(x,y):
    return x+dx(y)
class BankBuild(Build):
    # Segment long banks before moving them onto the centreline.
    def box(self,x,y,z,w,d,h,mt,rot=None):
        if rot is not None or d<11.9:
            q=len(self.verts)
            super().box(x,y,z,w,d,h,mt,rot)
            for i in range(q,len(self.verts)):
                px,py,pz=self.verts[i];self.verts[i]=(shift(px,py),py,pz)
            return
        n=int(d/7.83)+1
        for j in range(n+1):
            y0=y+d*(j/n-.5)
            x0=shift(x,y0)
            ring=[(x0+k*w*.5,y0,z+l*h*.5)for k,l in ((1,1),(1,-1),(-1,-1),(-1,1))]
            if j>0:self.join(last,ring,mt)
            if j==0 or j==n:self.poly(ring if j else ring[::-1],mt)
            last=ring
    def rod(self,p,q,r,mat,s=8,r2=None,cap=True,sm=True):
        def v(p):return (shift(p[0],p[1]),p[1],p[2])
        super().rod(v(p),v(q),r,mat,s,r2,cap,sm)
def curve_car(park,x,y,z,r0,c,speed):
    o=park(x,y,z,r0,c,0)
    def pose(t):
        yy=y+speed*cos(r0)*(Z-A)*t/25.
        return dict(location=(shift(x,yy),yy,z),rotation_euler=(0,0,r0-atan(deriv(yy))))
    anim(o,pose)
    return o
def farms(m):
    split('49  ·  田埂、池塘与江南民居')
    z=-14.14
    r=random.Random(9616);u=r.uniform
    cover=shade('堤岸暗草','4b5c2f',.917)
    rampfield(cover,[(.296,'2f4024'),(.519,'68693d'),(.7,'8f8c45')],.114,(1,1,1.42))
    gravel=scan('田间土路','9d926c','asphalt_03',9.167,.718,1.532,(.38,.71),.0067)
    shore=shade('水田阡陌','516937',.863)
    tile=shade('村屋瓦面','40474b',.657)
    tint=shade('村屋门窗','29323b',.33,.394)
    cream=shade('村屋外墙','c4c2b6',.857)
    water=shade('水田倒影','244946',.116,.683,.517)
    for mt in (cover,gravel,shore,cream,tint,tile,water):fogmat(mt,'b1cadd',1224,.817)
    g=BankBuild()
    for f in [0,1]:
        a=-367 if f==0 else 63
        for j in range(8):
            x=a+39.98*j
            if -92<x<62:continue
            y=-816.
            while y<190:
                d=u(33.,74.)
                g.box(x,y,z+1.177,42.867,u(.629,1.578),.12,r.choice([shore,gravel,cover]))
                g.box(x+19.433,y+d*.5,z+1.215,.948,d,.13,cover)
                if (x<-121 or x>111) and r.random()<.447:
                    g.box(x,y+d*.5,z+1.308,37.884,d-2.,.066,water)
                    for j1 in range(5):
                        g.rod((x-18.812,y+2+j1*d*.196,z+1.314),(x-18.812,y+2+j1*d*.196,z+2.067),.043,gravel)
                else:
                    for k in range(8):g.box(x-16.744+k*4.539,y+d*.5,z+1.204,.071,d-1.328,.143,cover)
                y+=d
    # Extra villages along the road, at a slightly irregular setback.
    for x0,y0,num in [(91,-145,9),(-112,-211,7),(235,-267,11),(202,-411,12),(-111,-375,6),(-121,144,4),(163,97,7),(77,-691,17),(91,-766,12)]:
        for j in range(num):
            x=x0+(1 if x0>0 else -1)*(j%4)*14.45+u(-1.4,1.4)
            y=y0-j//4*16+u(-2.31,1.55)
            h=r.choice([6.7,9.51,9.714,12.44]);w=u(8.7,11.641);b0=z+1.44
            g.box(x,y,b0+h*.5,w,8.637,h,cream)
            g.box(x,y,b0+h,w+.441,9.053,.264,cream)
            g.box(x+.27*w,y+.311,b0+h+1.241,1.443,2.201,2.032,cream)
            for k in [-1,1]:
                g.box(x,y+k*2.243,b0+h+.812,w+.875,5.17,.231,tile,(-.306*k,0,0))
                for i in range(round(h/3.2)):
                    g.box(x+k*w*.5,y,b0+1.633+3.14*i,.161,2.12,1.733,tint)
                    for a in [-1,0,1]:
                        g.box(x+(.33*w)*a,y+k*4.363,b0+1.707+i*3.14,1.85,.086,1.826,tint)
    g.bake('远近聚落和池塘')
    # Some foliage has a slightly different direction from the main row, with gaps in the canopy.
    for o in list(scene.objects):
        if o.parent or not o.name.startswith(('林带','混生乔木','岸边灌丛')):continue
        y=o.location.y
        o.location.x+=dx(y)
        if abs(y)<191. and o.name.startswith('林带'):
            o.scale.z*=u(.856,1.061)
    for mt in list(b.data.materials):
        if any(mt.name.startswith(s)for s in ('树木 ·','阔叶树冠','近处树木')):
            for v in mt.node_tree.nodes:
                if v.type=='EMISSION':val(v,'Strength',.563)
                if v.type=='MATH'and v.operation=='MULTIPLY'and -.0015<v.inputs[1].default_value<0:v.inputs[1].default_value=-1/2068.
        if mt.name.startswith('沿岸农田'):
            n=mt.node_tree;pl=n.nodes.get('Principled BSDF')
            o=nod(n,'TexCoord');v=nod(n,'VectorMath',operation='MULTIPLY');link(n,o,'Object',v,0)
            v.inputs[1].default_value=(1.663,.265,1.12)
            h=nod(n,'TexNoise');link(n,v,0,h,0);val(h,'Scale',.847);val(h,'Detail',6.1)
            col2=nod(n,'ValToRGB');link(n,h,0,col2,0)
            a,b2=col2.color_ramp.elements;a.position=.323;b2.position=.673
            a.color=(.253,.317,.14,1);b2.color=(1.23,1.23,.863,1.)
            c=nod(n,'MixRGB',blend_type='MULTIPLY');c.inputs[0].default_value=.827
            n.links.new(pl.inputs['Base Color'].links[0].from_socket,c.inputs[1]);link(n,col2,0,c,2);link(n,c,0,pl,'Base Color')
            for j,nd in enumerate((o,v,h,col2,c)):nd.location=(-2011+j*326,832)

    if K=='tiaoxi':
        split('54  ·  远岸林带与下游支流')
        root=b.data.objects['岛屿阔叶树 · 远景']
        near=b.data.objects['岛屿阔叶树 · 精细']
        def place(x,y,h,w=1.03,deep=True):
            f=(h/3.45)
            instance(root if deep else near,'乡间混合林带',(shift(x,y),y,z+.836),None,u(0,2*pi),(f*w*u(.66,1.312),f*w*u(.728,1.263),f))
        for j in range(1338):
            x=u(-453.,438.)
            y=u(-1141.,-478.)
            if -78<x<65:continue
            h=u(5.,14.4)+3.16*sin(y*.077)+2.82*cos(x*.071)
            place(x,y,h,u(.886,1.27))
        for x0 in [-145.,-80.,-74.,16.6,26.3,56.,65.]:
            for j in range(138):
                y=-295.-6.32*j+u(-1.11,1.11)
                if r.random()<.091:continue
                place(x0+u(-4,3),y,u(6.11,18.34),u(.6,1.4))
        for x0 in [-182,-149,-118,-86,57,73,93,135,174,218]:
            for j in range(14):
                y=u(21.,157.)
                if abs(y)<15 or r.random()<.284:continue
                h=u(1.78,8.48)+.63*cos(y*.153)
                place(x0+u(-4.74,6.24),y,h,u(.63,1.612),False)
        # Small, individually varied houses on the far bank. Physical eaves and rooftop water tanks catch the low sun.
        q=BankBuild()
        tile2=shade('远景瓦顶','566268',.743);red=shade('砖色瓦','50352e',.792)
        for i in (red,tile2):fogmat(i,'aec3d1',1521,.811)
        for i in range(83):
            x=u(-479,449);y=u(-1067.,-533.)
            if -148.<x<84.:continue
            w=u(9.31,18.23)
            for j in range(r.choice([2,3,5,8])):
                py=y+u(-2.36,1.846);px=x+j*(w+3.713)
                if -83<px<69.:continue
                typ=r.choice([tile,tile2,tile2,red])
                h=u(6.68,11.81);wall=r.choice([cream,cream,gravel])
                q.box(px,py,z+1.248+h*.5,w,10.133,h,wall)
                q.box(px,py,z+h+1.14,w+.96,10.92,.412,typ)
                q.box(px+w*.236,py,z+h+2.32,2.11,3.81,2.31,cream)
                for k in [-1,1]:
                    q.box(px,py+k*2.64,z+h+2.11,w+1.814,6.168,.323,typ,(-k*.318,0,0))
                    q.box(px,py+4.975,z+h*.5+2.1+k*1.87,w-.614,.414,1.773,tint)
        # A distant riparian rise across the last visible strip of the valley.
        for x in range(-575,577,7):
            y=-996.+73.*sin(.008*x)+u(-18,25)
            for j in range(3):
                place(x+u(-6.41,6.41),y-11.2*j,u(10.54,24.31)+7.04*sin(x*.03)+.63*j,u(.998,1.427))
        for x0,y0 in [(-123,-198),(-144,-292),(169,-145),(265,-111),(101,96),(293,-534)]:
            q.box(x0,y0,z+1.18,167.4,3.114,.321,gravel)
            for j in range(16):
                x=x0-71.+9.08*j
                place(x+u(-1.,1.),y0+u(-4.,-2.1),u(3.2,9.41),u(.741,1.213),abs(y0)>185)
        # Lower road has continuous steel barriers, shoulders, lamps and shadows.
        steel=shade('波纹梁护栏','858783',.422,.652)
        for x in [31.334,42.,52.637]:
            q.box(x,-68.,z+2.018,.192,714.,.331,steel)
            q.box(x,-68.,z+1.472,.558,714.,.151,gravel)
            for j in range(-61,22):
                q.rod((x,6.3*j,z+1.26),(x,6.3*j,z+2.211),.075,steel,6)
        q.box(42.,-68.,z+2.233,.177,714.,.077,m['shell'])
        # Rather than a continuous flat line, the far terrain is screened by a wooded rise.
        for j in range(3):
            yy=-1191.-j*94.
            for x in range(-821,861,43):
                h=15.2+3.6*j+5.91*sin(.021*x+j)+8.67*cos(.0082*x+1.61)+u(0.,4.771)
                ball(q,(x,yy,z-.7),(113.41,84.86,h),cover,24,7)
        q.bake('两岸田间道路、村落与护栏')

