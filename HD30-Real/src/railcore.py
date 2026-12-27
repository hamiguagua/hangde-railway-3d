from pathlib import Path
import sys, math, random, time, os, json
from math import pi,cos,sin,atan2,sqrt,radians
import bpy as b
import mathutils as mu
from mathutils import Vector as V, Matrix as M
base=Path(__file__).resolve().parent
project=base.parent/'look'
project.mkdir(exist_ok=True)
scene=b.context.scene
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def opt(s,default):return next((t.split('=',1)[-1]for t in args if t.startswith(s+'=')),default)
def start():
    b.context.preferences.filepaths.save_version=0
    b.context.preferences.system.memory_cache_limit=640
    for ob in list(b.data.objects):b.data.objects.remove(ob,do_unlink=True)
    for c in list(b.data.collections):b.data.collections.remove(c)
    for mat in list(b.data.materials):b.data.materials.remove(mat)
    scene.name='杭德市域铁路 | 高架试镜'
    scene.unit_settings.system='METRIC'
    scene.unit_settings.length_unit='METERS'
    scene.frame_start=1;scene.frame_end=120
    r=scene.render
    r.fps=25;r.fps_base=1.0;r.resolution_x=1920;r.resolution_y=1080;r.resolution_percentage=100
    r.engine='CYCLES';scene.cycles.device='CPU'
    r.threads_mode='FIXED';r.threads=3
    r.film_transparent=False;r.use_motion_blur=True;r.motion_blur_shutter=.42
    scene.cycles.samples=32
    scene.cycles.use_denoising=True
    scene.cycles.use_denoising=True;scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=3
    scene.cycles.transparent_max_bounces=8;scene.cycles.transmission_bounces=3;scene.cycles.use_adaptive_sampling=True
    scene.cycles.adaptive_threshold=.028;scene.cycles.sample_clamp_indirect=3
    scene.view_settings.view_transform='AgX'
    try:scene.view_settings.look='AgX - Medium High Contrast'
    except:pass
    scene.view_settings.exposure=float(opt('ev',.265))
    r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
    r.filepath='//frames/HD_'
    global deck
    deck=collection('00  ·  场景')
def collection(name):
    c=b.data.collections.new(name);scene.collection.children.link(c);return c
def select(c):
    global deck
    deck=c
def empty(name,parent=None,loc=(0,0,0)):
    o=b.data.objects.new(name,None);deck.objects.link(o);o.parent=parent;o.location=loc;o.empty_display_type='PLAIN_AXES';o.empty_display_size=.4
    return o
def col(x):
    if type(x) is str:
        z=x.lstrip('#')
        sr=[int(z[i:i+2],16)/255 for i in [0,2,4]]
        return tuple((k/12.92 if k<=.04045 else ((k+.055)/1.055)**2.4)for k in sr)+(1.,)
    return (*x,1.)if len(x)==3 else x
def nod(nt,id,**kwargs):
    a=nt.nodes.new('ShaderNode'+id)
    for k,v in kwargs.items():setattr(a,k,v)
    return a
def link(nt,a,key,c,k):nt.links.new(a.outputs[key],c.inputs[k])
def val(n,k,v):
    if k in n.inputs:n.inputs[k].default_value=v
