from cinema import *
from outdoors import rampfield
from math import radians
from pathlib import Path
def loadfile(file,srgb=True):
    path=str(file.resolve())
    img=b.data.images.load(path,check_existing=True)
    if not srgb:img.colorspace_settings.name='Non-Color'
    return img
def flat(m,k,default=0):
    nt=m.node_tree
    p=nt.nodes['Principled BSDF'];inp=p.inputs[k]
    if inp.is_linked:nt.links.remove(inp.links[0])
    inp.default_value=default
def shade(name,c,r=.44,metal=.0,coat=.055):
    return material(name,c,r,metal,coat)
def project(mt,pid,period=2.,tint=.36,scale=1.,rough=(.17,.61),relief=.004,rotate=0.,blend=.035):
    # Metre-based box projection on all exterior faces. Grains and normal variation stay attached to moving meshes.
    nt=mt.node_tree;p=nt.nodes['Principled BSDF']
    tc=nod(nt,'TexCoord');mp=nod(nt,'Mapping')
    link(nt,tc,'Object',mp,'Vector')
    mp.inputs['Scale'].default_value=(1/period,)*3 if type(period)in [float,int]else tuple(1./r for r in period)
    mp.inputs['Rotation'].default_value[2]=rotate
    def image(q):
        t=nod(nt,'TexImage')
        t.image=loadfile(tex/'scan'/(pid+'_'+q+'.jpg'),q=='Diffuse')
        t.projection='BOX';t.projection_blend=blend;link(nt,mp,0,t,'Vector')
        return t
    d=image('Diffuse');r=image('Rough')
    c=nod(nt,'MixRGB',blend_type='MULTIPLY')
    c.inputs[0].default_value=tint;c.inputs[1].default_value=tuple(v*scale for v in mt.diffuse_color[:3])+(1.,)
    link(nt,d,'Color',c,2)
    link(nt,c,0,p,'Base Color')
    roughx=nod(nt,'MapRange');roughx.inputs['To Min'].default_value=rough[0];roughx.inputs['To Max'].default_value=rough[1]
    link(nt,r,'Color',roughx,0);link(nt,roughx,0,p,'Roughness')
    q=nod(nt,'Bump');val(q,'Strength',.46);val(q,'Distance',relief)
    link(nt,d,'Color',q,'Height');link(nt,q,'Normal',p,'Normal')
    for i,nd in enumerate([tc,mp,d,r,c,roughx,q]):nd.location=((-1920,-1610,-1210,-1210,-597,-572,-571)[i],(280,300,611,107,751,211,-225)[i])
    return mt
def scan(name,c,id,period,tint=.53,brightness=1.3,r=(.33,.59),rel=.003,metal=0.,coat=.03):
    return project(shade(name,c,.41,metal,coat),id,period,tint,brightness,r,rel)
def glazing(n,c='294357',reflection=.46,rough=.04,tint='afc8d1',dist=.0011,scale=1.62):
    # A two sided thin pane with one reflection lobe and transmitted view.
    mt=material(n,c,rough,.68,.38,tint=tint)
    nt=mt.node_tree
    fc=next(a for a in nt.nodes if a.type=='MATH'and a.operation=='MULTIPLY_ADD')
    fc.inputs[2].default_value=reflection
    fc.inputs[1].default_value=.993-reflection
    dot=next(a for a in nt.nodes if a.type=='VECT_MATH'and a.operation=='DOT_PRODUCT')
    inv=next(a for a in nt.nodes if a.type=='MATH'and a.operation=='SUBTRACT')
    ab=nod(nt,'Math',operation='ABSOLUTE');link(nt,dot,'Value',ab,0);link(nt,ab,0,inv,1)
    ab.location=(-1575,-335)
    if dist:luxnoise(mt,rough*.57,rough*1.43,scale,dist)
    return mt
