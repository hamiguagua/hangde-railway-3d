"""Cinematic camera studies for two railway poster sizes. All train and environment geometry linked from the original 3D scenes."""
from math import *
import sys,pathlib,json,time,os
import bpy as b
from mathutils import Vector as V, Matrix as M,Euler
p=pathlib.Path(__file__).resolve().parent
base=p.parents[1]/'杭德市域铁路_写实版37秒'/'01_三维场景'
pub=p.parents[1]/'杭德市域铁路_横竖封面'/'设计源文件'
args=sys.argv[sys.argv.index('--')+1:]
for output_dir in [p/'proof',p/'frames',pub]:output_dir.mkdir(parents=True,exist_ok=True)
batch=json.loads((p/'work'/args[0]).read_text('utf8'))
def rgb(s):
    return tuple((int(s[i:i+2],16)/255)**2.2 for i in (0,2,4))
def scene(n):
    b.ops.wm.open_mainfile(filepath=str(next(base.glob('%02d_*.blend'%n))))
    s=b.context.scene
    pr=b.context.preferences.addons['cycles'].preferences
    pr.compute_device_type='OPTIX'
    gpu=pr.get_devices_for_type('OPTIX')
    for d in gpu:d.use=d.type=='OPTIX'
    s.cycles.device='GPU'if any(d.type=='OPTIX'for d in gpu)else'CPU'
    s.cycles.denoising_use_gpu=True
    b.context.preferences.filepaths.save_version=0
    b.context.preferences.filepaths.file_preview_type='NONE'
    return s
def sun(az,alt,power,c,r):
    ob=b.data.objects.new('日照  │  '+str(az),b.data.lights.new('日光','SUN'))
    sc.collection.objects.link(ob)
    loc=V((cos(radians(az))*cos(radians(alt)),sin(radians(az))*cos(radians(alt)),sin(radians(alt))))*1000
    ob.location=loc;ob.rotation_euler=(-loc).to_track_quat('-Z','Y').to_euler()
    ob.data.color=rgb(c);ob.data.energy=power;ob.data.angle=radians(r)
    return ob
def lookat(cam,v,roll=0):
    cam.rotation_euler=((V(v)-cam.location).to_track_quat('-Z','Y').to_matrix()@M.Rotation(radians(roll),3,'Z')).to_euler()
def setupcam(q):
    global cx,cy,az,F,d,theta,aspect,front,eye,at,fr
    fr=q.get('fr',322)
    sc.frame_set(fr)
    front=b.data.objects['车厢 1'].matrix_world.to_translation()
    aspect=9/16 if q.get('port')else 16/9
    body=V((front.x,front.y,1.95))
    dist=q.get('dist',22);deg=q.get('yaw',19)
    theta=radians(deg)
    eye=V((body.x-dist*cos(theta),body.y+dist*sin(theta),q.get('height',2.45)))
    F=q.get('f',51)
    # Level optical axis. Off-axis film shift instead of tilting the camera.
    cx,cy=q.get('anchor',[.73,.66])
    az=-deg
    at=V((body.x,body.y,eye.z))
    cam=b.data.objects.new('封面机位 │ '+q['tag'],b.data.cameras.new('定焦镜头'))
    sc.collection.objects.link(cam)
    cam.data.lens=F;cam.data.sensor_fit='HORIZONTAL'
    cam.data.sensor_width=36;cam.data.clip_end=7200;cam.data.clip_start=.065
    cam.location=eye;lookat(cam,at,q.get('roll',0))
    cam.data.shift_x=.5-cx
    cam.data.shift_y=(cy-.5)/aspect+(body.z-eye.z)/dist*F/36
    sc.camera=cam
    cam.data.dof.use_dof=True
    cam.data.dof.aperture_fstop=q.get('ap',4.5)
    cam.data.dof.aperture_blades=9
    cam.data.dof.focus_distance=(body-eye).length+.8
    print('POSE',q['tag'],cam.location,front,'shift',cam.data.shift_x,cam.data.shift_y,flush=True)
    return cam
