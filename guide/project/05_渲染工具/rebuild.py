"""杭德 37 秒本机批渲。Run with the supplied Blender 4.5 launcher."""
from pathlib import Path
from datetime import datetime
import io,os,sys,subprocess,tempfile,shutil,hashlib,struct,zlib,itertools,json
import bpy as b
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
root=here.parent
sys.path.insert(0,str(here))
from encode import meta,find_ffmpeg,compose,master,N
bl=Path(b.app.binary_path)
shots=meta['shots']
sets=root/'01_三维场景'
assert len(shots)==17 and shots[0]['a']==1 and shots[-1]['z']==N
presets={'probe':960,'draft':1280,'hd':1920,'full':3840,'high':3840,'still':3840,'shot':3840,'axis':3840,'edit':3840}
def valid(p,w):
    try:
        if not p.is_file() or p.stat().st_size<2048:return False
        with p.open('rb') as f:
            if f.read(8)!=b'\x89PNG\r\n\x1a\n':return False
            ok=False
            while True:
                size,name=struct.unpack('>I4s',f.read(8))
                if size>150000000:return False
                buf=f.read(size)
                if len(buf)!=size or zlib.crc32(buf,zlib.crc32(name))!=struct.unpack('>I',f.read(4))[0]:return False
                if name==b'IHDR':ok=struct.unpack('>II',buf[:8])==(w,w*9//16)
                if name==b'IEND':return ok and size==0
    except (OSError,ValueError,struct.error):return False
def sha(file):
    h=hashlib.sha256()
    with file.open('rb') as f:
        for buf in iter(lambda:f.read(1024*1024),b''):h.update(buf)
    return h.hexdigest()
def local_number(s,mi,ma):
    s=str(s).strip()
    if not(s.isdecimal()and len(s)<=4 and mi<=int(s)<=ma):raise ValueError('请输入 %s 至 %s 之间的整数。'%(mi,ma))
    return int(s)
def render(frames,d,w,mode,a,z):
    src=sets/d['fn']
    assert src.is_file(),src
    env=dict(os.environ,PYTHONUTF8='1',HD_TUNE=mode,HD_TARGET=str(w),HD_ALTCAM='1'if mode=='axis' else '0')
    device=env.get('HD_DEVICE','AUTO').upper()
    def missing():return [i for i in range(a,z+1)if not valid(frames/('HD_%04d.png'%i),w)]
    for engine in ([device,'CPU'] if device!='CPU' else ['CPU']):
        env['HD_DEVICE']=engine
        todo=missing()
        if not todo:return
        threads=max(1,min((os.cpu_count() or 4)-1,12 if engine=='CPU' else 5))
        for _,g in itertools.groupby(enumerate(todo),lambda q:q[1]-q[0]):
            group=[i for j,i in g]
            print('\n[%02d/17]'%d['num'],d['title'],group[0],'—',group[-1],engine,flush=True)
            cmd=[str(bl),'-b','--factory-startup','--disable-autoexec',str(src),'-t',str(threads),'--python-exit-code','8',
                 '-P',str(here/'device.py'),'-o',str(frames/'HD_####'),'-s',str(group[0]),'-e',str(group[-1]),'-F','PNG','-a']
            if subprocess.run(cmd,env=env).returncode:break
        if not missing():return
        if engine!='CPU':print('切换到 CPU 并保留完整帧。',flush=True)
    raise RuntimeError('镜头未渲染完毕，请查看终端日志及磁盘剩余空间。')
def edit(out):
    project=root/meta['editor']
    if not project.is_file():raise FileNotFoundError(project)
    check=("import bpy,pathlib; sc=bpy.context.scene; r=sc.render; "
           "ok=sc.frame_start==1 and sc.frame_end==925 and sc.frame_step==1 and r.fps==25 and r.fps_base==1 and r.ffmpeg.audio_mixrate==48000 and r.ffmpeg.audio_codec=='AAC'; "
           "ok and pathlib.Path("+repr(str(out/'duration_37s.ok'))+").write_text('37.000',encoding='ascii')")
    subprocess.run([str(bl),'-b','--factory-startup','--disable-autoexec',str(project),'-t','4','--python-exit-code','7',
                    '-o',str(out/'HD_cut_'),'--python-expr',check,'-a'],check=True)
    pieces=[f for f in out.glob('HD_cut_*.mp4') if f.stat().st_size>2048]
    if not pieces:raise RuntimeError('导出未生成 MP4，请检查剪辑工程的格式和输出目录。')
    ff=find_ffmpeg()
    if len(pieces)==1 and ff and (out/'duration_37s.ok').is_file():
        item=pieces[0];tmp=out/'mux_37s.mp4'
        try:
            # The first pass sets the final AAC packet duration. When the VSE left audio
            # padding in the edit list a second stream copy rebuilds mvhd from that packet.
            for turn in range(2):
                subprocess.run([str(ff),'-nostdin','-n','-loglevel','error','-i',str(item),'-map','0:v:0','-map','0:a:0?',
                                '-c','copy','-bsf:a',r'setts=duration=min(DURATION\,1776000-PTS)','-t','37.000',
                                '-movie_timescale','48000','-movflags','+faststart',str(tmp)],check=True)
                if tmp.stat().st_size<=2048:break
                tmp.replace(item)
                with item.open('rb')as f:head=f.read(65536)
                m=head.find(b'mvhd')
                if m>3 and m+24<=len(head)and head[m+4]==0:
                    scale,ticks=struct.unpack_from('>II',head,m+16)
                    if ticks==scale*37:break
        except (OSError,subprocess.CalledProcessError):
            print('已保留 Blender 导出，AAC 尾部可能有少量补齐采样。',flush=True)
def fallback(frames,out,w):
    import timeline
    print('改用 Blender 内建编码器。保留场景原色和字幕，画面色调与 FFmpeg 稍有差异。',flush=True)
    sc=timeline.build('frames',frames,out/'帧序列剪辑.blend',width=w)
    for label,prefix in [(True,'HD37_'),(False,'HD_clean_')]:
        for s in sc.sequence_editor.strips:
            if s.channel in (2,3):s.mute=not label
        sc.render.filepath=str(out/prefix)
        b.ops.render.render(animation=True,scene=sc.name)
        assert any(p.stat().st_size>2048 for p in out.glob(prefix+'*.mp4'))
def main():
    args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    mode=(args[0] if args else 'probe').lower()
    arg=args[1].strip() if len(args)>1 else ''
    base=(root/'本机输出').resolve()
    base.mkdir(exist_ok=True)
    if mode=='resume':
        choices=[]
        for path in base.glob('*/job.json'):
            if path.parent.resolve().parent!=base or (path.parent/'完成.txt').exists():continue
            try:j=json.loads(path.read_text('utf8'))
            except (ValueError,OSError):continue
            if j.get('film')=='HD37' and j.get('mode')in ('full','high','hd','draft','shot','axis'):
                if not arg or arg==path.parent.name:choices.append((path.stat().st_mtime_ns,path,j))
        if not choices:raise RuntimeError('没有未完成的渲染任务。')
        _,path,job=max(choices,key=lambda q:q[0])
        mode=job['mode'];arg=job['argument'];out=path.parent
        resume=True
    else:
        if mode not in presets:raise ValueError('未知模式')
        if mode=='still':arg=str(local_number(arg or os.environ.get('HD_STILL_FRAME') or '885',1,N))
        if mode=='shot':arg=str(local_number(arg or os.environ.get('HD_SHOT') or '17',1,len(shots)))
        out=Path(tempfile.mkdtemp(prefix=datetime.now().strftime('%Y%m%d_%H%M%S')+'_'+mode+'_',dir=base))
        resume=False
    print('OUTPUT',out,flush=True)
    if mode=='edit':edit(out);return
    take=shots
    if mode=='probe':take=[s for s in shots if s['num']in (7,14,15,16,17)]
    if mode=='axis':take=[shots[13]]
    if mode=='shot':take=[shots[local_number(arg,1,17)-1]]
    if mode=='still':
        num=local_number(arg,1,N)
        take=[s for s in shots if s['a']<=num<=s['z']]
    w=presets[mode]
    frames=out/'frames';frames.mkdir(exist_ok=True)
    identities={s['fn']:sha(sets/s['fn']) for s in take}
    if resume:
        if identities!=job['assets']:raise RuntimeError('源场景在中断后发生了变化。请重新开始渲染，避免混用不同版本。')
    else:
        job=dict(film='HD37',mode=mode,width=w,argument=arg,assets=identities)
        (out/'job.json').write_text(json.dumps(job,ensure_ascii=False,indent=1),encoding='utf8')
    for d in take:
        a=d['a'];z=d['z']
        if mode=='probe':a=z=(a+z)//2
        if mode=='still':a=z=num
        if shutil.disk_usage(out).free<max(1480000000 if len(take)==17 else 60000000,(z-a+1)*w*w//2):
            raise OSError('磁盘剩余空间不足，请先腾出空间，再续渲。')
        render(frames,d,w,mode,a,z)
    if mode in ('probe','still'):
        print('剧照保存在',frames,flush=True)
    elif mode in ('axis','shot'):
        if find_ffmpeg():
            compose(frames,out/(take[0]['title']+('_备用机位' if mode=='axis'else '')+'_4K.mp4'),False,w,a,z,force=resume)
        else:print('原生 4K 序列保存在',frames,flush=True)
    else:
        label={3840:'4K',1920:'1080p',1280:'720p'}[w]
        clean=out/meta['master'].replace('4K',label)
        final=out/meta['film'].replace('4K',label)
        try:
            if find_ffmpeg():master(frames,clean,final,w=w,force=resume)
            else:fallback(frames,out,w)
        except (subprocess.CalledProcessError,FileNotFoundError,AssertionError) as e:
            print('编码中断',type(e).__name__,flush=True)
            fallback(frames,out,w)
    (out/'完成.txt').write_text('渲染完成。保留帧序列，母版和原工程均未修改。\n','utf8')
    print('完成',out,flush=True)
if __name__=='__main__':main()
