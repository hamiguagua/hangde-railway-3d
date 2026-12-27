from pathlib import Path
import hashlib,json,sys,os,numpy as np,base64,gzip,re,time,collections
from route30 import *
base=work/'scratch'/'viewer3'
models={
 'hero':('银黄四节列车','列车',['车头与驾驶室','车体和车门','受电弓与车顶','转向架和轮对','客室内装']),
 'campus':('浙江工业大学','浙工大',['校门主体','校名金属字','屋脊与檐口','门禁与值班室','停放的自行车']),
 'arrival':('德清高铁站','地下站台',['到站列车','站台与轨道','站台柱与导向牌','站台门','端门与站名']),
 'plaza':('国铁德清站','地面站房',['两翼与侧厅','候车厅','玻璃幕墙','雨棚与立柱','屋顶与站名'])
}
def rgbcolor(name,c):
    spec=.022
    if re.search('铝|柱|钩|镀|银|铜|金属|车身|搪瓷|金属|钢',name):spec=.316
    if re.search('透镜|光学|玻璃|前风挡|密封|低铁|Low-E|前窗|黑釉|前罩|深色',name):spec=.691
    for pat,co,level in [('09 夹胶','384b52',.824),('10 低铁','334349',.923),('前窗  │  控制台','34434a',.817),
            ('前窗  │  点阵','241f1f',.618),('前窗遮阳','2a414a',.791),('前灯烟灰','23282d',.688),('板缝|石缝','777877',.143),
            ('19 尾灯|红色站名','d62824',1.398),('玻璃警示','edb546',.282),
            ('20 红色','ff4827',1.76),('^17 行车灯|^18 灯芯|散射内圈|透镜|导光字|灯箱白','fffcec',1.46),
            ('前照灯  │  凸','afc8cd',1.16),('校名金属','f6f3ed',1.214),
            ('站台门玻璃','52747e',.775),('红褐清水','824640',.021),('收发室玻璃','44545f',.637),
            ('金色穿孔板','bf9b70',.526),('银灰幕墙','63747b',.24),('深灰屋面','475052',.227)]:
        if re.search(pat,name):c=co;spec=level;break
    return [round(v/255,4)for v in bytes.fromhex(c)]+[spec]
def layer(k,r):
    n=r['name'];g=r['g']
    if k=='plaza':return {10:0,11:2,12:3,13:4,15:1}[g]
    if k=='campus':
        if g==10:return 3 if n.startswith('入口') else 0
        return {11:1,12:3,34:2,15:3,16:3,17:4}[g]
    if k=='arrival':
        if g<=16:return 0
        return {21:1,31:1,32:2,33:3,35:4,38:4}[g]
    if g!=10 or n.startswith(('车头','司机室','灯组','值乘司机','前端')):return 0
    if n.startswith(('轮对','设备','转向架')):return 3
    if n.startswith(('车顶','红色单臂')):return 2
    if n.startswith('内装'):return 4
    return 1
def clip(v,axis,coord,ud):
    """Keep true planar intersections through the structure instead of rescaling the station."""
    if not len(v):return v
    inside=(v[:,:,axis]-coord)*ud>=0
    total=inside.sum(axis=1)
    out=[v[total==3]]
    if not (total==1).any()and not (total==2).any():return out[0]
    for t in v[(total==1)|(total==2)]:
        p=t[-1];sp=(p[axis]-coord)*ud>=0
        row=[]
        for q in t:
            sq=(q[axis]-coord)*ud>=0
            if sq!=sp:
                a=(coord-float(p[axis]))/(float(q[axis])-float(p[axis]))
                r=p+(q-p)*a;r[axis]=coord
                row.append(r)
            if sq:row.append(q)
            sp=sq;p=q
        if len(row)>2:out.append(np.stack([[row[0],row[ii-1],row[ii]]for ii in range(2,len(row))]))
    return np.concatenate(out)
