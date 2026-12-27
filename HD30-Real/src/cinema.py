from railcore import *
import railcore as rc
from route30 import *
import numpy as np
from mathutils import noise as noise3
from math import exp,atan,acos,asin,hypot
shot=byid[opt('shot','plaza')]
A=shot['a'];Z=shot['z'];K=shot['id']
rnd=random.Random(8315+shot['num'])
lerp=lambda a,b,t:a+(b-a)*t
def split(n): select(collection(n))
def init():
    start()
    sc=scene;r=sc.render
    sc.name='%02d  ·  '%shot['num']+shot['title']
    sc.frame_start=A;sc.frame_end=Z
    r.resolution_x=1920;r.resolution_y=1080
    r.filepath='//../frames/HD_####'
    r.image_settings.compression=15
    r.use_persistent_data=True
    r.threads=5;r.motion_blur_shutter=.47
    sc.cycles.samples=32;sc.cycles.adaptive_threshold=.019;sc.cycles.adaptive_min_samples=12
    sc.cycles.use_animated_seed=False
    sc.cycles.diffuse_bounces=3;sc.cycles.glossy_bounces=4;sc.cycles.max_bounces=7
    sc.cycles.sample_clamp_indirect=6;sc.cycles.sample_clamp_direct=0
    sc.cycles.denoiser='OPENIMAGEDENOISE'
    if hasattr(sc.cycles,'denoising_prefilter'):sc.cycles.denoising_prefilter='ACCURATE'
    if hasattr(sc.cycles,'denoising_use_gpu'):sc.cycles.denoising_use_gpu=True
    sc['片名']='杭德市域铁路   /   从西湖到德清站'
    sc['镜头内容']=shot['note']
    sc['画面范围']='全三维概念复原 · 实景比例参照照片估计'
    sc['输出']='25 fps / 1920 × 1080 / %04d—%04d 帧'%(A,Z)
    return matlib()
def expo(n):
    scene.view_settings.exposure=n+float(opt('add',0))
def dark(c='131e28',strength=.14,ev=.35):
    nt=scene.world.node_tree;nt.nodes.clear()
    bg=nod(nt,'Background');bg.inputs[0].default_value=col(c);bg.inputs['Strength'].default_value=strength
    out=nod(nt,'OutputWorld');link(nt,bg,0,out,'Surface');expo(ev)
def light(name,p,energy,color='ffffff',size=1,target=None,dy=0,typ='AREA',parent=None,gloss=1):
    l=b.data.lights.new(name,typ);l.energy=energy;l.color=col(color)[:3]
    o=b.data.objects.new(name,l);rc.deck.objects.link(o);o.parent=parent;o.location=p
    if typ=='AREA':
        l.shape='RECTANGLE'if dy else 'DISK'
        l.size=size
        if dy:l.size_y=dy
    elif typ=='SUN':l.angle=size
    else:l.shadow_soft_size=size
    if target!=None:aim(o,target)
    if hasattr(l,'specular_factor'):l.specular_factor=gloss
    return o