def material(name,hex,rough=.4,metal=0,coat=0,micro=0,noise=0,em=0,tint=None,fog=0):
    m=b.data.materials.new(name);m.use_nodes=True;m.diffuse_color=col(hex)
    nt=m.node_tree;p=nt.nodes.get('Principled BSDF');out=nt.nodes.get('Material Output')
    val(p,'Base Color',col(hex));val(p,'Metallic',metal);val(p,'Roughness',rough)
    val(p,'Coat Weight',coat);val(p,'Coat Roughness',max(.08,rough*.6))
    if em:val(p,'Emission Color',col(hex));val(p,'Emission Strength',em)
    if micro or noise:
        tc=nod(nt,'TexCoord');q=nod(nt,'TexNoise');link(nt,tc,'Object',q,'Vector')
        val(q,'Scale',noise or 44);val(q,'Detail',5.);val(q,'Roughness',.65)
        if micro:
            bump=nod(nt,'Bump');val(bump,'Strength',.25);val(bump,'Distance',micro);link(nt,q,'Fac',bump,'Height');link(nt,bump,0,p,'Normal')
        if noise:
            ramp=nod(nt,'ValToRGB');a,z=ramp.color_ramp.elements
            a.position=.27;z.position=.74;a.color=tuple(v*.61 for v in col(hex)[:3])+(1.,);z.color=tuple(min(v*1.17+.007,1) for v in col(hex)[:3])+(1.,)
            link(nt,q,'Fac',ramp,'Fac');link(nt,ramp,'Color',p,'Base Color')
    last=p
    if tint:
        a=nod(nt,'BsdfTransparent');val(a,'Color',col(tint))
        k=nod(nt,'Fresnel');val(k,'IOR',1.54)
        # Keep the glass response symmetric on each side of the car.
        g=nod(nt,'NewGeometry');dot=nod(nt,'VectorMath',operation='DOT_PRODUCT')
        link(nt,g,'Normal',dot,0);link(nt,g,'Incoming',dot,1)
        inv=nod(nt,'Math',operation='SUBTRACT');inv.inputs[0].default_value=1
        link(nt,dot,'Value',inv,1)
        fc=nod(nt,'Math',operation='POWER');link(nt,inv,0,fc,0);fc.inputs[1].default_value=4.2
        adj=nod(nt,'Math',operation='MULTIPLY_ADD');adj.inputs[1].default_value=.68;adj.inputs[2].default_value=.465 if tint.startswith("bd") else .33
        link(nt,fc,0,adj,0)
        mx=nod(nt,'MixShader');link(nt,adj,0,mx,0);link(nt,a,0,mx,1);link(nt,p,0,mx,2);last=mx
    if fog:
        cam=nod(nt,'CameraData');q=nod(nt,'Math',operation='MULTIPLY');q.inputs[1].default_value=-.74/fog
        link(nt,cam,'View Distance',q,0)
        e=nod(nt,'Math',operation='EXPONENT');link(nt,q,0,e,0)
        amb=nod(nt,'Emission');val(amb,'Color',(.626,.775,.93,1.));val(amb,'Strength',1.)
        mx=nod(nt,'MixShader');link(nt,e,0,mx,0);link(nt,amb,0,mx,1);link(nt,last,0,mx,2);last=mx
    link(nt,last,0,out,'Surface')
    used=set()
    def arrange(n,x,y):
        if n.name in used:return
        used.add(n.name);n.location=(x,y)
        for k,i in enumerate([i for i in n.inputs if i.is_linked]):
            for a in i.links:arrange(a.from_node,x-330,y-420*k)
    arrange(out,500,0)
    return m
def rounded(pts,dist=.05,n=4):
    result=[]
    for i,v in enumerate(pts):
        a=V(pts[i-1]);b1=V(v);z=V(pts[(i+1)%len(pts)])
        q=min(dist,(a-b1).length*.45,(z-b1).length*.45)
        p=b1+(a-b1).normalized()*q;r=b1+(z-b1).normalized()*q
        for j in range(n+1):
            t=j/n;result.append(tuple(p*(1-t)**2+2*t*(1-t)*b1+t*t*r))
    return result
def rr(a,z,w,h,r=.065,steps=4):
    pts=[]
    for x,y,ang in [(a+w/2-r,z+h/2-r,0),(a-w/2+r,z+h/2-r,pi/2),(a-w/2+r,z-h/2+r,pi),(a+w/2-r,z-h/2+r,1.5*pi)]:
        for j in range(steps+1):
            alpha=ang+pi*j/2/steps;pts.append((x+r*cos(alpha),y+r*sin(alpha)))
    return pts
