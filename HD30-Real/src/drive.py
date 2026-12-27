from cinema import *
from cab import coaches,cab
from systems import systems,bridge,wires
def train(m,mid=0,speed=24,signal=False):
    split('10  ·  银黄四节 A 型车')
    tr=empty('杭德市域铁路  │  四节列车')
    tr['试镜速度 km/h']=speed*3.60
    tr['车身米数']=93.744
    roots=[empty('车厢 %d'%j,tr,(x,0,0)) for j,x in enumerate([0,24.072,46.872,93.744],1)]
    roots[-1].rotation_euler.z=pi
    from real import glazing
    m['front']=glazing('10 低铁前风挡与中空层','b5c0c1',.328,.041,'abb7b9',.00054,1.009)
    m['wglass']=glazing('09 夹胶车窗玻璃','b4c3c3',.279,.055,'94bdb9',.00042,1.332)
    for k,lo,hi,h in [('ink',.055,.165,.00022),('front',.022,.061,.00067),('wglass',.034,.084,.00076),('mask',.106,.236,.00017),('metal',.179,.33,.00029)]:
        luxnoise(m[k],lo,hi,1.67,h)
    mtval(m['mask'],'Base Color',col('20242a'));mtval(m['mask'],'Metallic',.47)
    mtval(m['metal'],'Base Color',col('c0c6cc'));mtval(m['metal'],'Metallic',.45)
    mtval(m['shell'],'Metallic',.26)
    mtval(m['lit'],'Emission Strength',2.4)
    for k in ('wglass','front'):
        mt=m[k];nt=mt.node_tree
        f=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
        f.inputs[2].default_value=.31 if k=='front'else .27
        g=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
        g.inputs[0].default_value=col('9aaaaa'if k=='front'else '87b1ac')
    coaches(m,roots);cab(m,roots);systems(m,roots)
    # A curved headrest, dashboard and the driver's silhouette, partly obscured by reflections.
    chair=material('驾驶椅 │ 皮革','232e36',.58,micro=.0006,noise=125)
    g=Build();g.box(2.359,.578,2.557,.193,.492,.696,chair)
    ball(g,(2.311,.562,2.891),(.106,.191,.119),chair,22,13)
    g.box(1.587,.146,2.239,.606,1.181,.156,m['grim'])
    for i in range(8):
        x=1.724;y=.132+.098*i
        g.rod((x,y,2.316),(x,y,2.369),.019,m['seal'],10)
    if K not in ('eyes','windshield'):
        from driver import crew
        crew(g,m,roots[0] if K in ('head','hero','arrival','open','platform','viaduct','running','tiaoxi','wetland') and opt('cab','v2')=='v2' else None)
    g.bake('司机室 │ 操纵台和驾驶椅',roots[0])
    if K not in ('eyes','windshield'):
        from optics import repaint
        repaint(m)
    from varnish import bodywork
    bodywork(m,roots)
    if K in ('head','hero','arrival','open','platform','viaduct','running','tiaoxi','wetland') and opt('cab','v2')=='v2':
        from driver import cabtrim
        cabtrim(m,roots[0])
    if K in ('hero','head','running','viaduct','tiaoxi','wetland','platform','arrival','open') and opt('clutch','yes')=='yes':
        from patina import finish
        finish(m,roots)
    for o in [tr]+[o for o in b.data.objects if '轮半径' in o]:
        for f in [A-2,Z+2]:
            dx=mid+speed*((A+Z)*.5-f)/25.
            if o==tr:
                o.location.x=dx;o.keyframe_insert(data_path='location',index=0,frame=f)
            else:
                o.rotation_euler.y=(dx/o['轮半径'])*(1 if o.parent.rotation_euler.z<1. else -1)
                o.keyframe_insert(data_path='rotation_euler',index=1,frame=f)
        linear(o)
    return tr
def rails(m):
    split('20  ·  双线高架与扣件');bridge(m)
    split('21  ·  接触网');wires(m)