def daylight(az=130,alt=19,strength=.27,power=4.6,ev=-.35,cloud=.27,warm='ffe1b6',haze=2.0,disc=.63):
    # Nishita atmosphere drives the entire environment. No background image.
    az=radians(float(opt('sunaz',az)));alt=radians(float(opt('sunalt',alt)))
    v=V((cos(az)*cos(alt),sin(az)*cos(alt),sin(alt)))
    nt=scene.world.node_tree;nt.nodes.clear()
    atm=nod(nt,'TexSky');atm.sky_type='NISHITA';atm.sun_disc=True;atm.sun_intensity=.52
    atm.sun_rotation=az-pi/2;atm.sun_elevation=alt;atm.sun_size=radians(disc)
    atm.air_density=1.035;atm.dust_density=haze;atm.ozone_density=1.08
    # remove the disk from diffuse and shadow rays since a sun light samples it
    clear=nod(nt,'TexSky');clear.sky_type='NISHITA';clear.sun_disc=False
    clear.sun_rotation=az-pi/2;clear.sun_elevation=alt
    clear.air_density=atm.air_density;clear.dust_density=haze;clear.ozone_density=atm.ozone_density
    bg=nod(nt,'Background');bg.inputs['Strength'].default_value=strength
    link(nt,clear,0,bg,0)
    optics=nod(nt,'Background');optics.inputs['Strength'].default_value=strength*1.39
    if cloud:
        tc=nod(nt,'TexCoord')
        vec=nod(nt,'VectorMath',operation='MULTIPLY');link(nt,tc,'Generated',vec,0)
        vec.inputs[1].default_value=(1.32,1.03,8.2)
        noise=nod(nt,'TexNoise');link(nt,vec,0,noise,0)
        val(noise,'Scale',2.25);val(noise,'Detail',7.2);val(noise,'Roughness',.67);val(noise,'Distortion',.44)
        mix=nod(nt,'ValToRGB');link(nt,noise,0,mix,0)
        lo,hi=mix.color_ramp.elements;lo.position=.49;hi.position=.695
        lo.color=(0.,0.,0.,1.);hi.color=(cloud,cloud,cloud,1.)
        lift=nod(nt,'MixRGB',blend_type='ADD');link(nt,mix,0,lift,0);link(nt,atm,0,lift,1)
        lift.inputs[2].default_value=(6.8,5.55,4.1,1.)
        link(nt,lift,0,optics,0)
    else:link(nt,atm,0,optics,0)
    ray=nod(nt,'LightPath');q=nod(nt,'Math',operation='MAXIMUM')
    link(nt,ray,'Is Camera Ray',q,0);link(nt,ray,'Is Glossy Ray',q,1)
    out=nod(nt,'OutputWorld');mx=nod(nt,'MixShader');link(nt,q,0,mx,0)
    link(nt,bg,0,mx,1);link(nt,optics,0,mx,2);link(nt,mx,0,out,0)
    for i,n in enumerate(nt.nodes):n.location=(-1900+286*(i%7),-920*(i//7))
    sun=light('日光 │ 江南',v*180,power,warm,radians(disc*1.55),(0,0,0),typ='SUN')
    expo(ev)
    return v
def ball(g,p,rad,mt,ns=12,rows=9):
    x,y,z=p
    a,c,d=rad if isinstance(rad,(list,tuple))else(rad,rad,rad)
    for i in range(rows+1):
        s=pi*(i/rows-.5)
        ring=[(x+a*cos(s)*cos(2*pi*j/ns),y+c*cos(s)*sin(2*pi*j/ns),z+d*sin(s)) for j in range(ns)]
        if i:g.join(prev,ring,mt,True,True)
        prev=ring
def revolve(g,x,y,points,mt,n=64,sm=True):
    for i,(z,r)in enumerate(points):
        ring=[(x+r*cos(2*pi*j/n),y+r*sin(2*pi*j/n),z)for j in range(n)]
        if i:g.join(prev,ring,mt,True,sm)
        else:g.poly(ring[::-1],mt)
        prev=ring
    g.poly(ring,mt)
def flange(g,points,n,th,mt):
    delta=V(n)*th
    hi=[tuple(V(p)+delta)for p in points]
    g.poly(points[::-1],mt);g.join(points,hi,mt);g.poly(hi,mt)
def filmcurve(o,name,points,axis=None):
    for f,p in points:
        if axis is None:setattr(o,name,p)
        else:getattr(o,name)[axis]=p
        o.keyframe_insert(data_path=name,index=-1 if axis is None else axis,frame=f)
    linear(o)
def motion(o,func,step=3):
    pts=list(range(A-1,Z+2,step))
    if pts[-1]!=Z+1:pts.append(Z+1)
    for f in pts:
        func(o,(f-A)/(Z-A),f)
    linear(o)
def camera(path,parent=None,fstop=5.6,focus=None,shutter=.46,blades=9,shift=0):
    split('90  ·  摄影机与焦点')
    d=b.data.cameras.new(shot['title']);c=b.data.objects.new('摄影机  │  '+shot['title'],d)
    rc.deck.objects.link(c);c.parent=parent;scene.camera=c
    c.rotation_mode='XYZ'
    d.clip_end=5600;d.clip_start=.023;d.display_size=.5;d.passepartout_alpha=.95;d.shift_y=shift
    d.dof.use_dof=bool(fstop)
    if fstop:d.dof.aperture_fstop=fstop;d.dof.aperture_blades=blades
    if focus is not None:d.dof.focus_object=focus
    def pose(c,t,f):
        row=path(t);p,q,lens=row[:3]
        c.location=p;aim(c,q);d.lens=lens
        if len(row)>4:c.rotation_euler.rotate_axis('Z',radians(row[4]))
        if fstop and focus is None:
            d.dof.focus_distance=row[3]if len(row)>3 else (V(q)-V(p)).length
            d.keyframe_insert(data_path='dof.focus_distance',frame=f)
        for k in ('location','rotation_euler'):c.keyframe_insert(data_path=k,frame=f)
        d.keyframe_insert(data_path='lens',frame=f)
    motion(c,pose,2);linear(d)
    scene.render.motion_blur_shutter=shutter
    return c
def sculpt(n,text,loc,h,m,font='msyhbd.ttc',orient=(pi/2,0,0),thick=.002,space=1.0,depth=.0006,par=None,maxw=0):
    # Text is converted to mesh at build time for fully portable signs.
    fo='C:/Windows/Fonts/'+font
    if fo not in fontcache:fontcache[fo]=b.data.fonts.load(fo)
    cr=b.data.curves.new(n,'FONT');cr.body=text;cr.font=fontcache[fo]
    cr.align_x='CENTER';cr.align_y='CENTER';cr.size=h;cr.space_character=space
    cr.extrude=thick;cr.bevel_depth=depth;cr.bevel_resolution=1;cr.resolution_u=6
    o=b.data.objects.new(n,cr);rc.deck.objects.link(o);o.location=loc;o.rotation_euler=orient
    dg=b.context.evaluated_depsgraph_get()
    ev=o.evaluated_get(dg)
    mesh=b.data.meshes.new_from_object(ev)
    b.data.objects.remove(o,do_unlink=True)
    b.data.curves.remove(cr)
    o=b.data.objects.new(n,mesh);rc.deck.objects.link(o);o.parent=par
    o.location=loc;o.rotation_euler=orient;o.data.materials.append(m)
    if maxw:
        xs=[v.co.x for v in mesh.vertices]
        if xs:o.scale.x=min(1.,maxw/(max(xs)-min(xs)))
    return o
fontcache={}
def fogmat(mt,color='c7d9e1',distance=1650,strength=.89):
    nt=mt.node_tree
    out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
    orig=out.inputs[0].links[0].from_socket
    cam=nod(nt,'CameraData');q=nod(nt,'Math',operation='MULTIPLY');q.inputs[1].default_value=-1/distance
    link(nt,cam,'View Distance',q,0)
    e=nod(nt,'Math',operation='EXPONENT');link(nt,q,0,e,0)
    air=nod(nt,'Emission');val(air,'Color',col(color));val(air,'Strength',strength)
    mx=nod(nt,'MixShader');link(nt,e,0,mx,0);link(nt,air,0,mx,1);nt.links.new(orig,mx.inputs[2]);link(nt,mx,0,out,0)
    return mt
def emit(n,h,e):
    mt=material(n,h,.3,em=e)
    if hasattr(mt,'cycles') and hasattr(mt.cycles,'emission_sampling'):mt.cycles.emission_sampling='NONE'
    return mt
def mtval(m,key,v):
    val(m.node_tree.nodes.get('Principled BSDF'),key,v)
def luxnoise(m,lo=.16,hi=.26,sz=6,dep=.0):
    nt=m.node_tree;p=nt.nodes['Principled BSDF']
    tc=nod(nt,'TexCoord');t=nod(nt,'TexNoise');link(nt,tc,'Object',t,0);val(t,'Scale',sz);val(t,'Detail',4.)
    c=nod(nt,'MapRange');c.inputs['To Min'].default_value=lo;c.inputs['To Max'].default_value=hi
    link(nt,t,0,c,0);link(nt,c,0,p,'Roughness')
    if dep:
        bump=nod(nt,'Bump');val(bump,'Strength',.38);val(bump,'Distance',dep);link(nt,t,0,bump,'Height');link(nt,bump,0,p,'Normal')
    for i,t in enumerate((tc,t,c)):t.location=(-1060+290*i,-540)
