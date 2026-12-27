from cinema import *
from cab import shape,wedge,ey,fx,wall
from outdoors import rampfield
def soffit(k,q,h,d):
    t=V(shape(k*ey(h),h)).lerp(V(wedge(h,k)),q)
    w=q*(1-q)*.036+d
    return tuple(t+V((-w,k*w,.0)))
def pattern(g,k,m):
    # Compound-surface pearl decals on the silver brow.
    for j in range(10):
        a=1.598+j*.0995
        for i in range(7):
            u=.035+i*.1326
            scale=(1.-.059*j)*(1-.008*abs(i-3))
            def pt(x,y):return soffit(k,u+.065+(x-.5)*.132*scale,a+.049+(y-.5)*.098*scale,.0016)
            for u0,v0,u1,v1,tx,ty in [(.13,.064,.87,.064,.502,.369),(.043,.127,.043,.874,.369,.5),(.13,.923,.87,.923,.5,.636),(.949,.136,.949,.875,.637,.5)]:
                g.poly([pt(u0,v0),pt(u1,v1),pt(tx,ty)],m['facet'])
def chin(g,k,m,a,z):
    nx,ny=15,15
    t=len(g.verts)
    for j in range(ny+1):
        h=lerp(a,z,j/ny)
        for i in range(nx+1):
            q=i/nx
            g.verts.append(soffit(k,q,h,0))
            if i*j:
                n=t+j*(nx+1)+i
                g.face([n-nx-2,n-nx-1,n,n-1],m['metal'],True)
def bumpers(g,k,m):
    # Paired resin lenses, four retaining bolts, and gasket.
    y=k*.892;z=.821
    g.box(.053,y,z,.024,.209,.187,m['steel'])
    for i in (-1,1):
        y0=k*(.891+i*.046)
        g.rod((.041,y0,z),(.035,y0,z),.0478,m['iron'],22)
        g.rod((.034,y0,z),(.027,y0,z),.0418,m['chrome'],22)
        g.rod((.027,y0,z),(.023,y0,z),.034,m['red']if i==1 else m['hub'],22)
        for j in (-1,1):g.rod((.04,y+i*.087,z+j*.079),(.032,y+i*.087,z+j*.079),.0075,m['iron'],7)
        for j in range(6):
            t=j*pi/3
            g.rod((.023,y0+.019*cos(t),z+.019*sin(t)),(.021,y0+.019*cos(t),z+.019*sin(t)),.006,m['red']if i==1 else m['shell'],12)
