from real import *
from crown import secondary
from polders import barrier
from patina import smears
def skybank(m):
    kind=opt('day','orange')
    if kind=='orange':
        sky('industrial_sunset_02_puresky',23.5,.682,1.113,.227,None,1.231,-.034)
        sun(19.,21.,3.325,'ffe7cc',3.126)
    if kind=='rose':
        sky('industrial_sunset_02_puresky',29.61,.47,1.193,.279,None,1.314,-.041)
        sun(51.,17.2,3.247,'ffe9be',2.615)
    if kind=='fair':
        sky('qwantani_late_afternoon_puresky',6.471,.61,1.32,.273,None,1.116,-.017)
    if kind=='shade':
        sky('kloofendal_overcast_puresky',-142.,.638,1.824,.257,None,1.218,.036)
        sun(108,27,3.724,'ffe9ce',4.187)
    if kind=='back':
        sky('industrial_sunset_02_puresky',64.,.511,.863,.411,None,.981,-.037)
        sun(-53.,24.,3.28,'ffe6c1',3.63)
    project(m['con'],'concrete_wall_009',5.742,.821,1.904,(.286,.684),.0073)
    project(m['pave'],'concrete_floor_worn_02',3.13,.814,1.791,(.223,.617),.0071)
    project(m['bed'],'concrete_floor_02',4.316,.743,1.765,(.186,.598),.0047)
    smears(m['con'],.672,.389,'5b5945')
    # Damp pier toes and discoloured tide line, position-based on every repeated pier.
    for k in ('con','bed'):
        nt=m[k].node_tree;p=nt.nodes['Principled BSDF']
        pos=nod(nt,'NewGeometry');v=nod(nt,'SeparateXYZ');link(nt,pos,'Position',v,0)
        n=nod(nt,'TexNoise');link(nt,pos,'Position',n,0)
        val(n,'Scale',3.785);val(n,'Detail',5.62)
        a=nod(nt,'Math',operation='MULTIPLY_ADD');link(nt,n,0,a,0);a.inputs[1].default_value=.421;link(nt,v,'Z',a,2)
        r=nod(nt,'MapRange');link(nt,a,0,r,0)
        val(r,'From Min',-11.19);val(r,'From Max',-10.538);val(r,'To Min',.968);val(r,'To Max',0.)
        mix=nod(nt,'MixRGB',blend_type='MULTIPLY')
        link(nt,r,0,mix,0);nt.links.new(p.inputs['Base Color'].links[0].from_socket,mix.inputs[1])
        mix.inputs[2].default_value=(.117,.156,.072,1.)
        link(nt,mix,0,p,'Base Color')
        for j,o in enumerate([pos,v,n,a,r,mix]):o.location=(-2834+j*383,3571)

def petals():
    for mt in list(b.data.materials):
        if mt.name.startswith('花瓣 '):
            ix=int(mt.name.split(' ')[1])
            nt=mt.node_tree;bs=nt.nodes['Principled BSDF']
            co=nod(nt,'TexCoord');mp=nod(nt,'VectorMath',operation='MULTIPLY')
            mp.inputs[1].default_value=(7.2,9.7,1.35);link(nt,co,'Object',mp,0)
            uv=nod(nt,'SeparateXYZ');link(nt,co,'Generated',uv,0)
            n=nod(nt,'TexNoise');link(nt,mp,0,n,0);val(n,'Scale',43.97);val(n,'Detail',4.15)
            m=nod(nt,'Math',operation='MULTIPLY_ADD');link(nt,n,0,m,0);m.inputs[1].default_value=.265;link(nt,uv,'Z',m,2)
            color=nod(nt,'ValToRGB');link(nt,m,0,color,0)
            aa,bb=color.color_ramp.elements
            aa.position=.203;bb.position=.986
            aa.color=col('ffead0');bb.color=col('ba2454')
            for h,cl in [(.396,'f9dae1'),(.681,'f69fbc'),(.883,'e37593')]:color.color_ramp.elements.new(h).color=col(cl)
            mix=nod(nt,'MixRGB');mix.inputs[0].default_value=.58;mix.inputs[1].default_value=mt.diffuse_color
            link(nt,color,0,mix,2)
            link(nt,mix,0,bs,'Base Color')
            for t in nt.nodes:
                if t.type=='BSDF_TRANSLUCENT':link(nt,mix,0,t,'Color')
            val(bs,'Subsurface Weight',.093);val(bs,'Subsurface Scale',.000691)
            val(bs,'Sheen Weight',.158)
            for j,o in enumerate([co,mp,uv,n,m,color,mix]):o.location=(-2686+334*j,790)
        elif mt.name.startswith('荷叶 '):
            nt=mt.node_tree;bs=nt.nodes['Principled BSDF']
            co=nod(nt,'TexCoord');tex1=nod(nt,'TexNoise');link(nt,co,'Object',tex1,0)
            val(tex1,'Scale',28.67);val(tex1,'Detail',6.186);val(tex1,'Roughness',.731)
            top=nod(nt,'ValToRGB');link(nt,tex1,0,top,0)
            l,r=top.color_ramp.elements
            l.color=col('364b20');r.color=col('989c36')
            l.position=.317;r.position=.669
            a=nod(nt,'MixRGB');a.inputs[0].default_value=.285
            nt.links.new(bs.inputs['Base Color'].links[0].from_socket,a.inputs[1])
            link(nt,top,0,a,2);link(nt,a,0,bs,'Base Color')
            val(bs,'Roughness',.397);val(bs,'Sheen Weight',.083)
            for j,o in enumerate([co,tex1,top,a]):o.location=(-1853+344*j,896)
