"""Build the native scene timeline or the preview timeline in Blender 4.5 LTS.
No edits are made to the source scenes. Paths are stored relative to the project.
Run only through the included render commands or in Blender background mode.
"""
from pathlib import Path
import json,sys
import bpy as b
here=Path(__file__).resolve().parent
root=here.parent
post=root/'02_后期'
sources=root/'01_三维场景'
meta=json.loads((post/'时间轴.json').read_text('utf-8'))
def setrange(st,a,z):
    if hasattr(st,'right_handle'):
        st.right_handle=z+1
        st.left_handle=a
        assert st.left_handle==a and st.right_handle==z+1
    else:
        st.frame_final_end=z+1
        st.frame_final_start=a
        assert st.frame_final_start==a and st.frame_final_end==z+1,(a,z,st.frame_final_start,st.frame_final_end)
    st.select=False
    return st
def setup(sc):
    for obj in list(sc.objects):b.data.objects.remove(obj,do_unlink=True)
    prefs=b.context.preferences
    prefs.filepaths.save_version=0
    prefs.filepaths.file_preview_type='NONE'
    prefs.system.memory_cache_limit=612
    sc.frame_start=1;sc.frame_end=925
    sc.render.engine='BLENDER_WORKBENCH'
    sc.view_settings.view_transform='Standard'
    sc.view_settings.look='None'
    sc.sequencer_colorspace_settings.name='sRGB'
    r=sc.render
    r.resolution_x=3840;r.resolution_y=2160;r.resolution_percentage=100
    r.fps=25;r.fps_base=1.
    r.use_sequencer=True;r.use_compositing=False;r.use_file_extension=True
    if hasattr(r.image_settings,'media_type'):r.image_settings.media_type='VIDEO'
    else:r.image_settings.file_format='FFMPEG'
    r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264'
    r.ffmpeg.constant_rate_factor='PERC_LOSSLESS';r.ffmpeg.ffmpeg_preset='GOOD'
    r.ffmpeg.audio_codec='AAC';r.ffmpeg.audio_mixrate=48000;r.ffmpeg.audio_channels='STEREO';r.ffmpeg.audio_bitrate=256
    r.ffmpeg.gopsize=25;r.ffmpeg.use_max_b_frames=True;r.ffmpeg.max_b_frames=2
    r.threads_mode='FIXED';r.threads=4;r.filepath='//本机输出/时间线/HD_'
    e=sc.sequence_editor_create()
    if hasattr(e,'use_cache_raw'):e.use_cache_raw=False
    if hasattr(e,'use_cache_final'):e.use_cache_final=True
    return e
def pictures(sc,e,mode,source):
    for d in meta['shots']:
        a=d['a'];z=d['z'];label='%02d  '%d['num']+d['title']
        if mode=='live':
            p=sources/d['fn'];assert p.is_file()
            with b.data.libraries.load(str(p),link=True)as (fm,to):
                assert len(fm.scenes)==1
                to.scenes=list(fm.scenes)
            main=to.scenes[0]
            assert main.camera is not None and main.frame_start==a and main.frame_end==z
            st=e.strips.new_scene(label,main,1,a)
            if hasattr(st,'scene_input'):st.scene_input='CAMERA'
            st.multiply_alpha=False
            st.color_multiply=2.**main.view_settings.exposure
        elif mode=='frames':
            p=source/('HD_%04d.png'%a)
            assert p.is_file(),p
            st=e.strips.new_image(label,str(p),1,a)
            for k in range(a+1,z+1):
                p=source/('HD_%04d.png'%k)
                assert p.is_file(),p
                st.elements.append(p.name)
        else:
            assert source.is_file()
            st=e.strips.new_movie(label,str(source),1,1)
            assert abs(st.fps-25)<.0001 and st.frame_duration==925,(st.frame_duration,st.fps)
        setrange(st,a,z);st.channel=1
        assert st.channel==1
        st.blend_type='REPLACE';st.color_tag='COLOR_05' if d['num'] in (1,7,9,10,11,13)else 'COLOR_02'
        sc.timeline_markers.new(label,frame=a)
    return sc