class Build:
    def __init__(self):
        self.verts=[];self.faces=[];self.ids=[];self.mats={};self.smooth=[]
    def face(self,idx,mat,sm=False):
        self.faces.append(idx);self.ids.append(self.mats.setdefault(mat,len(self.mats)));self.smooth.append(sm)
    def poly(self,vs,mat,sm=False):
        a=len(self.verts);self.verts.extend(vs);self.face(tuple(range(a,len(self.verts))),mat,sm)
    def quad(self,a,z,c,d,mat,sm=False):self.poly([a,z,c,d],mat,sm)
    def join(self,u,v,m,closed=True,sm=False):
        assert len(u)==len(v)
        n=len(u);i=len(self.verts);self.verts.extend(u);self.verts.extend(v)
        for j in range(n if closed else n-1):
            k=(j+1)%n;self.face((i+j,i+k,i+n+k,i+n+j),m,sm)
    def box(self,x,y,z,dx,dy,dz,mat,rot=None):
        if type(rot) in (list,tuple):rot=mu.Euler(rot).to_matrix()
        a=len(self.verts)
        for k in (-.5,.5):
            for i,j in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)):
                if rot is None:u,v,w=i*dx,j*dy,k*dz
                else:u,v,w=rot@V((dx*i,dy*j,dz*k))
                self.verts.append((x+u,y+v,z+w))
        for row in [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:self.face(tuple(a+q for q in row),mat)
    def beam(self,p,q,w,d,mat):
        a,z=V(p),V(q);rot=(z-a).to_track_quat('Z','Y').to_matrix()
        self.box(*((a+z)*.5),w,d,(z-a).length,mat,rot)
    def rod(self,p,q,r,mat,s=8,r2=None,cap=True,sm=True):
        a=V(p);z=V(q);delta=z-a
        if delta.length<.000001:return
        n=delta.normalized();i=n.orthogonal().normalized();j=n.cross(i)
        tang=[cos(2*pi*h/s)*i+sin(2*pi*h/s)*j for h in range(s)]
        iv=len(self.verts)
        self.join([tuple(a+r*t)for t in tang],[tuple(z+(r if r2 is None else r2)*t)for t in tang],mat,True,sm)
        if cap:self.face(tuple(range(iv+s-1,iv-1,-1)),mat);self.face(tuple(range(iv+s,iv+2*s)),mat)
    def pipe(self,pts,r,m,s=8):
        for p,q in zip(pts,pts[1:]):self.rod(p,q,r,m,s)
    def bake(self,name,parent=None,bevel=0,angle=.45,location=(0,0,0),segments=2,linkall=True):
        mesh=b.data.meshes.new(name)
        mesh.from_pydata(self.verts,[],self.faces)
        for m in self.mats:mesh.materials.append(m)
        mesh.polygons.foreach_set('material_index',self.ids);mesh.polygons.foreach_set('use_smooth',self.smooth)
        mesh.update();o=b.data.objects.new(name,mesh);o.parent=parent;o.location=location
        if linkall:deck.objects.link(o)
        if bevel:
            mod=o.modifiers.new('边缘高光','BEVEL')
            mod.width=bevel;mod.segments=segments;mod.limit_method='ANGLE';mod.angle_limit=angle;mod.harden_normals=True
        return o
def instance(o,name,loc,parent=None,rot=0,scale=(1,1,1)):
    c=o.copy();c.animation_data_clear();c.name=name;c.location=loc;c.scale=scale;c.parent=parent;c.rotation_euler=(0,0,rot);deck.objects.link(c);return c
def linear(o):
    if not o.animation_data:return
    act=o.animation_data.action
    for layer in act.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for pt in fc.keyframe_points:pt.interpolation='LINEAR'
                    fc.extrapolation='LINEAR'
def aim(o,at):
    q=(V(at)-o.location).to_track_quat('-Z','Y');o.rotation_euler=q.to_euler('XYZ',o.rotation_euler)
def world(src='kloppenheim_06_puresky',rotation=2.2,strength=.58,power=2.2,angle=(-.61,.96,.82)):
    w=scene.world;nt=w.node_tree;nt.nodes.clear()
    c=nod(nt,'TexCoord');mp=nod(nt,'Mapping');mp.inputs['Rotation'].default_value[2]=rotation
    link(nt,c,'Generated',mp,0)
    hd=nod(nt,'TexEnvironment');hd.image=b.data.images.load(str((base.parent/'tex/sky')/(src+'.hdr')));link(nt,mp,0,hd,0)
    hd.image.pack();hd.image.filepath='//'+src+'.hdr'
    bg=nod(nt,'Background');bg.inputs['Strength'].default_value=strength
    link(nt,hd,'Color',bg,'Color');out=nod(nt,'OutputWorld');# Vary only the luminosity of the photographed sky reaching the virtual lens.
    surface=nod(nt,'Background');link(nt,hd,'Color',surface,'Color')
    surface.inputs['Strength'].default_value=strength*3.12
    path=nod(nt,'LightPath');mix=nod(nt,'MixShader')
    link(nt,path,'Is Camera Ray',mix,0);link(nt,bg,0,mix,1);link(nt,surface,0,mix,2);link(nt,mix,0,out,'Surface')
    path.location=(900,500);mix.location=(1200,100);surface.location=(900,270)
    for i,s in enumerate([c,mp,hd,bg,out]):s.location=(i*310,0)
    l=b.data.lights.new('柔和日光','SUN');l.energy=power;l.color=(1,.928,.793);l.angle=.105
    sun=b.data.objects.new('太阳 · 晨光',l);deck.objects.link(sun);sun.rotation_euler=(-V(angle)).to_track_quat('-Z','Y').to_euler()
def configgpu():
    kind=opt('device','cpu').upper()
    if kind in ('CUDA','OPTIX'):
        p=b.context.preferences.addons['cycles'].preferences;p.compute_device_type=kind
        for d in p.get_devices_for_type(kind):d.use=d.type==kind
        scene.cycles.denoiser='OPENIMAGEDENOISE'
        if hasattr(scene.cycles,'denoising_use_gpu'):scene.cycles.denoising_use_gpu=True
        scene.cycles.device='GPU'
def preview(f):
    r=scene.render
    r.resolution_x=int(opt('w',864));r.resolution_y=int(opt('h',r.resolution_x*9/16));r.resolution_percentage=100
    scene.cycles.samples=int(opt('samples',5))
    if 'noblur' in args:r.use_motion_blur=False
    scene.frame_set(f)
    r.filepath=str(base/(opt('tag','test')+'_'+str(f)+'.png'))
    configgpu()
    b.ops.render.render(write_still=True)
def matlib():
    global symbol
    m={}
    def a(id,*args,**kw):m[id]=material(*args,**kw)
    a('shell','01 车身  |  珍珠白','f3f4f4',.235,.195,.46,.00021)
    a('metal','02 头罩  |  金属银','b5bfca',.315,.48,.41,.00020)
    a('facet','03 折光纹饰','f1f4f6',.33,.15,.18)
    a('strip','04 杭德黄','ffbf00',.23,.08,.49)
    a('mark','05 门框黄','ffc700',.23,.12,.47)
    a('ink','06 黑釉','11161e',.089,.22,.68)
    a('mask','07 前罩  |  石墨','292f37',.205,.25,.39)
    a('seal','08 橡胶','111317',.58)
    a('wglass','09 低铁隔热玻璃','bfdedb',.049,.98,tint='9bc9bd')
    a('front','10 司机窗玻璃','cadbe1',.038,.93,tint='bddee1')
    a('hub','11 磨砂铝','9da4aa',.32,.72)
    a('chrome','12 镀铬','bdc8cc',.145,.92)
    a('iron','13 机架','424950',.37,.62,.04,.0007)
    a('grim','14 底盘','303235',.49,.55,.02,.0008)
    a('void','15 夹缝','090a0c',.66)
    a('red','16 绝缘红','dc251f',.26,.08,.34)
    a('led','17 行车灯','f9fbff',.13,.48,.12,em=4.5)
    a('hot','18 灯芯','edffff',.08,.42,.10,em=10.)
    a('back','19 尾灯','ff2121',.2,.36,.15,em=3.6)
    a('read','20 红色点阵','ff431c',.25,.04,em=3.55)
    a('seat','21 客室座椅','f6c63c',.35,.08,.3)
    a('lit','22 客室照明','fff3d6',.37,em=3.1)
    a('ceiling','23 浅色内饰','e7e9e8',.44)
    a('floor','24 防滑地面','646567',.66)
    a('blue','25 仪表蓝','82bfdf',.34,.21)
    a('display','26 信息屏','83d1ff',.43,.2,em=.65)
    a('steel','27 接触网  |  镀锌','939a9a',.42,.5,.05,.0007,.75)
    a('insul','28 绝缘子','4b3125',.25,.35,.4)
    a('wire','29 接触线','4f4942',.45,.62)
    a('rail','30 钢轨','686968',.24,.82)
    a('brown','31 轨腰','76513c',.59,.52,.0,.0012,5.6)
    a('con','32 箱梁清水混凝土','c5c3c0',.66,0,0,.0029,1.7)
    a('bed','33 道床','8a8d88',.75,.035,0,.004,4.4)
    a('pave','34 枕轨','b2b2ac',.68,.035,0,.004,3.1)
    a('board','35 线路铭牌','144881',.36,.19)
    return m
