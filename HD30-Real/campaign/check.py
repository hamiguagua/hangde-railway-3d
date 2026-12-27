import bpy as b
import pathlib as pl
import sys,json
base=pl.Path(__file__).resolve().parent
src=base.parents[1]/'杭德市域铁路_横竖封面'/'设计源文件'
checks=[]
sources=list(src.glob("*.blend"))
assert len(sources)==2,sources
for project in sources:
    b.ops.wm.open_mainfile(filepath=str(project),load_ui=False)
    s=b.context.scene
    pr=b.context.preferences.addons['cycles'].preferences
    pr.compute_device_type='OPTIX'
    gpu=pr.get_devices_for_type('OPTIX')
    for d in gpu:d.use=d.type=='OPTIX'
    s.cycles.device='GPU' if any(d.type=='OPTIX' for d in gpu) else 'CPU'
    s.cycles.denoising_use_gpu=True
    s.frame_set(s.frame_start)
    r=s.render
    b.ops.file.report_missing_files()
    images=[im for im in b.data.images if im.source=='FILE' and im.users>0]
    missing=[im.filepath for im in images if not im.packed_file]
    external=[f.name for f in b.data.fonts if f.users and f.filepath and not f.packed_file and f.filepath!='<builtin>']
    book=dict(project=project.name,group=s.name,camera=s.camera.name,lens=s.camera.data.lens,dimensions=[r.resolution_x,r.resolution_y],frame=s.frame_current,engine=r.engine,samples=s.cycles.samples,compositor=r.use_compositing,packed_images=sum(bool(im.packed_file)for im in images),missing=missing,external_font=external,linked_libraries=len(b.data.libraries),objects=len(s.objects),train=[o.name for o in s.objects if o.name in ['车厢 1','车厢 2','车厢 3','车厢 4']],has_tower=any(o.name.startswith('八面重檐')for o in s.objects))
    print('QA-BLEND',json.dumps(book,ensure_ascii=False),flush=True)
    assert sorted(book['dimensions'])==[2160,3840]
    assert book['compositor'] and len(book['train'])==4 and book['frame']==s.frame_end
    assert book['has_tower']==project.name.startswith('竖')
    checks.append(book)
    r.resolution_percentage=25
    s.cycles.samples=12
    s.cycles.adaptive_min_samples=8
    r.image_settings.color_depth='8'
    r.filepath=str(base/'proof'/('verify_'+project.name[:2]+'.png'))
    b.ops.render.render(write_still=True)
(base/'work'/'verify_blend.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),'utf-8')
