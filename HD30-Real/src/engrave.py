from real import *
def crest(key,loc,w,h,ma,depth=.008,bev=.00057,name='题字'):
    # Independent lettering for the open edition, set in Noto Sans SC.
    table=json.loads((folder/'open-signs.json').read_text('utf8'))
    paths=table[key]
    name+='  ·  '+key[-1]
    cu=b.data.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH'
    cu.extrude=depth*.5;cu.bevel_depth=bev;cu.bevel_resolution=1;cu.resolution_u=3
    for path in paths:
        spl=cu.splines.new('POLY');spl.points.add(len(path)-1);spl.use_cyclic_u=True
        for p,(x,z)in zip(spl.points,path):p.co=(x*w,z*h,0,1)
    tmp=b.data.objects.new(name,cu);rc.deck.objects.link(tmp)
    deps=b.context.evaluated_depsgraph_get()
    mesh=b.data.meshes.new_from_object(tmp.evaluated_get(deps))
    b.data.objects.remove(tmp,do_unlink=True);b.data.curves.remove(cu)
    mesh.materials.append(ma)
    obj=b.data.objects.new(name,mesh);rc.deck.objects.link(obj)
    obj.location=loc;obj.rotation_euler=(pi/2,0.,0.)
    obj['说明']='开源版 · 独立双轨图形' if key=='轨' else '开源版 · Noto Sans SC 立体排字'
    return obj
def university(m):
    pass
