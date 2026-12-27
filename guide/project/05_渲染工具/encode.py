"""杭德 37 秒 / 25 fps. Independent PNG passes keep the burnt-in version first generation."""
from pathlib import Path
import os,sys,json,subprocess,time,shutil,struct
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
root=here.parent
sys.path.insert(0,str(here))
from grade import grade
post=root/'02_后期'
meta=json.loads((post/'时间轴.json').read_text('utf8'))
fps=meta['fps']
N=fps*meta['length']
assert N==925 and meta['art'][0]['a']==1 and meta['art'][-1]['z']==N
matte=[(1,55,'start'),(56,652,'std'),(653,744,'footer'),(745,848,'std'),(849,925,'end')]
def find_ffmpeg():
    local=here/'ffmpeg-path.txt'
    pinned=local.read_text('utf-8-sig').strip() if local.is_file() else None
    for p in (os.environ.get('HD_FFMPEG'),here/'ffmpeg.exe',pinned,root.parent/'.bin/ffmpeg.exe',shutil.which('ffmpeg')):
        if p and Path(p).is_file():return Path(p).resolve()
    return None
def stamp(i):return '%.3f'%(i/fps)
def points(a,z):return ','.join(stamp(x-a)for x in sorted({a}|{s['a']for s in meta['shots']if a<=s['a']<=z}))
def colr(path):
    # Some MP4 muxers emit unspecified primaries in nclx even with valid AVC VUI.
    # Restrict the edit to the fixed-length colour atom in our fast-start AVC outputs.
    with path.open('r+b') as f:
        head=f.read(1024*384)
        i=head.find(b'colrnclx')
        if i>4 and head[i-4:i]==b'\0\0\0\x13' and head[i+8:i+15]==bytes.fromhex('00020002000100'):
            f.seek(i+8);f.write(bytes.fromhex('00010001000100'))
def video_settings(w,crf,preset,a,z,threads):
    level='5.1' if w>1920 else ('4.1' if w>1280 else '3.2')
    return ['-c:v','libx264','-threads:v',str(threads),'-preset',preset,'-crf',str(crf),'-profile:v','high','-level:v',level,
            '-x264-params','rc-lookahead=16:colorprim=bt709:transfer=bt709:colormatrix=bt709',
            '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-pix_fmt','yuv420p',
            '-r',str(fps),'-g','25','-force_key_frames',points(a,z),'-t',stamp(z-a+1)]
def tags(out):
    return ['-metadata','title='+out.stem,'-metadata','comment=杭德市域铁路 · 全三维概念短片 / Blender Cycles / 25 fps','-movflags','+faststart+write_colr']
def ensure_dst(out,force):
    out=Path(out).resolve()
    assert out.suffix.lower()=='.mp4'
    if out.exists() and not force:raise FileExistsError(str(out))
    out.parent.mkdir(parents=True,exist_ok=True)
    return out
def run(cmd,out):
    partial=out.with_name('.'+out.stem+'.encoding.mp4')
    t=time.monotonic()
    print('编码',out.name,flush=True)
    subprocess.run(cmd+tags(out)+[str(partial)],check=True)
    assert partial.stat().st_size>2048
    colr(partial)
    partial.replace(out)
    print('完成',out.name,round(out.stat().st_size/1e6,2),'MB',round(time.monotonic()-t,1),'s',flush=True)
