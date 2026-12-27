from real import *
from cab import shape
def finish(m):
    car=b.data.objects['车厢 1']
    split('15  ·  驾驶端雨刷连杆')
    car['曲线外轨超高 mm']=float(opt('cant',0))
    dark=shade('雨刷架  ·  半哑光黑','191d21',.217,.519)
    def blade(t):
        p=min(1.,max(0., (t-.205)/.632))
        a=-.411+.841*(.5-.5*cos(p*2*pi))
        return .47+.825*sin(a),1.934+.78*cos(a)
    for j in [0.,.038]:
        pivot=V(shape(.471+j,1.934,.071))
        g=Build();g.rod(shape(.471+j,1.934,.013),pivot,.021,m['iron'],15)
        g.rod(pivot,pivot+V((-.019,0,0)),.016,m['hub'],12)
        g.bake('刮臂  │  传动轴',car)
        g=Build()
        g.rod((0,0,0),(0,0,.92),.0108,dark,9)
        g.rod((0,0,.91),(0,0,1),.0129,dark,10)
        g.rod((0,0,.023),(0,0,.134),.0165,m['seal'],10)
        g.rod((0,0,.024),(0,0,.028),.0186,m['hub'],10)
        arm=g.bake('刮臂  │  平行连杆',car)
        def sweep(t):
            y,z=blade(t)
            v=V(shape(y+j,z,.091))-pivot
            return dict(location=pivot,rotation_euler=v.to_track_quat('Z','X').to_euler(),scale=(1,1,v.length))
        anim(arm,sweep,range(A-2,Z+3))
    edge=Build()
    edge.rod((-.049,0,0),(.018,0,0),.018,m['grim'],10)
    edge.rod((-.034,.04,0),(.016,.001,0),.014,m['seal'],11)
    edge.rod((-.124,0,-.337),(.124,0,.337),.010,m['void'],10)
    edge.rod((-.091,0,-.219),(.071,0,.221),.0088,m['seal'],10)
    for j in [-1,1]:
        edge.rod((-.018,0,0),(j*.093,0,j*.251),.008,dark,10)
        for k in [.13,.252]:
            edge.rod((.365*j*k-.012,0,j*k),(.365*j*k+.003,0,j*k),.011,m['iron'],9)
    rubber=edge.bake('雨刮  │  胶片与夹头',car)
    anim(rubber,lambda t:dict(location=shape(*blade(t),.047)),range(A-2,Z+3))
    for k,v in [('hot',26.4),('led',1.77),('read',1.27)]:mtval(m[k],'Emission Strength',v)
    for k,c in [('mask','333438'),('facet','d6dadf'),('red','a73529'),('front','becaca')]:mtval(m[k],'Base Color',col(c))
    mtval(m['mask'],'Metallic',.308)
    mtval(m['mask'],'Coat Weight',.59)
    mtval(m['iron'],'Coat Weight',.243)
    mtval(m['metal'],'Metallic',.502)
    tr=next(n for n in m['front'].node_tree.nodes if n.type=='BSDF_TRANSPARENT')
    tr.inputs[0].default_value=col('abb2aa')
    for k in ('front','wglass'):
        nt=m[k].node_tree
        g=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
        g.inputs[2].default_value=.367 if k=='front'else .403
        g.inputs[1].default_value=.99-g.inputs[2].default_value
