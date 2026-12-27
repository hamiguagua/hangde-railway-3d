from railcore import *
from mathutils import noise as nz
def land(m):
    select(collection('05  ·  秋收 │ 塘与田'))
    rr=random.Random(413)
    u=rr.uniform;choice=rr.choice
    z=-12.17
    polders=[]
    def surface(name,base,rough=.76,micro=None,noise=0,fog=956):
        return material(name,base,rough,micro=micro or 0,noise=noise,fog=fog)
    crops=[surface('水稻 · '+str(i),h,.82,.028,.37)for i,h in enumerate(['ccbe45','ccac2d','d4b82b','bcb131','d5c137','c4b523','deca39','bcb93c','9eaa39','adb74d'])]
    for mat in crops:
        nt=mat.node_tree
        tex=next(n for n in nt.nodes if n.bl_idname=='ShaderNodeTexNoise')
        p=next(n for n in nt.nodes if n.bl_idname=='ShaderNodeBsdfPrincipled')
        tex.inputs['Scale'].default_value=.14
        tc=next(n for n in nt.nodes if n.bl_idname=='ShaderNodeTexCoord')
        vec=nod(nt,'VectorMath',operation='MULTIPLY');link(nt,tc,'Object',vec,0)
        vec.inputs[1].default_value=(.97,3.6,1)
        detail=nod(nt,'TexNoise');link(nt,vec,0,detail,0)
        val(detail,'Scale',1.46);val(detail,'Detail',4)
        ramp=nod(nt,'ValToRGB');aa,bb=ramp.color_ramp.elements
        aa.position=.304;bb.position=.695
        aa.color=(.235,.232,.087,1.);bb.color=(1.29,1.22,.61,1.)
        link(nt,detail,'Fac',ramp,0)
        col2=nod(nt,'MixRGB',blend_type='MULTIPLY')
        link(nt,p.inputs['Base Color'].links[0].from_node,0,col2,1)
        col2.inputs[0].default_value=.84;link(nt,ramp,0,col2,2);link(nt,col2,0,p,'Base Color')
        bump=next(n for n in nt.nodes if n.bl_idname=='ShaderNodeBump')
        link(nt,detail,'Fac',bump,'Height');val(bump,'Strength',.73);val(bump,'Distance',.085)
        for i,n in enumerate((vec,detail,ramp,col2)):n.location=(-1510+i*258,-1150)
    weed=surface('田边青草','657932',.79,.072,.78)
    lawn=surface('低草丛','889134',.82,.062,.92)
    dirt=surface('泥质田埂','8a794d',.91,.034,1.1)
    track=surface('乡道','ada799',.9,.014,.91)
    gravel=surface('砂砾','cbb78f',.84,.018,.97)
    green=surface('青苗','649060',.82,.024,.59)
    veg=surface('蔬菜地','577c50',.82,.013,.73)
    water=material('鱼塘 · 细浪','416561',.142,.36,.2,.014,1.2,fog=650)
    beds=[weed,lawn,dirt]
    crops+=crops[:7]
    a=.225
    ca,sa=cos(a),sin(a)
    def xy(x,y):return (x*ca-y*sa,x*sa+y*ca)
    rot=M.Rotation(a,3,'Z')
    g=Build()
    def slab(x0,y0,w,d,t,mat,depth=.3):
        g.box(*xy(x0+w*.5,y0+d*.5),z+t-depth/2,w,d,depth,mat,rot)
    slab(-1510,-1530,3020,3060,-.34,weed)
    # flooded paddies and narrow water courses
    rows=[-750,-603,-510,-436,-355,-308,-260,-211,-168,-133,-97,-76,-48,-9,11,49,84,108,151,191,254,312,377,530,690]
    road=[-510,-260,-76,84,254]
    for j,(y,y2) in enumerate(zip(rows,rows[1:])):
        gap=4.75 if y in road else u(.61,1.3)
        D=y2-y-gap-.27
        slab(-810,y,1820,y2-y-.12,.01,choice(beds))
        slab(-810,y,1820,gap,.042,track if y in road else dirt,.09)
        if y in road:
            slab(-810,y-.48,1820,.45,.07,gravel,.12)
            slab(-810,y+gap,1820,.45,.052,gravel,.11)
        if y==-168:
            slab(-810,y+1.45,1820,D-1.1,.09,water,.12)
            continue
        x=-810+u(-45,0)
        while x<975:
            W=u(28,78) if abs(y)<310 else u(51,129)
            iswater=abs(y)>54 and (rr.random()<.175 or y in [-355,108]and rr.random()<.47)
            if abs(y)<62 and abs(x)<162:iswater=False
            culture=water if iswater else choice([green,veg,green]) if ((abs(y)>160 or abs(x)>250) and rr.random()<.31) else choice(crops)
            if y< -97 and y> -135 and x>30 and x<230:iswater=True;culture=water
            w=W-1.28;f=y+gap+.17
            ht=.103 if iswater else u(.30,.617)
            slab(x,f,w,D,ht,culture,.71)
            if -177.<x<266. and -227.<f<91.:
                polders.append((x,f,w,D,z+ht,culture.name,iswater))
            if iswater:
                slab(x-.4,f-.53,w+.9,.52,.23,weed)
                slab(x-.47,f-.21,.43,D+.36,.28,lawn)
                slab(x+w,f-.21,.46,D+.36,.28,lawn)
                if rr.random()<.57:
                    for u1 in range(int(w/8)):
                        px,py=xy(x+1.46+u1*8,f+D-2.2)
                        g.rod((px,py,z),(px,py,z+1.13),.041,dirt,5)
            else:
                # Broken cultivation lines. Scale and hue vary by field.
                if abs(y)<265 and abs(x)<470:
                    cnt=int(D/u(1.96,3.2))
                    for k in range(cnt):
                        y0=f+(k+1)*D/(cnt+1)
                        slab(x+.11,y0,w-.23,u(.042,.115),ht+u(.008,.026),choice([culture,weed,dirt,culture]),.09)
                    for k in range(11):
                        w1=u(1.86,min(w-1,12.))
                        x1=x+u(0,w-w1)
                        slab(x1,f+u(0,D-.48),w1,u(.053,.19),ht+u(.008,.035),choice([culture,lawn,choice(crops)]),.08)
            x+=W
    # viaduct right of way, paths, ditches
    g.box(67,-2,z+.288,1780,16.41,.964,weed)
    for y in [-9.4,4.5]:
        g.box(67,y,z+.77,1778,2.568,.132,track if y<0 else gravel)
        g.box(67,y+1.95,z+.7,1778,1.18,.144,dirt)
        g.box(67,y-.671,z+.843,1778,.30,.018,track)
        g.box(67,y+.671,z+.843,1778,.30,.018,track)
    g.bake('水田 │ 稻垄、沟渠与田间道路')
    if opt('shot','')=='viaduct':
        from polders import paddies
        paddies(m,polders,xy,a)
    # tufts on the bank, with separate reflections between stems
    for i in range(7):
        k=Build()
        for j in range(86):
            px=u(-2.4,2.4);py=u(-.55,.55)
            dz=u(.15,.93);r=u(.055,.19)
            k.poly([(px-r,py,0),(px+r,py+.09,0),(px+u(-.25,.25),py+.15,dz)],choice([weed,lawn,dirt,veg,green,weed,veg]))
        tuft=k.bake('野草原型',linkall=False)
        for j in range(41):
            xx=u(-166,318);yy=choice([-11.34,-7.49,-5.86,1.61,6.14,6.25,8.88])+u(-.47,.47)
            sc=u(.81,1.69)
            instance(tuft,'河堤与田埂',(xx,yy,z+.707),None,u(-.36,.36),(sc,1.1,u(.52,1.36)))
    select(collection('06  ·  江南 │ 村落与林带'))
    leaves=[surface('树冠 · %d'%i,h,.87,.036,.65,660)for i,h in enumerate(['384f30','466333','334a36','516539','475b36','557240','637849','364c38','51592e','6b7844','4b6034','364a31','626d41'])]
    wood=surface('树干','4b4034',.81,None,.86)
    def crown(g,x,y,z0,rx,ry,rz,colr,seg=8):
        ring=None
        n=5
        phase=u(0,6.28)
        for i in range(n+1):
            ang=-1.57+i*3.14/n
            vs=[]
            for k in range(seg):
                alpha=phase+(k+(.18 if i%2 else 0))*2*pi/seg
                rad=u(.75,1.22)*cos(ang)
                vs.append((x+rad*rx*cos(alpha),y+rad*ry*sin(alpha),z0+rz*(sin(ang)+u(-.186,.186)*cos(ang))))
            if ring:g.join(ring,vs,colr,True,True)
            ring=vs
    def plant(n):
        g=Build()
        top=u(4.32,7.21)
        radius=top*u(.251,.435)
        base=u(-.28,.38)
        g.rod((0,0,0),(base,0,top*.88),.156,wood,7,.051)
        primary=choice(leaves[:7]);secondary=choice(leaves[3:])
        crown(g,base,0,top*.88,radius*.96,radius*.85,top*.387,primary,10)
        for k in range(8):
            phi=k*2.4
            a=u(.38,.78)*radius
            x,y=cos(phi)*a,sin(phi)*a
            h=top*(.495+.076*k)+u(-.36,.32)
            r=u(.31,.74)*radius
            g.rod((0,0,top*.32),(x*.98,y*.98,h),.065,wood,4,.022)
            crown(g,x,y,h,r,r*u(.89,1.27),r*u(.94,1.51),choice([primary,primary,primary,secondary]),7)
            if k%2:
                crown(g,x*1.19,y*1.19,h+r*.44,r*.71,r*.74,r*.72,secondary,6)
        return g.bake('林木原型 %d'%n,linkall=False)
    from nature import botanics
    dense,sparse=botanics()
    trees=[plant(i)for i in range(5)]
    def tree(x,y,sc=1.,sh=1,lo=.0):
        if -11<y<7:return
        d=math.hypot(x-48,y+5)
        r=u(.0,6.28)
        t=1+rr.uniform(-.083,.088)
        if 19<y<45 and abs(x)<205:
            sc*=.74
            sh=min(1.52,sh)
        if abs(y)<21 and -210<x<285:slim=.88
        else:slim=1.
        # varied height, north-south aspect and lean, no paper cut-outs
        if d<213 or (abs(y)<55 and abs(x)<282):
            obj=dense
        else:obj=sparse
        instance(obj,'沿线阔叶树',(x,y,z+.25+lo),None,r,(1.68*sc*slim,1.68*t*sc*slim,2.33*sc*sh))
    for k in range(19):
        x0,y0=u(-336,523),choice([-525,-410,-335,-284,-251,-237,-192,214,155,257])
        for n in range(rr.randint(13,36)):
            tree(x0+u(-61,61),y0+u(-18,18),u(.73,1.75),u(.886,1.48))
    for y in [-357,-261,-169,83,253]:
        for j in range(118):
            if rr.random()<.17:continue
            x,y1=xy(-296+7*j+u(-1.0,1.0),y+u(-1.61,-.8))
            tree(x,y1,u(.57,1.214) if y!=-169 else u(.275,.59),u(1.14,1.78))
    for x in range(-184,315,5):
        if rr.random()<.72:
            tree(x+u(-1,1),u(10,12.23),u(.212,.486),u(.76,1.35),.333)
        if rr.random()<.45:
            tree(x+u(-1,1),u(-14,-12),u(.224,.604),u(.65,1.19),.421)
    # reflected tree line in the near windows
    for x0,y0 in [(-120,44),(-20,101),(174,93),(245,34),(-265,-51),(365,-69)]:
        for j in range(13):
            tree(x0+u(-36,36),y0+u(-3,3),u(.96,1.82),u(1.08,1.72))
    for x in range(-168,225,6):tree(x+u(-2.6,2.6),u(28,35),u(.73,1.26),u(1.05,1.64))
    plaster=[surface('乡居白墙 '+str(i),c,.81,0,.33,640)for i,c in enumerate(['dad4c7','c1bbae','d5d5cd','dccbb2','e1e2d7','e3ddcf','bfbfbb','d6ced1','cfc8b9','ac8f77'])]
    roofs=[surface('瓦顶 '+str(i),c,.67,0,1.32,640)for i,c in enumerate(['434950','4c5358','5b5e60','483f38','384141','61676a','904f3f'])]
    glass=surface('乡居窗洞','475864',.3,0,0,660)
    def home(j):
        g=Build()
        floors=choice([2,2,2,3,3,4])
        h=3.19*floors
        w=choice([9.42,10.51,11.82,14.2])
        d=u(7,10)
        r=choice(roofs);wall=choice(plaster)
        g.box(0,0,h/2,w,d,h,wall)
        g.box(0,0,.45,w+.28,d+.28,.91,roofs[1])
        g.box(0,0,h-.035,w+.82,d+.85,.23,plaster[0])
        for s in (-1,1):
            g.box(0,s*d*.276,h+.927,w+.96,(d+.96)*.534,.205,r,M.Rotation(-s*atan2(1.76,d*.55),3,'X'))
            g.poly([(s*w/2,-d/2,h-.12),(s*w/2,d/2,h-.12),(s*w/2,0,h+1.731)],wall)
            for k in range(floors):
                h1=1.824+3.185*k
                for l in [-1,0,1]:
                    x=w*.332*l
                    g.box(x,s*(d*.5+.035),h1,2.04,.105,1.82,glass)
                    g.box(x,s*(d*.5+.101),h1-.971,2.25,.273,.12,plaster[0])
                g.box(s*(w*.5+.01),d*.18,h1,.124,1.21,1.74,glass)
                if s>0 and k:
                    g.box(0,d*.5+.52,h1-1.281,w*.946,1.09,.17,wall)
                    g.box(0,d*.5+1.02,h1-.847,w*.908,.102,.731,glass)
        g.box(-w*.25,1.15,h+2.094,1.28,1.68,1.18,wall)
        return g.bake('民居原型%d'%j,linkall=False)
    homes=[home(j)for j in range(18)]
    villages=[(-224,-205,2),(42,-361,3),(140,-377,2),(238,-258,3),(345,-272,3),(318,-120,1),(517,-351,2),(423,-89,2),(-98,166,2),(198,181,3),(419,109,2),(540,-140,5),(-420,10,4)]
    for x0,y0,rows in villages:
        for row in range(rows):
            for col in range(rr.randint(4,8)):
                x,y=x0+18*col+u(-1.72,1.72),y0-15*row+u(-2,2)
                sc=u(.85,1.25)
                instance(choice(homes),'水乡民居',(x,y,z+.19),None,u(-.08,.08)+.154,(sc,sc,sc))
                if rr.random()<.85:tree(x+8,y+u(5,10),u(.65,1.29),1.12)
    # low voltage distribution lines in the fields
    g=Build()
    for Y in [-74,86,-258]:
        poles=[]
        for i in range(-12,16):
            x,y=xy(38*i,Y-3)
            if abs(y+2.36)<14:continue
            p=(x,y,z+8.3)
            g.rod((x,y,z),p,.143,m['pave'],8,.076)
            g.box(x,y,p[2]-.08,.08,1.63,.065,m['iron'],rot)
            for j in [-1,0,1]:g.box(x-j*.61*sa,y+j*.61*ca,p[2]+.017,.054,.054,.203,m['insul'])
            if poles and abs(poles[-1][0]-x)<41:
                for j in [-1,0,1]:
                    f=V(poles[-1]);q=V(p)
                    g.pipe([tuple(f.lerp(q,k/8)+V((-j*.61*sa,j*.61*ca,.113-1.*k*(8-k)/16)))for k in range(9)],.012,m['wire'],4)
            poles.append(p)
    g.bake('乡道电线杆')
    select(collection('07  ·  多层山脊 │ 空气透视'))
    # distant wooded foothills, view-distance dependent aerial perspective
    hills=[surface('青山 · %d'%i,h,.86,0,.027,1215)for i,h in enumerate(['3d523c','405646','4b5b52','405a55'])]
    for iy,(radius,height) in enumerate(((690,42),(1105,64),(1727,93),(2110,126))):
        g=Build()
        def ridge(k,i,n):
            t=i*2*pi/n
            a1=(1+.119*sin(5*t+iy*7.7)+.073*cos(8*t-iy*.654))
            rt=radius*(a1+k*.022)
            x=rt*cos(t);y=rt*sin(t)
            v=V((x/152,y/152,iy*13.72))
            h=.67+.24*nz.fractal(v*.47,1.275,2.,5)+.024*nz.noise(v*3.2)+.47*cos(t*4+.6+iy)
            h=max(.075,h)
            h*=max(0,1-abs(.070*k)**1.34)
            return (x,y,z-4+height*h+u(-.68,.68))
        prev=None
        for k in range(-15,16):
            p=[ridge(k,i,1311)for i in range(1311)]
            if prev:g.join(prev,p,hills[iy],True,True)
            prev=p
        g.bake('江南远山 %d'%(iy+1))