def plates(cmd,graph,start,end,w):
    # Crop the transparent upper half before repetition so full-UHD captions fit on 16 GB machines.
    n=0
    def stream(rows,tag):
        nonlocal n
        names=[]
        for k,(a,z,file) in enumerate(rows):
            if a>end or z<start:continue
            count=min(z,end)-max(a,start)+1
            assert file.is_file(),file
            n+=1
            cmd.extend(['-threads','1','-framerate','25','-i',str(file)])
            r='[%d:v]crop=iw:ih/2:0:ih/2,format=rgba'%n
            if w!=3840:r+=',scale=%d:%d:flags=area'%(w,w*9//32)
            r+=',format=yuva444p,setsar=1'
            if count>1:r+=',loop=loop=%d:size=1:start=0'%(count-1)
            r+=',setpts=N/(25*TB)'
            if tag=='title' and k in (0,15) and start<=a:
                r+=',fade=type=in:start_frame=0:nb_frames=%d:alpha=1'%(7 if k==0 else 5)
            name='[%s%d]'%(tag,k)
            graph.append(r+name);names.append(name)
        graph.append(''.join(names)+'concat=n=%d:v=1:a=0,settb=1/25,setpts=N,format=yuva444p[%s]'%(len(names),tag))
    stream([(a,z,post/'字幕图层'/(s+'.png'))for a,z,s in matte],'matte')
    stream([(s['a'],s['z'],post/s['file'])for s in meta['art']],'title')
    graph.append('[base][matte]overlay=y=main_h-overlay_h:format=yuv444:eof_action=repeat[back]')
    # Subtle settling motion only on the opening and closing card. All station names are steady.
    f='(n+%d)'%(start-1)
    q="if(lt(F,11),-0.017*main_h*pow(1-(F-1)/10,2),if(between(F,849,859),-0.016*main_h*pow(1-(F-849)/10,2),0))".replace('F',f)
    graph.append("[back][title]overlay=format=yuv444:y='main_h-overlay_h+"+q+"':eof_action=repeat[labelled]")
    return n
def sound(cmd,graph,n,a,z):
    # Blend both separately editable stereo stems at unity gain.
    for f in (meta['source'],'杭德_原创器乐.wav'):
        n+=1
        cmd.extend(['-ss',stamp(a-1),'-t',stamp(z-a+1),'-i',str(post/f)])
    line='[%d:a][%d:a]amix=inputs=2:duration=shortest:normalize=0:dropout_transition=0'%(n-1,n)
    if a>1 and z-a>4:line+=',afade=in:st=0:d=0.104'
    if z<N and z-a>4:line+=',afade=out:st=%.3f:d=0.117'%((z-a+1)/fps-.117)
    graph.append(line+'[mix]')
def compose(seq,out,labels=True,w=3840,a=1,z=N,crf=None,preset=None,force=False,threads=5,ff=None,quiet=False):
    assert w in (960,1280,1920,3840) and 1<=a<=z<=N
    ff=ff or find_ffmpeg()
    if not ff:raise FileNotFoundError('找不到 FFmpeg，请设置 HD_FFMPEG。')
    seq=Path(seq).resolve()
    for i in range(a,z+1):
        p=seq/('HD_%04d.png'%i)
        if not p.is_file():raise FileNotFoundError(p)
    out=ensure_dst(out,force)
    cmd=[str(ff),'-nostdin','-hide_banner','-v','error' if quiet else 'warning','-nostats' if quiet else '-stats','-y',
         '-filter_complex_threads',str(min(threads,4)),'-threads','3','-framerate','25','-start_number',str(a),'-i',str(seq/'HD_%04d.png')]
    graph=['[0:v]trim=end_frame=%d,setpts=PTS-STARTPTS,scale=%d:%d:flags=lanczos,setsar=1[image]'%(z-a+1,w,w*9//16),grade('image','base',w,a,z)]
    n=plates(cmd,graph,a,z,w)if labels else 0
    graph.append(('[labelled]'if labels else'[base]')+'scale=flags=lanczos+accurate_rnd:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709,setsar=1[sd]')
    sound(cmd,graph,n,a,z)
    cmd+=['-filter_complex',';'.join(graph),'-map','[sd]','-map','[mix]']
    cmd+=video_settings(w,crf if crf is not None else (14 if labels else 12),preset or 'medium',a,z,threads)
    cmd+=['-c:a','aac','-ar','48000','-ac','2','-b:a','288k']
    run(cmd,out)
def downsample(src,out,w,crf=16,rate=None,force=False,ff=None):
    out=ensure_dst(out,force)
    filt='scale=%d:%d:in_color_matrix=bt709:out_color_matrix=bt709:flags=lanczos+accurate_rnd,setsar=1'%(w,w*9//16)
    cmd=[str(ff or find_ffmpeg()),'-hide_banner','-loglevel','warning','-nostdin','-y','-threads','3','-i',str(src),'-vf',filt,'-map','0:v:0','-map','0:a:0','-c:a','copy']
    cmd+=video_settings(w,crf,'medium',1,N,5)
    if rate:cmd+=['-maxrate',str(rate)+'k','-bufsize',str(rate*2)+'k']
    run(cmd,out)
def master(seq,clean,final,w=3840,force=False):
    compose(seq,final,True,w=w,force=force)
    compose(seq,clean,False,w=w,force=force)
