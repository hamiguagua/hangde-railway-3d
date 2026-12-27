from route30 import *
import os,sys,json,subprocess,hashlib,time
from PIL import Image
bl=Path(sys.argv[1]);w=int(sys.argv[2]);spp=int(sys.argv[3])
base=work/'clay';base.mkdir(exist_ok=True)
for num in map(int,sys.argv[4:]):
    d=next(sh for sh in shots if sh['a']<=num<=sh['z'])
    p=sets/d['fn']
    with p.open('rb')as f:ident=hashlib.file_digest(f,'sha256').hexdigest()
    name='clay_%04d_%d_%d'%(num,w,spp)
    out=base/(name+'.png');cache=base/(name+'.sha')
    if out.is_file() and cache.is_file()and cache.read_text()==ident:continue
    log=work/'logs'/(name+'.log')
    start=time.monotonic()
    with log.open('wb')as f:
        res=subprocess.run([str(bl),'-b','--factory-startup','--disable-autoexec',str(p),'-t','5','--python-exit-code','8','-P',str(folder/'clay_view.py'),'--',str(num),str(w),str(spp),str(out)],stdout=f,stderr=subprocess.STDOUT)
    if res.returncode:
        print(log.read_text('utf-8','replace')[-830:],flush=True)
        raise SystemExit(res.returncode)
    with Image.open(out)as im:
        assert im.size==(w,w*9//16)
        im.verify()
    cache.write_text(ident)
    print('CLAY',d['title'],num,round(time.monotonic()-start,1),'s',flush=True)
