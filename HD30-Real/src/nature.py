from railcore import *
import numpy as np
# Local model adapter for the CC0 island_tree_02 canopy.
def model():
    path=base/'trees'
    payload=(path/'island_tree_02.bin').read_bytes()
    src=json.loads((path/'island_tree_02.gltf').read_bytes())
    def array(n):
        part=src['accessors'][n];chunk=src['bufferViews'][part['bufferView']]
        d={'VEC3':3,'VEC2':2,'SCALAR':1}[part['type']]
        a=np.frombuffer(payload,dtype={5126:'<f4',5125:'<u4',5123:'<u2'}[part['componentType']],count=part['count']*d,offset=chunk['byteOffset']+part.get('byteOffset',0))
        a=a.reshape((-1,d))
        if d==3:return a[:,(0,2,1)]*np.float32((1.,-1.,1.))
        return a.reshape((-1,3)) if d==1 else a
    return array(0),array(3),array(4).reshape(-1,21,3),array(8),array(11)
def botanics():
    bark=material('近处树木 · 树干','524638',.84,micro=.015,noise=5.15,fog=1170)
    m=[bark]
    for i,h in enumerate(['253e27','40532c','465731','537039','637a39','708240','5d702c','3a512c','6a7933']):
        mt=material('阔叶树冠 · '+str(i),h,.69,fog=1050,em=.041)
        nt=mt.node_tree
        p=nt.nodes.get('Principled BSDF')
        o=p.outputs[0].links[0].to_node
        a=nod(nt,'BsdfTranslucent');val(a,'Color',col(h))
        b1=nod(nt,'MixShader');b1.inputs[0].default_value=.28
        link(nt,a,0,b1,2);link(nt,p,0,b1,1);link(nt,b1,0,o,2)
        a.location=(-135,-570);b1.location=(157,-324)
        m.append(mt)
    stem,stidx,fol,tw,tidx=model()
    rng=np.random.default_rng(703)
    # Reducing the close canopy to leaf silhouettes, retaining its 3D branching.
    def tree(hq=False):
        leaf=fol[::1 if hq else 4]
        center=leaf.mean(1)[:,None,:]
        f=leaf[:,(16,6,2,8,20,9,7)] if hq else leaf[:,(16,2,20,9)]
        f=center+(f-center)*np.array([(1.156,1.156,1.107)if hq else (2.24,2.24,1.93)])
        w=f.shape[1]
        # curved leaf with one turn or one quad
        if hq:
            pats=np.array([[0,1,2],[0,2,6],[2,3,5],[3,4,5],[6,2,5]],dtype='int32')
        else:pats=np.array([[0,1,3],[1,2,3]],dtype='int32')
        idx=(np.arange(len(f))[:,None,None]*w+pats).reshape(-1,3)
        j=rng.choice(np.arange(1,len(m)),len(f),p=[.073,.11,.2,.193,.12,.077,.089,.083,.055])
        j=np.clip(j+np.where(center[:,0,2]<2.05,-1,0),1,len(m)-1)
        num=np.repeat(j,len(pats))
        if hq:
            # keep the trunk and the larger limbs of this scan
            main=tw[tidx.astype(np.int32)]
            a=np.cross(main[:,1]-main[:,0],main[:,2]-main[:,0])
            ok=np.linalg.norm(a,axis=1)>.000084
            ids,inv=np.unique(tidx[ok].reshape(-1),return_inverse=True)
            trunk=np.concatenate((stem,tw[ids]))
            ids2=np.concatenate((stidx,inv.reshape(-1,3)+len(stem)))
        else:
            ang=np.linspace(0,2*np.pi,12,endpoint=False)
            rings=[(.0,.146,0),(.54,.102,-.103),(.93,.089,-.18),(1.4,.072,-.245),(1.76,.045,-.386),(2.07,.015,-.567)]
            trunk=np.array([(r*math.cos(a),r*math.sin(a)+dy,h)for h,r,dy in rings for a in ang],dtype='float32')
            ids2=np.array([(u*12+j,u*12+(j+1)%12,(u+1)*12+(j+1)%12)for u in range(len(rings)-1)for j in range(12)]+[(u*12+j,(u+1)*12+(j+1)%12,(u+1)*12+j)for u in range(len(rings)-1)for j in range(12)])
        pos=np.concatenate((trunk,f.reshape(-1,3))).astype('float32')
        faces=np.concatenate((ids2,idx+len(trunk))).astype('int32')
        nm='岛屿阔叶树 · 精细' if hq else '岛屿阔叶树 · 远景'
        me=b.data.meshes.new(nm)
        for t in m:me.materials.append(t)
        me.vertices.add(len(pos));me.vertices.foreach_set('co',pos.ravel())
        me.loops.add(faces.size);me.loops.foreach_set('vertex_index',faces.ravel())
        me.polygons.add(len(faces));me.polygons.foreach_set('loop_start',np.arange(0,faces.size,3,dtype='int32'))
        me.polygons.foreach_set('material_index',np.concatenate((np.zeros(len(ids2)),num)).astype('int32'))
        me.polygons.foreach_set('use_smooth',np.concatenate((np.ones(len(ids2),dtype=bool),np.zeros(len(num),dtype=bool))))
        me.update(calc_edges=True)
        o=b.data.objects.new(nm,me)
        o['来源']='Poly Haven · Island Tree 02 · Rob Tuytel & Rico Cilliers · CC0'
        print(nm,len(me.polygons),'triangles',flush=True)
        return o
    return tree(True),tree(False)