def sky(q):
    for o in sc.objects:
        if o.type=='LIGHT' and o.data.type=='SUN':o.hide_render=True
    name=q.get('dome','industrial_sunset_02_puresky')
    w=sc.world.node_tree
    w.nodes.clear()
    def node(t):return w.nodes.new('ShaderNode'+t)
    def ln(a,i,b,j):w.links.new(a.outputs[i],b.inputs[j])
    coord=node('TexCoord');mp=node('Mapping');ln(coord,'Generated',mp,0)
    rad=node('TexEnvironment')
    rad.image=b.data.images.load(str(p.parent/'tex/sky'/(name+'.hdr')),check_existing=True)
    ln(mp,0,rad,0)
    sr,sh=q.get('disk',[.84,.295])
    sunaz=az+degrees(atan((cx-sr)*36/F))
    sunalt=degrees(atan((sc.camera.data.shift_y+(.5-sh)/aspect)*36/F))
    mp.inputs['Rotation'].default_value[2]=radians(-35.96-sunaz+q.get('phase',0))
    mp.inputs['Location'].default_value[2]=-sin(radians(sunalt-.0))+.0354+q.get('vertical',0)
    if q.get('tint'):
        t=node('MixRGB');t.blend_type='MULTIPLY';t.inputs[0].default_value=1;t.inputs[2].default_value=rgb(q.get('tint'))+(1,)
        ln(rad,0,t,1);rad=t
    ray=node('LightPath')
    def bg(amt):
        s=node('Background');ln(rad,0,s,0);s.inputs[1].default_value=amt;return s
    diff=bg(q.get('amb',.515));refl=bg(q.get('refl',.615));vision=bg(q.get('sky',.49))
    a=node('MixShader');ln(ray,'Is Glossy Ray',a,0);ln(diff,0,a,1);ln(refl,0,a,2)
    b1=node('MixShader');ln(ray,'Is Camera Ray',b1,0);ln(a,0,b1,1);ln(vision,0,b1,2)
    out=node('OutputWorld');ln(b1,0,out,0)
    for i,s in enumerate(w.nodes):s.location=(-1330+(i%6)*310,320-i//6*660)
    sun(sunaz,sunalt,q.get('sun',3.3),q.get('sc','ffb76f'),q.get('sa',1.12))
    sun(az+q.get('fillangle',144),q.get('fillalt',25),q.get('fill',2.135),q.get('fc','e1eaff'),q.get('fa',26))
    if q.get('edge'):sun(q.get('edgeangle',61),q.get('edgealt',12),q.get('edge'),q.get('ec','ffcf8b'),q.get('ea',1.35))
    sc.view_settings.exposure=q.get('ev',0)
    sc.view_settings.look='AgX - '+q.get('contrast','Medium High Contrast')
    print('DAWN',sunaz,sunalt,flush=True)
def visible(q):
    if q.get('n',7)!=7:return
    for c in b.data.collections:
        if c.name.startswith(('25 ','27 ','28 ')): c.hide_render=q.get('wire','plain')=='none'
        if c.name.startswith('44 '):
            for o in c.objects:
                if o.type=='MESH':o.hide_render=q.get('wire','plain')=='none'
    for ob in sc.objects:
        if ob.name.startswith('弧形龙骨'):ob.hide_render=q.get('screen',False)==False
        if ob.name.startswith('山脊起伏'):
            z=q.get('ridge',1.39)
            ob.scale.z=z
            ob.location.z=11*(z-1)
exec((p/'morning.py').read_text('utf8'))
exec((p/'depth.py').read_text('utf8'))
def render(q):
    cam=setupcam(q)
    sky(q);visible(q)
    motifs(q);soften(q);ridges(q)
    if 'pane' in q:
        tr,reflect,color,light=q['pane']
        for mt in b.data.materials:
            if not mt.name.startswith('10 低铁前风挡'):continue
            nt=mt.node_tree
            f=next(n for n in nt.nodes if n.type=='MATH' and n.operation=='MULTIPLY_ADD')
            f.inputs[2].default_value=reflect;f.inputs[1].default_value=.99-reflect
            g=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
            g.inputs[0].default_value=rgb(tr)+(1.,)
            shader=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
            shader.inputs['Base Color'].default_value=rgb(color)+(1.,)
        for o in sc.objects:
            if o.type=='LIGHT' and o.name.startswith(('驾驶室灯组','驾驶舱天光')):o.data.energy*=light
    n=q.get('size',960)
    r=sc.render
    r.resolution_x,r.resolution_y=((9*n//16,n) if q.get('port')else(n,n*9//16))
    r.resolution_percentage=100
    r.use_motion_blur=False
    r.use_sequencer=False;r.use_compositing=False
    r.film_transparent=False
    gate(sc,q)
    r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
    r.image_settings.color_depth='16'if n>2200 else '8'
    sc.cycles.samples=q.get('spp',10)
    sc.cycles.use_adaptive_sampling=True
    sc.cycles.adaptive_min_samples=min(q.get('spp',10),24)
    sc.cycles.adaptive_threshold=.006 if n>=2200 else .031
    sc.cycles.use_denoising=True
    sc.cycles.max_bounces=8
    sc.cycles.transparent_max_bounces=12
    sc.cycles.glossy_bounces=4
    sc.cycles.transmission_bounces=6
    r.filepath=str(p/('frames' if n>=2200 else'proof')/(q['tag']+'.png'))
    if q.get('save'):
        sc.name=q['save']
        for o in list(sc.objects):
            if o.type=='CAMERA'and o!=cam:b.data.objects.remove(o,do_unlink=True)
        sc['封面使用说明']='F12 渲染无字画面。标题、副题和印章可在同目录的分层 PSD 里分别调整。'
        sc['画面说明']='本画面用于概念宣传。线路和远景为艺术化构图。'
        sc.timeline_markers.clear()
        sc.timeline_markers.new(q['save'],frame=fr)
        sc.frame_set(fr)
        for area in b.context.screen.areas:
            if area.type=='VIEW_3D':
                sp=area.spaces.active
                sp.camera=cam
                sp.region_3d.view_perspective='CAMERA'
                sp.region_3d.view_camera_zoom=12.0 if not q.get('port') else -9.0
                sp.region_3d.view_camera_offset=(0,0)
                sp.overlay.show_overlays=False
                sp.shading.type='SOLID'
                sp.shading.color_type='MATERIAL'
                sp.clip_end=7800
        for ob in sc.objects:
            if ob.hide_render and ob.type in {'MESH','LIGHT','CURVE'}:ob.hide_set(True)
        b.ops.file.pack_all()
        tmp=r.filepath
        r.filepath='//渲染输出/'+q['tag']+'.png'
        sc.frame_start=sc.frame_end=fr
        b.ops.wm.save_as_mainfile(filepath=str(pub/(q['save']+'.blend')),compress=True,relative_remap=False)
        r.filepath=tmp
    b.ops.render.render(write_still=True)
    print('READY',q['tag'],flush=True)
loaded=None
for q in batch:
    if True:
        loaded=q.get('n',7)
        sc=scene(loaded)
    render(q)
