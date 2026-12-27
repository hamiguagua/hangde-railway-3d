from pathlib import Path
import sys,importlib,time,gc
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here)]
from cinema import *
startat=time.monotonic()
m=init()
importlib.import_module(shot['module']).build(m)
if opt('nose','')=='loft':
    from noseform import finaltouch
    finaltouch(m)
r=scene.render
# The distance-fog emission component must not turn every single leaf into an area lamp.
for ma in b.data.materials:
    if hasattr(ma,'cycles') and hasattr(ma.cycles,'emission_sampling'):ma.cycles.emission_sampling='NONE'
if hasattr(scene.cycles,'use_light_tree'):scene.cycles.use_light_tree=K in ('platform','head','eyes','interior','station','plaza','arrival','open')
scene.world.cycles.sampling_method='MANUAL'
scene.world.cycles.sample_map_resolution=1024
scene.frame_set((A+Z)//2);b.context.view_layer.update()
scene.timeline_markers.new(shot['title'],frame=A)
print('SCENE',K,'objects',len(scene.objects),'triangles',sum(len(q.loops)-2*len(q.polygons)for q in b.data.meshes),'built',round(time.monotonic()-startat,1),flush=True)
for im in list(b.data.images):
    if im.users and im.source=='FILE':
        print('PBR',im.name,im.filepath,flush=True)
        if not im.packed_file:im.pack()
        im.filepath='//PBR/'+Path(im.filepath).name
    if im.source in ('MOVIE','SEQUENCE'):raise AssertionError(im.name)
scene['制作版本']='37 秒 · 三维写实版'
scene['镜头说明']='摄影机、列车及建筑均为真实三维场景，材质和照明贴图内置。'
scene['材质来源']='Poly Haven CC0，详见工程内的署名表。'
r.filepath='//../本机输出/独立镜头/'+K+'/HD_####'
scene.cycles.adaptive_threshold=.012
scene.cycles.adaptive_min_samples=14
scene.cycles.use_animated_seed=False
r.resolution_x=int(opt('native',1920));r.resolution_y=r.resolution_x*9//16
scene['输出']='25 fps / %d × %d / %04d—%04d 帧'%(r.resolution_x,r.resolution_y,A,Z)
scene.cycles.sample_clamp_direct=42.
if r.resolution_x>=3000:
    scene.cycles.adaptive_threshold=.018
    scene.cycles.adaptive_min_samples=12
    r.filter_size=1.37
    scene.cycles.use_auto_tile=False
for area in b.context.screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active
        v.clip_end=5600;v.clip_start=.024
        v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=11
        v.overlay.show_overlays=False
        v.shading.type='SOLID';v.shading.color_type='MATERIAL'
        v.shading.show_cavity=True
b.context.workspace.name='三维场景'
scene.cycles.samples=int(opt('spp',scene.cycles.samples))
if 'save' in args:
    if not opt('candidate',''):
        raise ValueError('请设置 candidate 参数，将试验场景保存在 versions 中。')
    if not opt('candidate','').replace('-','').replace('_','').isalnum():
        raise ValueError('请检查 candidate 目录名。')
    if opt('candidate',''):
        sets=work/'versions'/opt('candidate','')
        sets.mkdir(exist_ok=True,parents=True)
    b.context.preferences.filepaths.save_version=0
    b.context.preferences.filepaths.file_preview_type='NONE'
    assert not any(o.type=='FONT' for o in b.data.objects)
    for fo in list(b.data.fonts):
        if fo.filepath.startswith('C:'):b.data.fonts.remove(fo,do_unlink=True)
    for o in list(b.data.objects):
        if not o.users:b.data.objects.remove(o,do_unlink=True)
    b.ops.wm.save_as_mainfile(filepath=str(sets/shot['fn']),compress=True,relative_remap=False)
    print('SAVED',shot['fn'],flush=True)
if not 'noshow'in args:
    # Preview renders always go into the working folder, separate from final frames.
    r.resolution_x=int(opt('w',960));r.resolution_y=int(opt('h',r.resolution_x*9//16))
    if 'noblur'in args:r.use_motion_blur=False
    scene.cycles.samples=int(opt('samples',8))
    scene.cycles.adaptive_min_samples=1
    if not any(i.startswith('device=') for i in args):args.append('device=optix')
    configgpu()
    if opt('device','').lower()=='cpu':
        scene.cycles.device='CPU'
        scene.cycles.denoising_use_gpu=False
        r.threads_mode='FIXED';r.threads=int(opt('workers',5))
    if opt('crop',''):
        r.use_border=True;r.use_crop_to_border=True
        r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=[float(q)for q in opt('crop','').split(',')]
    for frame in opt('f','m').split(','):
        time1={'m':(A+Z)//2,'a':A,'z':Z}
        fr=time1[frame]if frame in time1 else int(frame)
        scene.frame_set(fr);r.filepath=str(work/'look'/(K+'_'+opt('tag','s1')+'_'+frame+'.png'))
        b.ops.render.render(write_still=True)
    print('DONE',K,round(time.monotonic()-startat,1))
