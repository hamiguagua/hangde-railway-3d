from pathlib import Path
import csv,json
here=Path(__file__).resolve().parent
post=here.parent/'02_后期'
alpha=post/'字幕图层'
meta=json.loads((post/'时间轴.json').read_text(encoding='utf8'))
art=meta['art'];st=meta['stations']
introTitle='从西湖，到莫干山下';closeTitle='杭州出发，德清相见'

from PIL import Image, ImageDraw, ImageFont,ImageFilter
from functools import lru_cache
import math,os,sys
W,H,S=1920,1080,3
D=2
WIDTH,HEIGHT=W*D,H*D
F=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
@lru_cache(None)
def font(px,weight,face):
    fn=F/('NotoSansSC-VF.ttf' if face=='CN' else 'STZHONGS.TTF' if face=='title' else 'DINNextLTPro-Medium.ttf')
    if not fn.exists():fn=F/('msyhbd.ttc' if weight>=550 else 'msyh.ttc')
    ft=ImageFont.truetype(str(fn),round(px*S))
    if fn.name=='NotoSansSC-VF.ttf':ft.set_variation_by_axes([weight])
    return ft
LIVE='live' in sys.argv
if LIVE:
    alpha=post/'总装字幕'
    alpha.mkdir(exist_ok=True)
gold='#ff8c0c' if LIVE else '#ffce43';white='#fffefb';ivory='#fffef8'
def start():
    global img,pen
    img=Image.new('RGBA',(W*S,H*S),(0,0,0,0))
    pen=ImageDraw.Draw(img)
def line(x,y,a,b,color=gold,r=2):
    pen.line([round(x*S),round(y*S),round(a*S),round(b*S)],fill=color,width=round(r*S))
def dot(x,y,r,fill,stroke=None,wd=0):
    pen.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=fill,outline=stroke,width=round(wd*S))
def word(x,y,msg,px=56,color=white,wt=640,kern=0,face='CN',align='left'):
    ft=font(px,wt,face)
    widths=[ft.getlength(q)for q in msg]
    span=sum(widths)/S+kern*(len(msg)-1)
    boxes=[ft.getbbox(q,anchor='ls')for q in msg]
    high=min(q[1]for q in boxes);low=max(q[3]for q in boxes)
    py=y*S-.5*(low+high)
    x-=span*(0.5 if align=='center' else 1 if align=='right' else 0)
    assert x>=82 and x+span<W-76,(msg,x,span)
    for q,w in zip(msg,widths):
        pen.text((round(x*S),round(py)),q,font=ft,fill=color,anchor='ls')
        x+=w/S+kern
    return x-kern
def shade(file,kind):
    # Solid-colour alpha ramp behind the typography only. No scene backgrounds.
    if kind=='top':
        a=[int(139*max(0.,1-y/235)**1.31)for y in range(H)]
    else:
        strength={'std':188,'start':189,'footer':168,'end':162}[kind]
        t0={'std':663,'start':535,'footer':769,'end':627}[kind]
        a=[]
        for y in range(H):
            x=max(0.,min(1.,(y-t0)/(H-t0-24.)))
            a.append(round(strength*x*x*(3.-2*x)))
    if LIVE:a=[round(255*(1.-(1.-v/255.)**(2.638 if kind=='start'else 2.385))) for v in a]
    grad=Image.new('RGBA',(1,H));grad.putdata([(4,17,29,a0)for a0 in a])
    grad.resize((WIDTH,HEIGHT)).save(file,compress_level=8)
def marker(x,y):
    dot(x,y,10.38,'#152532',white,3.6)
    dot(x,y,4.58,gold)
def station(x,r,right=False):
    idx=r['no'];name=r['name'];msg=r['intro']
    word(x,865,str(idx).zfill(2),48,gold,550,0,'num')
    word(x+84,862,name,min(59,708/len(name)),white,660,1.3)
    marker(x+11,917)
    word(x+82,973,msg,40,ivory,445,1.55)
def arrow(x,y,wd=3):
    line(x-13,y-9,x,y,gold,wd);line(x-13,y+9,x,y,gold,wd)
def route():
    line(123,917,1793,917,(255,223,151,94),1.7)
    line(123,917,1031,917,gold,2.5)
    arrow(963,917,3.4)
    for x in [1793,1808]:dot(x,917,2.43,(255,240,201,179))
def saveimg(p):
    im=img.resize((WIDTH,HEIGHT),Image.Resampling.LANCZOS)
    sh=Image.new('RGBA',(WIDTH,HEIGHT),(3,9,12,215))
    sh.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(3.83*D)).point(lambda q:round(q*.463)))
    bg=Image.new('RGBA',(WIDTH,HEIGHT))
    bg.alpha_composite(sh,(0,2*D))
    bg.alpha_composite(im)
    bg.save(p,compress_level=5)
