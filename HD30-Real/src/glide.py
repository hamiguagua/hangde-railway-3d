from real import *
def birds(m,flock=None):
    # Small waterbirds in banking flight, moving at 10–13 m/s.
    split('14  ·  湖面飞鸟')
    wing=shade('白羽','d2d0c7',.702)
    dark=shade('初级飞羽','444541',.696)
    bill=shade('鸟喙','695237',.596)
    for j,(x,y,z,d,bank,s,phi) in enumerate(flock or [(17.35,102.16,16.7,-2.429,-.131,1.,1.4),(21.7,100.29,15.87,-2.466,.045,.93,3.04),(18.42,111.79,18.774,-2.381,-.217,1.042,2.55)]):
        root=empty('湖上飞鸟')
        root.scale=(s,)*3
        g=Build()
        ball(g,(0.,0.,0.),(.172,.047,.055),wing,14,9)
        ball(g,(.148,0,.056),(.053,.042,.039),wing,14,6)
        g.rod((.18,0,.062),(.253,.0,.051),.012,bill,10,.001)
        g.poly([(-.071,-.023,-.009),(-.071,.024,-.009),(-.254,.086,.027),(-.27,-.006,.028),(-.254,-.087,.027)],wing)
        g.bake('飞鸟  ·  身体与尾扇',root)
        pieces=[]
        for k in (-1,1):
            def make(v):
                g=Build();prev=None
                for y0,xi,xf,zz in v:
                    row=[(xi,k*y0,zz),(.51*xi+.49*xf,k*y0,zz+.013),(xf,k*y0,zz-.006)]
                    if prev:g.join(prev,row,wing if y0<.247 else dark,False,True)
                    prev=row
                return g
            outer=[(0.,-.128,.061,.0),(.064,-.102,.079,-.017),(.178,-.118,.049,-.058),(.251,-.159,-.011,-.069),(.315,-.211,-.172,-.084)]
            inner=[(.018,-.117,.088,-.007),(.147,-.109,.094,.022),(.236,-.143,.082,.033),(.314,-.128,.061,0.)]
            arm=make(inner).bake('臂翼',root)
            g=make(outer)
            for i in range(4):
                x0=-.046*i-.02
                g.poly([(x0,k*.204,-.046),(-.128-.038*i,k*(.335-.012*i),-.087),(-.094-.032*i,k*.213,-.048)],dark)
            tip=g.bake('外翼',arm,location=(0,k*.314,0))
            pieces.append((k,arm,tip))
        for f in range(A-2,Z+4):
            t=(f-A)/25
            flap=2*pi*(2.719+j*.184)*t+phi;beat=.143+.834*ramp((.9+sin(3.724*t+phi))*.623)
            root.location=(x+cos(d)*t*11.021,y+sin(d)*t*11.021,z+.193*sin(3.684*t+phi)-.036*sin(flap)*beat+.07*t)
            root.rotation_euler=(bank+.164*sin(3.08*t+phi),-.046*sin(4.*t),d+.136*sin(1.738*t))
            for key in ('location','rotation_euler'):root.keyframe_insert(data_path=key,frame=f)
            for k,arm,tip in pieces:
                arm.rotation_euler=(k*(.178+beat*.683*sin(flap)),0.,0.)
                tip.rotation_euler=(k*(.103+beat*(.648*sin(flap-1.18)-.132)),.062*sin(flap),-.211*k*max(0,cos(flap)))
                for obj in (arm,tip):obj.keyframe_insert(data_path='rotation_euler',frame=f)
        for obj in [root]+[o for k,a,t in pieces for o in (a,t)]:linear(obj)
def haze(level=1.,tint1='687486',tint2='da9c8a',radius=.202):
    # Additional warm in-scattering close to the rising sun. This layer sits on the modeled ridges.
    for mt in b.data.materials:
        if not mt.name.startswith(('山峦 ','山麓松柏','岛屿阔叶树','近处树木','榉木','树叶','树皮','阔叶','远景树')):continue
        nt=mt.node_tree
        air=next((n for n in nt.nodes if n.type=='EMISSION'),None)
        if not air:continue
        geo=nod(nt,'NewGeometry')
        xy=nod(nt,'SeparateXYZ');link(nt,geo,'Position',xy,0)
        d=nod(nt,'Math',operation='DIVIDE');link(nt,xy,0,d,0);link(nt,xy,1,d,1)
        sh=nod(nt,'Math',operation='SUBTRACT');link(nt,d,0,sh,0);sh.inputs[1].default_value=.0188
        x=nod(nt,'Math',operation='ABSOLUTE');link(nt,sh,0,x,0)
        e=nod(nt,'MapRange');link(nt,x,0,e,0)
        val(e,'From Min',0.);val(e,'From Max',radius);val(e,'To Min',.632);val(e,'To Max',.0)
        mx=nod(nt,'MixRGB');link(nt,e,0,mx,0);mx.inputs[1].default_value=col(tint1);mx.inputs[2].default_value=col(tint2)
        link(nt,mx,'Color',air,'Color')
        val(air,'Strength',level*(1.12 if mt.name.startswith('山峦')else .703))
        for i,n in enumerate([geo,xy,d,sh,x,e,mx]):n.location=(-2451+i*288,1519)
