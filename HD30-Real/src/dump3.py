"""Design-review meshes from the same source files as the 4K film. Source files stay read-only."""
from pathlib import Path
import json,sys,re,hashlib,numpy as np,bpy as b
sys.path.insert(0,str(Path(__file__).parent))
from route30 import *
sc=b.context.scene
s=next(d for d in shots if d['fn']==Path(b.data.filepath).name)
k=s['id']
n={'hero':323,'campus':725,'arrival':805,'plaza':886}
incl={'hero':(10,12,13,14,15,16),'campus':(10,11,12,15,16,17,34),'plaza':(10,11,12,13,15),'arrival':(10,12,13,14,15,16,21,31,32,33,35,38)}
sc.frame_set(n[k]);b.context.view_layer.update()
rows=[];materials=[];colors=[];out=work/'scratch'/'viewer3'
out.mkdir(exist_ok=True,parents=True)
def colorindex(q):
    if q is None:return -1
    if q.name not in materials:
        materials.append(q.name)
        c=q.diffuse_color
        if q.use_nodes:
            bs=q.node_tree.nodes.get('Principled BSDF')
            if bs is not None:c=bs.inputs['Base Color'].default_value
        colors.append(''.join('%02x'%min(255,round(255*max(0,v)**(1/2.2)))for v in c[:3]))
    return materials.index(q.name)
def collect(d,key,typ='i',width=1):
    a=np.empty(width*len(d),dtype=typ)
    d.foreach_get(key,a)
    return a.reshape(-1,width)if width>1 else a
data=[]
for ob in sc.objects:
    if ob.type!='MESH'or ob.hide_render:continue
    group=int(ob.users_collection[0].name[:2])
    if group not in incl[k] or ob.name.startswith('残雨'):continue
    me=ob.data
    if not len(me.polygons):continue
    mat=np.array([colorindex(q) for q in me.materials])
    tri=me.loop_triangles
    ix=collect(tri,'vertices','i',3)
    mid=mat[collect(tri,'material_index')]
    m4=np.array(ob.matrix_world,'f')
    pos=(collect(me.vertices,'co','f',3)@m4[:3,:3].T+m4[:3,3])[ix]
    norm=collect(me.corner_normals,'vector','f',3)[collect(tri,'loops','i',3)]
    norm=norm@np.linalg.inv(m4[:3,:3])
    norm/=np.maximum(1.e-7,np.linalg.norm(norm,axis=2,keepdims=True))
    bounds=np.round([pos.min(axis=(0,1)),pos.max(axis=(0,1))],4).tolist()
    q=np.empty((len(tri),3,7),'f')
    q[:,:,:3]=pos;q[:,:,3:6]=norm;q[:,:,6]=mid[:,None]
    data.append(q)
    rows.append(dict(name=ob.name,g=group,n=len(tri),box=bounds))
m=np.concatenate(data)
m.tofile(out/(k+'.bin'))
info=dict(frame=n[k],camera=[list(r)for r in sc.camera.matrix_world],src=s['fn'],sha=hashlib.sha256(Path(b.data.filepath).read_bytes()).hexdigest(),materials=materials,colors=colors,rows=rows)
(out/(k+'-geo.json')).write_text(json.dumps(info,ensure_ascii=False),'utf8')
print('OBJECTS',k,len(rows),len(m),len(materials))