def graphics(sc,e,live=False):
    base=post/('总装字幕'if live else '字幕图层')
    def layer(name,p,layer,a,z):
        assert p.is_file(),p
        st=e.strips.new_image(name,str(p),layer,a)
        st.blend_type='ALPHA_OVER'
        st.transform.scale_x=st.transform.scale_y=sc.render.resolution_x/3840
        if hasattr(st,'alpha_mode'):st.alpha_mode='STRAIGHT'
        setrange(st,a,z)
        return st
    for a,z,key,n in [(1,55,'start','片名衬底'),(56,652,'std','站名衬底'),(653,744,'footer','校区衬底'),(745,848,'std','终点衬底'),(849,925,'end','片尾衬底')]:
        ht=layer(n,base/(key+'.png'),2,a,z)
        ht.color_tag='COLOR_07'
    for d in meta['art']:
        a=d['a'];z=d['z']
        x=layer(d['title'],base/Path(d['file']).name,3,a,z)
        x.color_tag='COLOR_04'
        # Only the opening and closing typography move. Each station has a stable hold.
        if d['i'] in (0,15):
            x.transform.offset_y=0
            for i in range(11):
                frame=a+i
                y=round((.017 if a==1 else .016)*sc.render.resolution_y*(1-i/10.)**2)
                alpha=min(1.,i/(7. if a==1 else 5.))
                x.blend_alpha=alpha;x.keyframe_insert('blend_alpha',frame=frame)
                x.transform.offset_y=y;x.transform.keyframe_insert('offset_y',frame=frame)
    for idx,n,fn in [(4,'环境声与列车',meta['source']),(5,'原创器乐','杭德_原创器乐.wav')]:
        full=post/fn;assert full.is_file(),full
        s=e.strips.new_sound(n,str(full),idx,1);s.volume=1.0
        setrange(s,1,925)
        s.color_tag='COLOR_01'if idx==4 else'COLOR_03'
    for j,tx in enumerate(['三维镜头','字幕底色','站名与片名','列车与环境声','原创器乐'],1):e.channels[j].name=tx
    for action in b.data.actions:
        if action.library:continue
        for layer0 in action.layers:
            for st in layer0.strips:
                for bag in st.channelbags:
                    for fc in bag.fcurves:
                        for point in fc.keyframe_points:point.interpolation='LINEAR'
def build(mode='live',source=None,proj=None,width=3840):
    assert mode in ('live','fast','frames')
    if not source:source=post/meta['master']
    if not proj:proj=root/('杭德市域铁路_三维总装.blend'if mode=='live' else meta['editor'])
    sc=b.context.scene
    sc.name='杭德市域铁路   /   '+{'live':'三维总装','fast':'37 秒剪辑','frames':'成帧合成'}[mode]
    e=setup(sc)
    sc.render.resolution_x=width;sc.render.resolution_y=width*9//16
    if mode=='live':
        sc.sequencer_colorspace_settings.name='Linear Rec.709'
        sc.view_settings.view_transform='AgX'
        sc.view_settings.look='AgX - Medium High Contrast'
    pictures(sc,e,mode,source);graphics(sc,e,mode=='live')
    if mode=='live':
        for t in e.strips:
            if t.channel==3:
                t.multiply_alpha=False
                t.color_multiply=3.68
    e.active_strip=e.strips[0]
    sc.frame_set(323 if mode=='live' else 885)
    area=next(k for k in b.context.screen.areas if k.type=='VIEW_3D')
    area.type='SEQUENCE_EDITOR'
    sp=area.spaces.active;sp.view_type='SEQUENCER_PREVIEW'
    sp.show_region_ui=sp.show_region_toolbar=False
    if hasattr(sp,'proxy_render_size'):sp.proxy_render_size='SCENE'
    if mode=='live' and hasattr(sp,'scene_render_type'):sp.scene_render_type='SOLID'
    b.context.workspace.name='杭德   /   全片时间线'
    memo=b.data.texts.new('00_导览.txt')
    memo.write('杭德市域铁路   /   从西湖，到莫干山下\n37 秒 · 25 fps · 原生画幅 3840 × 2160\n第一轨为三维画面，第二、三轨为文字底色和字幕，第四、五轨为环境声及音乐。\n按 Home 查看完整时间线。校区站从第 610 帧开始，第 653 帧切入校门。第 745 帧进入德清高铁站，第 806 帧切至开门镜头，第 849 帧转向国铁德清站站房。\n'+('本文件直接链接 17 个三维场景，实时预览只适合检查机位。要修改模型，请分别打开 01 目录下的源场景。定稿建议用本地批渲程序逐镜头输出以节约内存。'if mode=='live'else'第一轨为三维渲染后制成的无字幕画面。材质和摄影机在 01 目录中的独立场景里。'))
    sc['片名']='杭德市域铁路'
    sc['时长']='37.00 s'
    sc['时间轴说明']='导览覆盖 25 站，前 24 站两两成组。'
    assert len(e.strips)==40,(len(e.strips),mode)
    assert [sum(1 for k in e.strips if k.channel==n)for n in range(1,6)]==[17,5,16,1,1]
    if mode=='live':
        assert len([k for k in e.strips if k.type=='SCENE'])==17
        assert not [k for k in e.strips if k.type=='MOVIE']
    b.ops.wm.save_as_mainfile(filepath=str(proj),compress=True,relative_remap=False)
    b.ops.file.make_paths_relative()
    sc.render.filepath='//本机输出/时间线/HD_'
    b.ops.wm.save_as_mainfile(filepath=str(proj),compress=True,relative_remap=False)
    print('OK',mode,'strips',len(e.strips),'libraries',len(b.data.libraries),flush=True)
    return sc
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['live']
    assert args[0]in ['live','fast']
    build(args[0])
