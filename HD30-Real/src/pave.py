from real import *
# The shader uses metric coordinates to keep joints and rainwater reflections in scale across objects.
def pavers(name,hex='a7a4a0',base='brushed_concrete',spacing=(1.2,.65),wet=.78,stone=.73,lightness=1.5,offset=0.):
    m=scan(name,hex,base,5.7,stone,lightness,(.17,.5),.002)
    nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
    c=p.inputs['Base Color'].links[0].from_socket
    n=p.inputs['Normal'].links[0].from_socket
    coord=nod(nt,'TexCoord')
    tc=nod(nt,'Mapping');link(nt,coord,'Object',tc,0)
    tc.inputs['Scale'].default_value=(1.,spacing[0]/spacing[1]*.5,1.)
    q=nod(nt,'TexBrick');q.offset=offset;q.offset_frequency=2
    val(q,'Scale',1/spacing[0]);val(q,'Brick Width',1.);val(q,'Row Height',.5)
    val(q,'Color1',(.61,.597,.574,1.));val(q,'Color2',(.983,.972,.96,1.))
    val(q,'Mortar',(.15,.157,.164,1.));val(q,'Mortar Size',.0042);val(q,'Mortar Smooth',.63)
    link(nt,tc,0,q,'Vector')
    mx=nod(nt,'MixRGB',blend_type='MULTIPLY');mx.inputs[0].default_value=.81
    nt.links.new(c,mx.inputs[1]);link(nt,q,0,mx,2)
    a=nod(nt,'TexNoise');link(nt,coord,'Object',a,0);val(a,'Scale',.235);val(a,'Detail',5.8);val(a,'Roughness',.61);val(a,'Distortion',.16)
    mask=nod(nt,'MapRange');val(mask,'From Min',.323+.21*(1-wet));val(mask,'From Max',.54+.16*(1-wet))
    val(mask,'To Min',max(.094,.36-.335*wet));val(mask,'To Max',.56-.08*wet)
    link(nt,a,0,mask,'Value')
    fine=nod(nt,'MixRGB',blend_type='OVERLAY');fine.inputs[0].default_value=.41
    link(nt,mask,0,fine,1);nt.links.new(p.inputs['Roughness'].links[0].from_socket,fine.inputs[2])
    link(nt,fine,0,p,'Roughness')
    lift=nod(nt,'MixRGB',blend_type='MULTIPLY');lift.inputs[0].default_value=.63*wet
    link(nt,mx,0,lift,1);link(nt,a,0,lift,2);link(nt,lift,0,p,'Base Color')
    bump=nod(nt,'Bump');val(bump,'Distance',.0029);val(bump,'Strength',.63);nt.links.new(n,bump.inputs['Normal'])
    link(nt,q,0,bump,'Height')
    wave=nod(nt,'Bump');val(wave,'Distance',.0061);val(wave,'Strength',.35)
    link(nt,a,0,wave,'Height');link(nt,bump,0,wave,'Normal');link(nt,wave,0,p,'Normal')
    val(p,'Coat Weight',.23*wet);val(p,'Coat Roughness',.13)
    for i,q in enumerate([coord,tc,q,mx,a,mask,fine,lift,bump,wave]):q.location=(-2800+272*(i%5),-560-705*(i//5))
    return m
def paths(g,h,mt,band,step=9,wh=.52,area=(172,100),y0=-49):
    w,d=area
    g.box(0,y0,h-.123,w,d,.245,mt)
    for j in range(-int(w/2/step),int(w/2/step)+1):
        x=j*step
        g.box(x,y0,h,wh,d,.006,band)
    for j in range(-int(d/2/step),int(d/2/step)+1):
        y=y0+j*step
        g.box(0,y,h+.001,area[0],wh*.97,.007,band)
def fence(g,x,y,l,z,mt,m2=None,rail=.972):
    n=max(1,round(l/2.57));w=l/n
    for j in range(n+1):
        a=x+j*w
        g.box(a,y,z+rail/2,.062,.082,rail,mt)
        g.box(a,y,z+.07,.142,.18,.14,m2 or mt)
        if j<n:
            for k in range(1,15):g.rod((a+w*k/15,y,z+.20),(a+w*k/15,y,z+rail-.067),.0165,mt,6)
    for h,r in [(.195,.024),(.375,.015),(rail-.067,.027)]:
        g.rod((x,y,z+h),(x+l,y,z+h),r,mt)
def channel(g,x,y,l,z,mesh,shadow):
    g.box(x,y,z+.004,l,.166,.019,mesh)
    for k in (-1,1):g.box(x,y+.082*k,z+.016,l,.012,.013,shadow)
    for j in range(round(l/.084)):g.box(x-l/2+.084*j,y,z+.013,.026,.121,.0031,shadow)