def derive(k):
    t0=time.monotonic()
    raw=json.loads((base/(k+'-geo.json')).read_text('utf8'))
    assert raw['sha']==hashlib.sha256((sets/raw['src']).read_bytes()).hexdigest()
    geom=np.memmap(base/(k+'.bin'),mode='r',dtype='f').reshape(-1,3,7)
    byLayer=[[]for i in range(5)];a=0
    for r in raw['rows']:
        g=r['g'];i=layer(k,r)
        v=geom[a:a+r['n']];a+=r['n']
        if k=='arrival':
            if i==0 and r['box'][0][0]>23.45:continue
            if g==31:
                # Remove the trackside utility wall and overhead beams to open a section.
                center=v[:,:,:3].mean(axis=1)
                v=v[(v[:,:,2].min(1)<4.47)&(v[:,:,1].min(1)>-1.803)]
            if g==32:
                v=v[(v[:,:,2].min(1)<4.685)&(v[:,:,1].min(1)>3.15)]
            if g==38:
                v=v[(v[:,:,1].min(1)>-1.698)|(v[:,:,2].max(1)<1.055)]
            for axis,x,sign in ((0,-3.46,1),(0,24.5,-1),(1,-2.78,1),(1,11.36,-1),(2,4.82,-1)):
                v=clip(v,axis,x,sign)
        if not len(v):continue
        byLayer[i].append(v)
    assert a==len(geom)
    lo=np.min([q[:,:,:3].min(axis=(0,1))for cells in byLayer for q in cells],axis=0)
    hi=np.max([q[:,:,:3].max(axis=(0,1))for cells in byLayer for q in cells],axis=0)
    names=models[k][2]
    # Contiguous material byte and packed normals make the standalone viewer light.
    palette=[rgbcolor(*p) for p in zip(raw['materials'],raw['colors'])]
    assert len(palette)<128
    stride=10
    size=hi-lo
    layers=[]
    pts=[];idx=[];cnt=0
    for i,cells in enumerate(byLayer):
        a=np.concatenate(cells)
        p=a[:,:,:3]
        area=np.linalg.norm(np.cross(p[:,2]-p[:,0],p[:,1]-p[:,0]),axis=1)
        a=a[area>4.2e-9];v=a.reshape(-1,7)
        assert np.isfinite(a).all()and 0<=v[:,6].min()and v[:,6].max()<len(palette)
        table=np.empty((len(v),stride),'u1')
        table[:,:6].view('<u2')[:]=np.clip((v[:,:3]-lo)/size*65535+.5,0,65535).astype('<u2')
        table[:,6:9]=np.round(v[:,3:6].clip(-1,1)*127).astype('i1').view('u1')
        table[:,9]=np.round(v[:,6]).astype('u1')
        view=table.view('V10').flatten()
        # Preserve vertex locality. Collapse only coincident positions with identical normals and swatches.
        _,ids,back=np.unique(view,return_index=True,return_inverse=True)
        order=np.argsort(ids);rev=np.empty(len(order),dtype='<u4');rev[order]=np.arange(len(order),dtype='<u4')
        pts.append(table[ids[order]].tobytes())
        index=rev[back]+cnt;cnt+=len(ids)
        idx.append(index.astype('<u4').tobytes())
        layers.append([names[i],len(a)])
    bts=b''.join(pts)
    if len(bts)%4:bts+=b'\0\0'
    bts+=b''.join(idx);gz=gzip.compress(bts,compresslevel=6,mtime=0)
    (base/(k+'.gz')).write_bytes(gz)
    assert gzip.decompress(gz)==bts
    info=dict(key=k,tag=models[k][1],name=models[k][0],layers=layers,vertices=cnt,poly=sum(a[1]for a in layers),offset=lo.tolist(),size=size.tolist(),palette=palette,frame=raw['frame'],src=raw['src'],sha=raw['sha'],bytes=len(bts))
    (base/(k+'-web.json')).write_text(json.dumps(info,ensure_ascii=False),'utf8')
    print(k,cnt,'vertices',info['poly'],'triangles',round(len(gz)/1e6,2),'MB',round(time.monotonic()-t0,2),'s',flush=True)
def viewer():
    m=[];blobs=[]
    for k in models:
        data=json.loads((base/(k+'-web.json')).read_text('utf8'))
        assert data['sha']==hashlib.sha256((sets/data['src']).read_bytes()).hexdigest()
        m.append(data);blobs.append('<script type="application/x-mesh" id="data-'+k+'">'+base64.b64encode((base/(k+'.gz')).read_bytes()).decode('ascii')+'</script>')
    out=dest/'04_说明与参考'/'三维模型查看.html'
    text=(folder/'viewer3.htm').read_text('utf8').replace('/*PACKED_MESHES*/',json.dumps(m,ensure_ascii=False,separators=(',',':'))).replace('<!--GZIP-->','\n'.join(blobs))
    out.write_text(text,'utf8');print(out,round(out.stat().st_size/1e6,2),'MB')
if __name__=='__main__':
    if 'web'not in sys.argv:
        for k in models:
            if len(sys.argv)==1 or k in sys.argv:derive(k)
    if 'web'in sys.argv:viewer()