def sky(name,rot=0,strength=.6,view=1.15,ev=0,stain=None,refl=1.,horizon=0):
    # Image-based dome lighting and a purely sky hemisphere. Buildings, vegetation and ground are modelled.
    nt=scene.world.node_tree;nt.nodes.clear()
    coord=nod(nt,'TexCoord');mp=nod(nt,'Mapping');link(nt,coord,'Generated',mp,0)
    mp.inputs['Rotation'].default_value=(0.,0.,radians(float(opt('spin',rot))))
    mp.inputs['Location'].default_value[2]=horizon
    im=nod(nt,'TexEnvironment');im.image=loadfile(tex/'sky'/(name+'.hdr'))
    link(nt,mp,0,im,0)
    rad=im
    if stain:
        rad=nod(nt,'MixRGB',blend_type='MULTIPLY');rad.inputs[0].default_value=1.;rad.inputs[2].default_value=col(stain)
        link(nt,im,0,rad,1)
    rays=nod(nt,'LightPath')
    ir=nod(nt,'Background');link(nt,rad,0,ir,0);val(ir,'Strength',strength)
    gl=nod(nt,'Background');link(nt,rad,0,gl,0);val(gl,'Strength',strength*refl)
    cam=nod(nt,'Background');link(nt,rad,0,cam,0);val(cam,'Strength',view)
    q=nod(nt,'MixShader');link(nt,rays,'Is Glossy Ray',q,0);link(nt,ir,0,q,1);link(nt,gl,0,q,2)
    mix=nod(nt,'MixShader');link(nt,rays,'Is Camera Ray',mix,0);link(nt,q,0,mix,1);link(nt,cam,0,mix,2)
    out=nod(nt,'OutputWorld');link(nt,mix,0,out,0)
    for i,n in enumerate(nt.nodes):n.location=(-1700+305*(i%6),-735*(i//6))
    expo(ev)
def sun(az,alt,pwr,hue='ffefdc',angle=3.1):
    a=radians(az);e=radians(alt)
    return light('云隙直射光',V((cos(a)*cos(e),sin(a)*cos(e),sin(e)))*100,pwr,hue,radians(angle),(0,0,0),typ='SUN')
def no_bake(o):
    return o
def glassy_lamp(name,col0,value):
    return emit(name,col0,value)
def band(mt,lo=.19,hi=.47,pitch=4,depth=.001):
    luxnoise(mt,lo,hi,pitch,depth)
    return mt
def sign(s,loc,w,h,mt,ff='msyhbd.ttc',face='front',th=.011,bevel=.0018,par=None):
    rot={'front':(pi/2,0,0),'back':(pi/2,0,pi),'left':(pi/2,0,-pi/2),'right':(pi/2,0,pi/2),'floor':(0,0,0)}[face]
    ob=sculpt('标识  ·  '+s[:22],s,loc,1,mt,ff,orient=rot,thick=.02,depth=.002,par=par)
    vv=ob.data.vertices
    if not vv:return ob
    mn=V(tuple(min(v.co[k] for v in vv)for k in (0,1,2)))
    mx=V(tuple(max(v.co[k] for v in vv)for k in (0,1,2)))
    vec=(mn+mx)*.5
    ob.data.transform(M.Translation(-vec))
    ob.scale=(w/max(mx.x-mn.x,.001),h/max(mx.y-mn.y,.001),th/max(mx.z-mn.z,.0001))
    return ob
def anim(o,curve,frames=None):
    for f in frames or list(range(A-1,Z+2,2))+[Z+1]:
        t=(f-A)/(Z-A)
        p=curve(t)
        for key,v in p.items():
            setattr(o,key,v);o.keyframe_insert(data_path=key,frame=f)
    linear(o)
def ramp(x):x=min(1,max(0,x));return x*x*(3.-2.*x)
def subtle(c,amp=.00035):
    # Small inertial corrections measured in radians.
    for f in range(A-1,Z+2):
        t=(f-A)/25
        for q,f0 in enumerate((2.312,1.891,3.231)):
            c.rotation_euler[q]+=amp*(sin(t*f0*2.+q*7.)+.2*sin(t*9.7+q*7)+.06*sin(t*23.-q))
        if f==A-1:break
    return c