def repaint(m):
    split('12  ·  驾驶室近景细节')
    root=next(o for o in scene.objects if o.name=='车厢 1')
    g=Build()
    # Delicate front seals, wiper bracket, bolts and anti-reflection strip inside the canopy.
    for c,w in [(.465,.832),(-.5,.594)]:
        key=[(c-w/2-.016,2.22),(c-w/2-.016,3.181),(c+w/2+.016,3.181),(c+w/2+.016,2.222),(c-w/2-.016,2.222)]
        pts=[shape(y,z,.016) for y,z in key]
        g.pipe(pts,.008,m['seal'],10)
        for x1,x2 in zip(pts,pts[1:]):
            for t in (.09,.911):
                x,y,z=V(x1).lerp(V(x2),t)
                g.rod((x,y,z),(x-.009,y,z),.0053,m['hub'],9)
        anti=material('前窗遮阳镀膜','436274',.155,.51,tint='7192a5')
        g.poly([shape(y,z,-.019) for y,z in [(c-w/2,3.106),(c+w/2,3.106),(c+w/2,3.181),(c-w/2,3.181)]],anti)
    for k in (-1,1):
        # Service skirt seam and ventilation return at the same height as the two steps.
        for a in (.54,.744):
            for j in range(4):
                g.box(1.998,k*1.494,a+j*.015,.264,.009,.004,m['hub'])
        for j in range(28):
            g.rod((1.13,k*(.328+j*.028),1.07),(1.13,k*(.328+j*.028),1.15),.008,m['grim'])
        for yy in (.149,.19):
            for a in [.63,.854]:
                g.rod((-.27,k*yy,a),(-.297,k*yy,a),.0103,m['chrome'],7)
        g.box(-.306,k*.008,.576,.032,.351,.043,m['grim'])
        for i in range(12):
            angle=pi*i/6
            dx=cos(angle)*.081;dz=sin(angle)*.081
            g.rod((-.276,-.094+dx,.748+dz),(-.297,-.094+dx,.748+dz),.004,m['steel'],8)
        for j in range(6):
            g.box(.59,k*.943,.717+j*.05,.019,.251,.019,m['hub'])
        for h0 in (1.1,3.26):
            for x in (2.004,2.141,2.338,2.468):
                pos=wall(x,h0,k,.044)
                g.rod(pos,V(pos)+V((0,.005*k,0)),.0044,m['iron'],8)
    for f in [(-.124,0,.735),(.037,.119,.703)]:ball(g,f,.043,m['iron'],16,8)
    for h in (1.924,1.94):
        a=shape(.497,h,.079)
        g.rod(a,(a[0]-.011,*a[1:]),.011,m['hub'],7)
    g.bake('挡风玻璃压条、紧固件与车钩细节',root)
    # Wavy clearcoat and gradient from the white upper bodyside to its dusty skirt.
    mtval(m['mask'],'Base Color',col('272b32'));mtval(m['mask'],'Metallic',.34)
    mtval(m['mask'],'Coat Weight',.63);mtval(m['mask'],'Coat Roughness',.108)
    mtval(m['metal'],'Base Color',col('a3adb7'));mtval(m['metal'],'Metallic',.59)
    mtval(m['metal'],'Coat Weight',.33)
    mtval(m['facet'],'Base Color',col('edeff5'));mtval(m['facet'],'Metallic',.24)
    mtval(m['strip'],'Base Color',col('f6ae00'));mtval(m['mark'],'Base Color',col('ffb500'))
    mtval(m['led'],'Emission Strength',2.56);mtval(m['hot'],'Emission Strength',8.4)
    mtval(m['front'],'Base Color',col('c4c9ca'));mtval(m['front'],'Metallic',.94)
    for k in ('front','wglass'):
        nt=m[k].node_tree
        mag=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
        mag.inputs[2].default_value=.349 if k=='front'else .305
        g=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
        g.inputs[0].default_value=col('a8acac'if k=='front'else '8da7a0')
    for k,c in [('shell','ecebe7'),('strip','ffb900'),('mark','f9be00'),('metal','a3adb7'),('iron','424950'),('grim','303235')]:
        nt=m[k].node_tree
        tc=nod(nt,'TexCoord')
        geom=nod(nt,'NewGeometry')
        xyz=nod(nt,'SeparateXYZ');link(nt,geom,'Position',xyz,0)
        r=nod(nt,'MapRange');r.inputs['From Min'].default_value=.21;r.inputs['From Max'].default_value=1.78
        r.inputs['To Min'].default_value=.82;r.inputs['To Max'].default_value=0.;link(nt,xyz,'Z',r,0)
        mp=nod(nt,'VectorMath',operation='MULTIPLY');mp.inputs[1].default_value=(7.,7.,1.45)
        link(nt,tc,'Object',mp,0)
        n=nod(nt,'TexNoise');link(nt,mp,0,n,0);val(n,'Detail',4.6);val(n,'Scale',2.12);val(n,'Roughness',.732)
        q=nod(nt,'Math',operation='MULTIPLY');link(nt,n,0,q,0);link(nt,r,0,q,1)
        color=nod(nt,'MixRGB');link(nt,q,0,color,0)
        color.inputs[1].default_value=col(c)
        color.inputs[2].default_value=tuple(x*.41 for x in col(c)[:3])+(1.,)
        link(nt,color,0,nt.nodes['Principled BSDF'],'Base Color')
        for j,nd in enumerate((tc,mp,n,q,geom,xyz,r,color)):nd.location=(-1710+(j%4)*321,1370-(j//4)*521)
