"""Apply temporary renderer preferences for one scene in one subprocess."""
import bpy as b,os
sc=b.context.scene
mode=os.environ.get('HD_DEVICE','AUTO').strip().upper() or 'AUTO'
opts=['OPTIX','CUDA','HIP','METAL','ONEAPI'] if mode=='AUTO' else [mode]
sc.cycles.device='CPU'
sc.cycles.denoising_use_gpu=False
for backend in opts:
    if backend=='CPU':break
    try:
        pref=b.context.preferences.addons['cycles'].preferences
        pref.compute_device_type=backend
        dev=pref.get_devices_for_type(backend)
        use=[d for d in dev if d.type==backend]
        if not use:continue
        for d in dev:d.use=d.type==backend
        sc.cycles.device='GPU'
        sc.cycles.denoising_use_gpu=True
        print('Cycles',backend,', '.join(d.name for d in use),flush=True)
        break
    except Exception as exc:
        print(backend,'unavailable',type(exc).__name__)
r=sc.render
width=int(os.environ.get('HD_TARGET','3840'))
r.resolution_x=width;r.resolution_y=width*9//16;r.resolution_percentage=100
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
r.use_file_extension=True
if os.environ.get('HD_ALTCAM')=='1':
    sc.camera=next(c for c in sc.objects if c.type=='CAMERA' and c.name.startswith('备用机位'))
if os.environ.get('HD_TUNE')=='high':
    sc.cycles.samples=max(128,sc.cycles.samples)
    sc.cycles.adaptive_min_samples=28
    sc.cycles.adaptive_threshold=.008
elif width in (960,1280):
    sc.cycles.samples=12
    sc.cycles.adaptive_min_samples=6
    sc.cycles.adaptive_threshold=.032
print('Scene',sc.name,sc.camera.name,'render',sc.cycles.device,'samples',sc.cycles.samples,'pixels',r.resolution_x,r.resolution_y,flush=True)