def title():
    word(116,708,'杭州',34,gold,581,6)
    line(228,708,357,708,gold,2.75);arrow(357,708)
    word(389,708,'德清',34,gold,590,6)
    word(106,831,'杭德市域铁路',119,white,640,8.8,'title')
    word(115,969,introTitle,46,ivory,455,6.7)
def campus():
    line(118,924,118,980,gold,5.6)
    word(148,951,'浙江工业大学',45,white,612,2.37)
    dot(461,952,4.8,gold)
    word(491,951,'莫干山校区',39,ivory,501,2.9)
def terminus():
    line(123,917,577,917,(255,223,151,131),2.1)
    line(123,917,408,917,gold,2.8)
    station(112,st[-1])
    dot(577,917,3.16,gold)
def end():
    line(621,949,747,949,(255,209,108,198),1.7)
    line(1173,949,1299,949,(255,209,108,198),1.7)
    word(960,947,'杭德市域铁路',38,gold,512,8.4,'CN','center')
    word(960,832,closeTitle,88,white,650,8.6,'title','center')
def main():
    for key in ['std','start','footer','end']:shade(alpha/(key+'.png'),key)
    for k,d in enumerate(art):
        start()
        if k==0:title()
        elif k==13:campus()
        elif k==14:terminus()
        elif k==15:end()
        else:
            route()
            station(112,st[d['ids'][0]-1])
            station(1020,st[d['ids'][1]-1],True)
        saveimg(alpha/Path(d['file']).name)

def export():
    import tempfile,shutil,datetime
    global alpha,LIVE,gold
    labels=here.parent/'03_字幕与时间表'
    with (labels/'全线25站_字幕与出处.csv').open('r',encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
    if len(rows)!=25:raise ValueError('请保留 25 行站点和原有表头。')
    for i,(r,s)in enumerate(zip(rows,st),1):
        if int(r['导览顺序'])!=i:raise ValueError('请保持原顺序')
        for key,name in [('站名','name'),('短介绍','intro')]:
            txt=r[key].strip()
            if not txt or len(txt)>15 or not txt.isprintable():raise ValueError('每项限 1 至 15 字，请检查第 %d 行。'%i)
            s[name]=txt
    def tc(a):return '00:00:%02d,%03d'%(a//25,a%25*40)
    def caption(no):
        rec=st[no-1];return rec['name']+'  ·  '+rec['intro']
    actual=[];single=[]
    for d in art:
        j=d['i'];a=d['a']-1;z=d['z'];ns=d['ids']
        if j==0:txt='杭德市域铁路\n'+introTitle
        elif j==13:txt='浙江工业大学  ·  莫干山校区'
        elif j==14:
            txt=caption(25);single.append((a,z,caption(25)))
        elif j==15:txt=closeTitle
        else:
            q=a+(z-a)//2;txt='\n'.join(caption(v)for v in ns)
            single.extend([(a,q,caption(ns[0])),(q,744 if j==12 else z,caption(ns[1]))])
        actual.append((a,z,txt))
    root=post.parent
    commits=[]
    def srt(f,times):
        txt='\n\n'.join('%d\n%s --> %s\n%s'%(i,tc(a),tc(z),s)for i,(a,z,s)in enumerate(times,1))+'\n'
        f.write_bytes(txt.replace('\n','\r\n').encode('utf-8-sig'))
        commits.append((f,labels/f.name))
    with tempfile.TemporaryDirectory(dir=root)as tmp:
        t=Path(tmp)
        for mode in [False,True]:
            LIVE=mode;gold='#ff8c0c' if mode else '#ffce43'
            alpha=t/('总装字幕'if LIVE else '字幕图层');alpha.mkdir()
            main()
            for f in alpha.glob('T[0-9][0-9].png'):commits.append((f,post/alpha.name/f.name))
        for num,data in [('01',actual),('02',single),('03',single[16:])]:
            name=next(labels.glob(num+'_*.srt')).name;srt(t/name,data)
        for d in art:
            if d['ids']:d['title']='  →  '.join(st[i-1]['name']for i in d['ids'])
        conf=t/'时间轴.json'
        conf.write_text(json.dumps(meta,ensure_ascii=False,indent=2),'utf8')
        commits.append((conf,post/conf.name))
        base=root/'本机输出'
        base.mkdir(exist_ok=True)
        save=Path(tempfile.mkdtemp(prefix='字幕备份_',dir=base))
        assert len(commits)==36
        for f,g in commits:
            bk=save/g.relative_to(root);bk.parent.mkdir(exist_ok=True,parents=True)
            if g.is_file():shutil.copy2(g,bk)
        for f,g in commits:g.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(f,g)
        print('新字幕已写入，旧版备份在',save)
        print('请关闭并重新打开 Blender 工程，再运行 03_只重新剪辑.cmd。')
if __name__=='__main__':export()