def reedline(m,z0):
    barrier(m)
    pick=secondary('aec4d2',1126,.769,1.026,True)
    r=random.Random(3965);u=r.uniform
    for o in list(scene.objects):
        if not o.name.startswith('林带'):continue
        x,y,z=o.location
        if abs(x)>180 or u(.0,1.)<.64:continue
        h=o.scale.z*3.327
        pick(x,y,z-.18,h,u(.611,.936),0 if h>8.1 else 1)
        b.data.objects.remove(o,do_unlink=True)
    for j in range(162):
        x=u(-114.,114.);y=u(-42,-28)
        pick(x,y,z0-.947,u(2.94,7.08),u(.841,1.416),1)
    split('53  ·  湖面碎叶与柳岸')
    g=Build()
    weed=[shade('浮萍 · '+str(j),c,.219,.016)for j,c in enumerate(['6a773c','80843a','455b22','71651e','4f6535','a99955'])]
    for j in range(991):
        x=u(-6.67,6.139);y=u(100.1,110.)
        if abs(x)<2.6 and u(.0,1.)<.891:continue
        a=u(0,6.285);s=u(.003,.023)
        z=z0+u(-.0026,.0031)
        c=cos(a);d=sin(a)
        g.poly([(x+c*s,y+d*s,z+.001),(x+.33*s*d,y-.33*s*c,z),(x-c*s,y-d*s,z+.003),(x-.38*s*d,y+.38*s*c,z)],r.choice(weed))
    g.bake('近水杂叶')
    petals()
    if 'emptywater' not in args:skiff(m,z0)
def skiff(m,z0):
    split('58  ·  芦苇深处停泊的清漂船')
    green=scan('青漆木舷','308684','concrete_floor_worn_02',1.38,.841,2.054,(.141,.538),.0034)
    shell=scan('舷外吃水线','2c423b','brushed_concrete',.762,.693,1.512,(.16,.798),.0046)
    plank=scan('坐板 · 湿木','9a774b','tree_small_02',2.103,.851,2.134,(.261,.492),.0016)
    rope=shade('麻绳','b49d72',.74)
    straw=band(shade('竹篓','976a3d',.671),.317,.563,39.6,.0078)
    v=empty('停泊的小船')
    g=Build()
    def cross(x):
        width=.565*(1.-.826*(x/2.43)**4);h=.245+.253*(x/2.43)**4
        return [(x,s*width,q)for s,q in [(-1.,h),(-.929,.051),(-.759,-.183),(.759,-.183),(.929,.051),(1.,h),(.961,h+.013),(.824,.112),(-.824,.112),(-.961,h+.013)]]
    for j in range(37):
        x=(j-18)*.135
        row=cross(x)
        if j==0 or j==36:g.poly(row,green)
        if j:
            for k in range(10):
                q=(k+1)%10
                g.poly([last[k],row[k],row[q],last[q]],green if k in (0,4,5,6,7,8,9) else shell,True)
            for k in [0,5]:g.rod(last[k],row[k],.022,green)
        last=row
    for x in [-1.713,.377,1.601]:g.box(x,0,.222,.339,cross(x)[5][1]*1.958,.051,plank)
    for i in range(12):
        x=i*.271-1.56
        g.box(x,0,.115,.057,cross(x)[5][1]*1.7,.031,plank)
    g.rod((-1.956,-.109,.302),(2.101,.23,.487),.023,plank)
    for k in range(19):
        z=.153+.0187*k;rad=.212+.052*k/18.
        for j in range(20):
            a=j*pi/10
            g.rod((-.91+rad*cos(a),.03+rad*sin(a),z),(-.91+rad*cos(a+.318),.03+rad*sin(a+.318),z),.0096,straw,5)
    g.bake('清漂船、竹竿与竹篓',v)
    def pose(t):
        return dict(location=(-2.23+.027*cos(t*2.67),81.491+.04*t,z0+.017*sin(7.31*t)),rotation_euler=(.016*cos(6.212*t),.008*sin(7.46*t),-.378+.0114*t))
    anim(v,pose)
    g=Build()
    g.rod((10.211,86.114,z0-.68),(10.264,86.193,z0+.827),.074,plank,11)
    g.pipe([(9.265,86.613,z0+.453),(9.471,86.496,z0+.326),(9.812,86.336,z0+.321),(10.267,86.233,z0+.502)],.012,rope,8)
    for i in range(3):g.rod((10.256,86.189,z0+.477+.027*i),(10.256,86.189,z0+.497+.027*i),.09,rope,11)
    g.bake('系船桩与麻绳',location=(-9.26,-6.,0))
