from cinema import *
from outdoors import rampfield
from random import Random
gr=Random(8271)
u=gr.uniform

def stone(mat,base,high,low,bricks=False,weather=1):
    nt=mat.node_tree
    p=nt.nodes['Principled BSDF']
    tc=nod(nt,'TexCoord')
    coord=nod(nt,'SeparateXYZ');link(nt,tc,'Object',coord,0)
    # Granite grain, vertical rain streaks and an oxidised splash line near the pavement.
    y=nod(nt,'VectorMath',operation='MULTIPLY');link(nt,tc,'Object',y,0)
    y.inputs[1].default_value=(10.41,10.41,3.18)
    n=nod(nt,'TexNoise');link(nt,y,0,n,0);val(n,'Scale',.88);val(n,'Detail',6.7);val(n,'Roughness',.682)
    colr=nod(nt,'ValToRGB');link(nt,n,0,colr,0)
    el=colr.color_ramp.elements;el[0].position=.252;el[1].position=.722;el[0].color=col(low);el[1].color=col(high)
    el.new(.503).color=col(base)
    z=nod(nt,'TexNoise');link(nt,tc,'Object',z,0);val(z,'Scale',1.17);val(z,'Detail',7);val(z,'Roughness',.646)
    dirt=nod(nt,'Math',operation='MULTIPLY_ADD');link(nt,z,0,dirt,0);dirt.inputs[1].default_value=1.68;dirt.inputs[2].default_value=-.76
    height=nod(nt,'Math',operation='SUBTRACT');link(nt,coord,'Z',height,0);link(nt,dirt,0,height,1)
    edge=nod(nt,'MapRange');link(nt,height,0,edge,0);edge.inputs['From Min'].default_value=-.33;edge.inputs['From Max'].default_value=1.25
    edge.inputs['To Min'].default_value=.68*weather;edge.inputs['To Max'].default_value=.0
    grime=nod(nt,'MixRGB',blend_type='MULTIPLY');link(nt,edge,0,grime,0);link(nt,colr,0,grime,1);grime.inputs[2].default_value=col('787d75')
    s=nod(nt,'TexNoise');link(nt,tc,'Object',s,0);val(s,'Scale',83.1);val(s,'Detail',2.2)
    speck=nod(nt,'MixRGB',blend_type='MULTIPLY');speck.inputs[0].default_value=.17 if not bricks else .22
    link(nt,grime,0,speck,1);link(nt,s,0,speck,2)
    bump=nod(nt,'Bump');val(bump,'Strength',.371);val(bump,'Distance',.0018)
    link(nt,s,0,bump,'Height')
    if bricks:
        vert=nod(nt,'CombineXYZ');link(nt,coord,'X',vert,'X');link(nt,coord,'Z',vert,'Y');link(nt,coord,'Y',vert,'Z')
        brick=nod(nt,'TexBrick');link(nt,vert,0,brick,0)
        brick.offset=.5;brick.offset_frequency=2
        val(brick,'Scale',1.);val(brick,'Mortar Size',.0039);val(brick,'Mortar Smooth',.58);val(brick,'Bias',.176);val(brick,'Brick Width',.347);val(brick,'Row Height',.151)
        link(nt,speck,0,brick,'Color1');link(nt,colr,0,brick,'Color2');val(brick,'Mortar',col('7f5349'))
        grout=nod(nt,'Bump');val(grout,'Distance',.0031);val(grout,'Strength',.38);grout.invert=True
        link(nt,brick,'Fac',grout,'Height');link(nt,bump,0,grout,'Normal');link(nt,grout,0,p,'Normal')
        link(nt,brick,0,p,'Base Color')
        for i,k in enumerate([vert,brick,grout]):k.location=(-1250+i*326,-2000)
    else:
        link(nt,speck,0,p,'Base Color');link(nt,bump,0,p,'Normal')
    for i,k in enumerate([tc,coord,y,n,colr,z,dirt,height,edge,grime,s,speck,bump]):k.location=(-2115+301*(i%5),1771-(i//5)*680)
def trim(m):
    split('12  ·  石材接缝、门禁和景观灯')
    g=Build()
    seam=material('石材耐候胶','625f56',.69)
    sill=material('铜色压条','867761',.32,.66)
    ash=material('新旧金属色差','878b88',.252,.7)
    stain=material('花坛黄锈石','a8a595',.538,.091,.044,.004,3.7)
    white=material('反光膜','e6e5dd',.214,.18,.3)
    red=material('反光条','b62527',.272,.183,.307)
    window=material('访客机玻璃','1d2e39',.102,.6,.32)
    led=emit('闸口通行','53c574',1.741)
    for sd in [-1,1]:
        for x,w,d,h,rows in [(sd*12.44,4.8,5.55,13.37,17),(sd*25.74,3.66,4.28,10.89,14)]:
            y=-.5*d-.0029
            for j in range(1,rows):
                z=1.05+(h-1.05)*j/rows
                g.box(x,y,z,w,.016,.024,seam)
                for s in (-1,1):g.box(x+s*(w*.5+.003),0,z,.014,d,.022,seam)
            for j in range(1,5):
                xx=x+(j/5-.5)*w
                g.box(xx,y,1.05+(h-1.05)*.499,.019,.018,h-1.066,seam)
            for j in range(6):g.box(x+(j/5-.5)*w,y-.093,.49,.021,.016,.977,seam)
            for z in (h-1.406,h+.129,h+.384):
                g.box(x,y-.091,z-.073,w+.154,.081,.034,seam)
            for a in (-1,1):
                # Small uplights and trim at the base of the red panels.
                p=x+a*w*.19
                g.box(p,y-.171,.239,.198,.124,.29,sill)
                g.box(p,y-.189,.367,.19,.124,.039,window)
                for k in range(3):g.box(p-.061+k*.061,y-.208,.393,.039,.048,.022,white)
                for lz in [1.849,4.13,6.392,8.662]:
                    if lz<h-1.22:
                        g.rod((x+a*w*.211,y-.074,lz),(x+a*w*.211,y-.155,lz),.025,sill,10)
            g.box(x,y-.106,1.124,w+.09,.1,.043,sill)
        for x,w,d,h,z,n in [(sd*19.419,9.471,3.704,3.47,4.726,6),(0,20.543,4.716,4.188,6.347,13)]:
            if x==0 and sd==1:continue
            y=(.067 if x else 0)-.5*d
            for i in range(1,n):
                xx=x+(i/n-.5)*w
                g.box(xx,y-.001,z+.751,.019,.012,1.502,seam)
                g.box(xx,y-.001,z+h-.473,.019,.012,.951,seam)
                g.box(xx,y+d*.502,z-.004,.018,d,.014,seam)
            for h0 in [.751,1.499,h-.929,h-.47,h+.025]:g.box(x,y-.004,z+h0,w,.016,.023,seam)
            for a in [-1,1]:
                for i in range(4):
                    xx=x+a*w*(.092+i*.101)
                    g.rod((xx,y+.384,z+.017),(xx,y+.384,z-.037),.119,ash,18)
                    g.rod((xx,y+.384,z-.037),(xx,y+.384,z-.041),.094,white,18)
            # Main coping line and copper drip edge.
            g.box(x,y-.151,z+h+.175,w,.031,.047,seam)
            g.box(x,y-.152,z+h+.334,w,.039,.064,ash)
        x=sd*8.65
        g.box(x,-1.08,6.266,.055,.053,.423,ash)
        ball(g,(x,-1.08,6.079),.086,ash)
        g.box(x,-1.268,6.015,.211,.492,.19,white,M.Rotation(.289,3,'X'))
        g.box(x,-1.3,6.081,.243,.508,.028,white,M.Rotation(.289,3,'X'))
        g.rod((x,-1.51,5.947),(x,-1.557,5.935),.086,window,16)
        for i in range(15):
            x=sd*(6.471+i*.174)
            g.pipe([(x-.083,-.345,.296),(x+.092,-.345,1.211),(x-.079,-.35,1.47)],.013,m['chrome'])
            g.pipe([(x+.092,-.355,.296),(x-.083,-.355,1.211),(x+.071,-.36,1.468)],.013,ash)
            for z0 in (.141,.384,1.094,1.415):
                g.rod((x,-.329,z0),(x,-.371,z0),.025,m['hub'],10)
            g.box(x,-.347,.466,.166,.041,.058,red if i%3 else white)
        for x in (sd*6.134,sd*9.378):
            g.box(x,-.397,1.127,.292,.021,.329,window)
            g.box(x,-.407,1.231,.103,.011,.034,led)
            g.box(x,0.,1.625,.433,.726,.077,ash)
            g.box(x,-.378,.824,.273,.052,.064,white)
            for i in range(6):g.box(x,-.382,.429+i*.055,.186,.032,.029,m['grim'])
        for i in range(7):
            x=sd*(14.999+i*1.355)
            g.rod((x,-3.362,.023),(x,-3.362,.159),.145,ash,14)
            g.rod((x,-3.362,.133),(x,-3.362,.93),.093,m['chrome'],16)
            g.rod((x,-3.362,.695),(x,-3.362,.831),.098,red,16)
        for x in (sd*25.748,):
            g.box(x,-3.773,.182,3.751,.813,.357,stain)
            g.box(x,-3.773,.368,3.797,.862,.077,ash)
            g.box(x,-3.773,.394,3.58,.641,.045,seam)
    g.bake('石缝、闸门、灯具和两侧岗亭设备')
    return stain

def hedges(stain):
    split('13  ·  门前景观与两侧草灌')
    mats=[material('常绿叶 '+str(i),c,.457,.036,.08,em=.046) for i,c in enumerate(['2d4716','557627','51742d','78963c','4d5325','94a957','839d48','325129'])]
    flower=[material('时令花 '+str(i),v,.43,.013,em=.052) for i,v in enumerate(['eedeb0','ba3f2c','d6b374','d24d28'])]
    mulch=material('腐殖土','3a3223',.81,.03,micro=.009)
    plant=[]
    for k in range(4):
        g=Build()
        ball(g,(0,0,.147),(.468,.299,.217),mats[k],15,6)
        for j in range(540):
            x=u(-.5,.5);y=u(-.31,.31);cap=max(.0,1.-(x/.65)**2-(y/.518)**2)**.5
            h=.07+cap*u(.26,.43)
            if j%5==0:h*=u(.41,.87)
            p=V((x,y,h))
            a=u(0,2*pi);c=cos(a);s=sin(a)
            w=u(.022,.053)
            l=V((c*w*1.511,s*w*1.511,u(.013,.091)));r=V((s*w*.722,-c*w*.722,u(-.026,.026)))
            g.poly([p-l,p+r,p+l,p-r],gr.choice(mats))
            if k==0 and j%3==0:ball(g,p+l,u(.018,.038),gr.choice(flower),6,3)
        plant.append(g.bake('花坛植物原型',linkall=False))
    g=Build()
    for sd in [-1,1]:
        for x in (sd*25.748,):
            for i in range(5):instance(plant[0],'正门花坛',(x+(i-2)*.711,-3.773,.414),None,u(-.142,.126),(.807,1.02,u(.72,1.)))
        for a in range(38):
            y=26.381+a*2.65
            if 55.<y<70. or y>121:continue
            for q in [-1,1]:
                instance(gr.choice(plant[1:]),'树池灌木',(sd*(11.76+.886*q),y,.305),None,pi/2+u(-.087,.094),(2.947,2.04,u(1.03,1.56)))
        for k in range(4):
            y0=5.9+k*26.2
            g.box(sd*22.837,y0,.253,2.047,9.34,.577,stain)
            for j in range(7):instance(gr.choice(plant[1:]),'花带',(sd*22.831,y0+1.308*(j-3),.518),None,pi*.5,(1.567,2.878,u(1.3,2.72)))
        for i in range(21):
            x=sd*(32.+1.474*i)
            instance(gr.choice(plant[1:]),'庭院绿篱',(x,-3.45,0.),None,u(-.19,.19),(1.924,2.778,u(2.17,3.581)))
    g.bake('石砌花池')
def ground(m):
    split('14  ·  花岗石铺装和侧沟')
    joint=material('地面耐水胶','55554e',.676)
    g=Build()
    for j in range(-21,6):
        y=j*1.397-.699
        g.box(0,y,.001,56.803,.014,.005,joint)
        for i in range(-22,23):
            x=i*1.283-.641
            g.box(x,y+.696,.001,.015,1.378,.005,joint)
    for j in range(26):
        y=24.1+j*2.41
        for i in range(15):
            x=(i-7)*1.294
            g.box(x,y,.008,.016,2.401,.01,joint)
        g.box(0,y+1.189,.011,19.67,.027,.013,joint)
    for sd in (-1,1):
        for x in [sd*9.533,sd*11.93]:
            g.box(x,-17.34,.003,.173,25.24,.012,m['iron'])
            for i in range(18):
                xx=x-.023 if i%2 else x+.023
                g.box(xx,-5.5-i*1.393,.019,.109,1.374,.023,m['hub'])
                for j in range(12):g.box(xx,-4.932-i*1.393-.105*j,.036,.063,.044,.018,joint)
    g.bake('石板缝与线性排水沟')
    for k in b.data.materials:
        if not k.name.startswith(('磨光石板','花岗岩','大道拼花')):continue
        luxnoise(k,.164,.549,2.311,.0064)
        mtval(k,'Coat Weight',.289)
        nt=k.node_tree
        p=nt.nodes['Principled BSDF']
        color=p.inputs['Base Color'].links[0].from_socket
        v=nod(nt,'TexCoord');q=nod(nt,'TexNoise')
        link(nt,v,'Object',q,0);val(q,'Scale',.413);val(q,'Detail',9.83);val(q,'Roughness',.75)
        m1=nod(nt,'MapRange');m1.inputs['From Min'].default_value=.343;m1.inputs['From Max'].default_value=.727
        m1.inputs['To Min'].default_value=.12;m1.inputs['To Max'].default_value=.79
        link(nt,q,0,m1,0)
        mix=nod(nt,'MixRGB',blend_type='MULTIPLY')
        link(nt,m1,0,mix,0);nt.links.new(color,mix.inputs[1]);mix.inputs[2].default_value=col('94928a')
        link(nt,mix,0,p,'Base Color')
        for i,item in enumerate([v,q,m1,mix]):item.location=(-1600+285*i,872)
def finish_background(m):
    split('22  ·  校舍窗扇和楼顶设备')
    # Keep the foothills low behind the north-south campus axis.
    for ob in scene.objects:
        if ob.name.startswith('山脊起伏'):ob.scale.z=.686
        if ob.name.startswith('校名 ·'):ob.scale*=.927
    g=Build()
    gray=material('楼宇管线','817f76',.367,.353)
    brown=material('落水管','584139',.393,.146)
    blind=material('百叶遮阳','828c87',.312,.244)
    cool=material('挑檐','b9bcb7',.386,.37)
    stone=material('窗台挑板','ccc7b5',.553)
    anod=material('窗框','48494d',.355,.51)
    for mt in [gray,brown,blind,cool,stone,anod]:fogmat(mt,'c6d1d7',1012,1.22)
    for sd in [-1,1]:
        xc=sd*65.48
        for j in [-1,0,1]:
            x=xc+33.75*j
            y=78.06
            for f in range(5):
                z=2.12+4.14*f
                for k in [-1,0,1]:
                    xx=x+k*3.18
                    g.box(xx,y,z-1.47,2.55,.477,.12,stone)
                    for side in [-1,1]:
                        g.box(xx+side*.988,y,z,.049,.342,2.77,anod)
                    q=gr.random()
                    if q<.47:
                        h=u(.227,1.47)
                        g.box(xx,y+.101,z+1.31-h/2,1.94,.033,h,blind)
                        for n in range(int(h/.137)):g.box(xx,y+.073,z+1.25-.137*n,1.94,.051,.049,gray)
                    g.box(xx,y-.062,z,.053,.124,2.741,gray)
                    g.box(xx,y-.061,z+.561,2.001,.142,.061,cool)
            for a in [-1,1]:
                xx=x+a*5.636
                g.rod((xx,y,1.),(xx,y,20.64),.103,brown,10)
                for ii in range(8):g.rod((xx,y,2.355+ii*2.194),(xx,y,2.513+ii*2.194),.14,gray,9)
                g.box(xx,y,19.806,.336,.236,.546,gray)
                g.box(xx,y-.108,19.806,.382,.061,.433,cool)
        for j in [-1,1]:
            for a in range(3):
                g.box(xc+16.55*j+1.56*a,87.72,22.143,1.213,.933,1.063,gray)
                for d in range(6):g.box(xc+16.55*j+1.56*a,87.212,21.745+d*.14,1.083,.043,.072,anod)
            for f in range(5):
                g.box(xc+17.04*j,79.006,1.017+4.14*f,21.913,.992,.088,stone)
            for k in [-1,1]:
                xx=xc+j*17.041+k*8.864
                g.rod((xx,79.235,.3),(xx,79.235,20.844),.074,brown,10)
        for a in (0,1,2,3):
            x=(38.101+4.519*a)*sd
            for b1 in range(6):
                z=5.087+3.819*b1
                g.box(x,266.908,z,.125,.251,3.24,stone)
                g.box(x,266.946,z+.756,2.783,.264,.121,anod)
                g.box(x,266.634,z-1.551,3.123,1.723,.264,stone)
            g.box(x+1.842*sd,266.581,15.426,.719,2.64,20.953,stone)
    for j in range(-21,22):
        k=gr.randint(0,4)
        x=j*1.548
        for a in range(4):
            z=7.334+5.117*a
            g.box(x,267.021,z,.127,1.959,5.15,anod)
            if gr.random()<.232:
                g.box(x,267.024,z+1.528,1.516,.186,u(.9,2.047),blind)
    for k in [4.417,9.967,15.199,20.41,25.718]:
        g.box(0,266.422,k,67.331,2.824,.225,anod)
        g.box(0,265.013,k,67.425,.417,.223,gray)
    g.box(0,295.873,33.872,115.938,58.47,.763,cool)
    g.bake('落水管、外遮阳、分格窗及空调机组')
    g=Build()
    for y0 in (62.9,128.4,198.7):
        for sd in (-1,1):
            for i in range(13):
                g.box(sd*7.38,y0-4.12+i*.66,.057,3.52,.356,.033,stone)
            for i in range(-18,19):
                g.box(i*5.69,y0+sd*3.482,.053,3.28,.13,.03,stone)
    g.bake('校园横道线')

