from outdoors import *
from drive import train,rails
z0=-11.531
u=rnd.uniform
def lily(m):
    split('56  ·  荷叶与莲花')
    stalk=material('荷梗','697f2c',.5,.068,.11,.00014,124)
    veins=material('叶脉','a6b163',.537,.0,.07,.00021,172,em=.093)
    dew=material('水珠','f0fafa',.042,.421,.88,tint='d7f2e2')
    pollen=material('花蕊','ec9c18',.458,.0,.035,.0003,107,em=.133)
    seedcap=material('新莲蓬','b6bb32',.453,.0,.088,.00041,146)
    styles=[]
    def tissue(h,name,em=.069,through=.227):
        mt=material(name,h,.439,.01,.048,.00019,185,em=em)
        nt=mt.node_tree;out=nt.nodes['Material Output'];bs=nt.nodes['Principled BSDF']
        tr=nod(nt,'BsdfTranslucent');link(nt,bs.inputs['Base Color'].links[0].from_node,'Color',tr,0)
        soft=nod(nt,'MixShader');soft.inputs[0].default_value=through
        link(nt,bs,0,soft,1);link(nt,tr,0,soft,2);link(nt,soft,0,out,0)
        return mt
    for i,c in enumerate(['516f2f','5e773a','486e35','789c48','638445','436335','528446','527044']):
        mt=tissue(c,'荷叶 '+str(i),.049,.222)
        g=Build()
        alpha=u(.0,2*pi);tilt=u(.072,.297);crest=u(.027,.084)
        def at(r,a):
            rad=.325*r*(1.+.045*cos(6*a+alpha)+.074*sin(2*a-alpha)+.021*sin(a*12+.864))
            x=rad*cos(a);y=rad*sin(a)
            h=crest*r**1.45+.014*sin(5*a+alpha)*r**1.72+.012*sin(9*a-.5)*r**2+.027*cos(3*a+.721)*r+.0064*cos(24*a)*r**1.835+.0024*sin(47*a+.32)*r**3.31+tilt*y
            h+=.0042*sin(13*a+alpha)*r**2.44+.01123*cos(4*a+alpha)*r**2
            return V((x,y,h))
        n=118;nr=10
        for j in range(nr+1):
            r=max(.001,j/nr)
            sec=[at(r,k*2*pi/n)for k in range(n)]
            if j>0:g.join(sec,last,mt,True,True)
            last=sec
        for k in range(16):
            a=2*pi*k/16+.035
            for j in range(6):
                a0=at(j*.133,a);b0=at(j*.133+.133,a)
                g.rod(a0,b0,.00099-.00013*j,veins,4,.00087-.00013*j)
        ball(g,(0,0,.003),(.019,.019,.005),veins)
        for j in range(12):
            p=at(u(.074,.68),u(0,6.28))
            r=u(.00171,.005)
            ball(g,p+V((0,0,r*.431)),(r,r,.86*r),dew,8,5)
        styles.append(g.bake('莲叶模板',linkall=False))
    petals=[tissue(c,'花瓣 '+str(i),.108,.208)for i,c in enumerate(['efcd7a','fff2da','fae6e6','ffd2dd','ffb0be','f77da0','dd4777','bf245d','d86889','b15361'])]
    def tilt(o,fac):
        a=u(-.36,.31)
        for f in range(A-1,Z+4,4):
            t=(f-A)/25.
            o.rotation_euler[0]=fac*(.5*sin(4.13*t+a)+.177*cos(6.81*t+a)+a)
            o.rotation_euler[1]=.014*cos(3*t+a)+.193*a
            o.keyframe_insert(data_path='rotation_euler',frame=f)
        linear(o)
    def leaf(x,y,h,sz=.81,breeze=False):
        xx=x-u(-.107,.131);yy=y-u(-.076,.126)
        o=instance(rnd.choice(styles),'荷叶',(x,y,h+z0),None,u(0,2*pi),(sz,sz,sz))
        g=Build()
        g.rod((xx,yy,z0-.183),(x,y,h+z0),.0068*sz,stalk,7,.0042*sz)
        g.bake('荷叶柄')
        if breeze:tilt(o,.078)
    def flower(x,y,h,sz,closed=0):
        g=Build()
        stem=(x+.023,y-.044,z0-.18)
        g.rod(stem,(x,y,z0+h),.0078,stalk,12,.0061)
        g.bake('花茎')
        g=Build()
        g.rod((0,0,.029),(0,0,.058),.0091,seedcap,24,.0241)
        for j in range(14):
            ball(g,(.0149*cos(2.4*j),.0159*sin(2.4*j),.0589),(.0028,.0028,.0021),pollen,8,4)
        for j in range(63):
            a=j*pi*2/63.
            p=V((.0184*cos(a),.0195*sin(a),.013));q=V((u(.025,.046)*cos(a),u(.025,.046)*sin(a),u(.041,.067)))
            g.rod(p,q,.00091,pollen,5,.00073)
            ball(g,q,(.0024,.00226,.0048),pollen,7,4)
        layers=[(7,.174,.037,.065),(8,.161,.078,.064),(9,.111,.122,.052),(7,.067,.127,.041),(6,.038,.121,.034)]
        for j,(n,reach,up,w)in enumerate(layers):
            for k in range(n):
                a0=k*2*pi/n+1.847*j+u(-.14,.106)
                v=V((cos(a0),sin(a0),0));p=V((-v[1],v[0],0));z=V((0,0,1))
                wide=w*u(.821,1.022);dist=reach*u(.836,1.103);ht=up+u(-.022,.033);curve=u(-.017,.013)
                roll=u(-.3,.3);curl=u(.008,.024)
                if closed:
                    dist=dist*.16;ht=.163+u(-.019,.013);wide*=.49
                for r in range(17):
                    q=r/16;wd=wide*max(.027,sin(q*pi*.987)**.714)
                    cx=dist*(q*.866+.134*q*q)+.024*sin(q*pi)+.009
                    if closed:cx+=.011*sin(q*pi)-.019*q
                    cz=ht*q-.013*sin(q*pi*1.92)+j*.0043+.0026*sin(q*pi*2)
                    row=[]
                    for i in range(-5,6):
                        t=i/5
                        point=v*(cx-t*t*wd*1.47*ht)+p*(wd*t+curve*q*q)+z*(cz+wd*t*roll+curl*(wd/wide)*t*t+.001*abs(t)*cos(5*t))
                        row.append(point)
                    if r:
                        ix=[1,1,1,1,1,1,2,2,2,2,3,3,3,4,4,6][r-1]
                        if closed:ix=min(7,ix+2)
                        if j==0:ix=min(7,ix+1)
                        g.join(row,last,petals[ix],False,True)
                    last=row
        o=g.bake('含苞'if closed else'盛开的粉荷',location=(x,y,z0+h))
        o.scale=(sz,sz,sz)
        tilt(o,.127)
    return leaf,flower
def build(m):
    from banks import skybank,reedline
    skybank(m)
    for node in scene.world.node_tree.nodes:
        if node.type=='TEX_SKY':node.sun_rotation=-node.sun_rotation
    tr=train(m,-46.,24.8)
    rails(m)
    hills(z0,'cdd4d4',1121,1.14,[(592,61),(863,153),(1381,203),(1903,262)],.643,413)
    water('下渚湖',z0,1374,'405957',True,.689,.543,.114,(0,107.3),.27,19.62)
    tree=woods('c4d5dc',1496,.942);reeds=wild()
    shore=material('浅滩','615038',.681,.03,.115,.036,1.24)
    grass=material('苇荡','62753a',.887,noise=3.)
    g=Build()
    for i in range(47):
        x=u(-328.,328.);y=u(-131.,-21.)
        rx=u(9.87,30.142);ry=u(2.47,8.491)
        ball(g,(x,y,z0-.39),(rx,ry,1.37),grass,32,6)
        for k in range(18):
            tree(x+u(-.92,.92)*rx,y+u(-.72,.72)*ry,z0-.16,u(3.475,11.836),u(.71,1.438),i<15)
    for x,y,rx,ry in [(-51,59,27.82,5.272),(52.,45.,31.92,9.34),(-34.,74.6,15.2,4.3),(23.765,84.38,12.45,2.721),(-16.,90.1,6.66,3.58),(-9.,101.1,3.32,2.37)]:
        ball(g,(x,y,z0-.26),(rx,ry,.97),shore,29,7)
        for i in range(round(2.61*rx)):
            sx=x+u(-rx,rx);sy=y+u(-ry,ry)
            reeds(sx,sy,z0+.097,u(.647,1.184))
            if i%3==0 and rx>13:
                tree(sx,sy,z0-.132,u(1.385,3.421),u(.592,1.09),True)
    g.bake('点点绿洲')
    leaf,flower=lily(m)
    for x,y,dx,dy,n in [(3.127,105.171,1.721,2.911,31),(-3.925,105.562,1.896,3.271,42),(-1.711,107.721,1.238,1.162,11),(.894,107.316,.732,.667,4),(3.237,100.791,2.248,1.884,33),(-1.82,97.1,3.568,.967,21)]:
        for k in range(n):
            a=u(.0,2*pi);rad=sqrt(u(.0,1.))
            sx=x+dx*cos(a)*rad;sy=y+dy*sin(a)*rad
            leaf(sx,sy,u(.091,.492),u(.513,1.14),sy>105.)
    flower(1.52,107.057,.668,1.025)
    flower(-1.342,105.729,.732,.857,1)
    leaf(-1.383,105.663,.256,1.09,True)
    leaf(-1.431,105.978,.134,.814,True)
    flower(-2.692,105.116,.672,.913)
    flower(2.179,104.172,.637,.896,1)
    flower(4.214,101.217,.739,.958)
    for a in (-1,1):
        for k in range(11):reeds(a*u(3.346,5.861),u(104.237,107.468),z0-.093,u(.582,.914))
    for j in range(85):
        y0=u(96.1,106.4)
        x0=rnd.choice([-1,1])*u(4.91,7.541)
        leaf(x0,y0,u(.028,.46),u(.562,1.134),y0>104.)
    reeds(2.586,108.276,z0-.071,.742)
    reeds(-3.475,108.553,z0-.137,.936)
    reedline(m,z0)
    def look(t):
        d=min(1.,max(0.,(t-.02)/.57))
        focus=1/(.0107+.303*(1.-d*d*(3.-2.*d)))
        return (( .62-.435*t,110.3-.231*t,z0+.84+.173*t),(11.886-26.12*t,0.,-4.83),29.43-2.86*t,focus)
    camera(look,fstop=2.097,shutter=.394)
    scene.cycles.samples=37
def wild():
    split('55  ·  芦苇、蒲草和水畔浅滩')
    leaves=[material('水边草 · %d'%i,c,.563,em=.1)for i,c in enumerate(['4e4d24','819238','92a54c','7e7634','617d35','49571e','a79b5c','b69850'])]
    spikes=[material('芦花 '+str(i),c,.718,em=.195)for i,c in enumerate(['b2a06d','e5d4aa','ceb17c','d5b576','ecdfbf'])]
    cc=[]
    for q in range(4):
        g=Build()
        for j in range(54):
            x=u(-1.21,1.21);y=u(-.446,.411);o=V((x,y,-.28))
            ht=u(.618,1.763)
            v=V((u(.006,.821),u(-.36,.38),0))
            def pt(s):return o+V((0,0,(ht+.28)*s))+v*s**2
            mt=rnd.choice(leaves)
            for a in range(6):g.rod(pt(a/6),pt((a+1)/6),.0064-.00076*a,mt,5,.00566-.00076*a)
            for k in range(5):
                t=u(.18,.313)+k*.118
                an=q*.658+j*2.4+3.032*k
                d=V((cos(an),sin(an),0));p=V((-d.y,d.x,0))
                h=u(.163,.613);w=u(.009,.021);l=u(.231,.627);drp=u(.046,.338)
                for n in range(8):
                    a=n/7
                    mid=pt(t)+d*(a**1.52*l)+v*(a*.11)+V((0,0,h*sin(a*pi*.644)-drp*a**2))
                    wd=w*(.03+sin(a*pi*.918+.19)**.787)
                    row=[mid-p*wd,mid+V((0,0,.0028)),mid+p*wd]
                    if n:g.join(row,prev,mt,False,True)
                    prev=row
            if u(0,1)<.286:
                end=pt(1.);vec=V((.124+v.x*.224,v.y*.216,u(.181,.314)))
                g.rod(end,end+vec,.0017,spikes[0],5,.00031)
                for k in range(49):
                    a=2.4*k;t=k/51;p=end+vec*t
                    vv=V((cos(a),sin(a),sin(1.83*a)*.427))
                    leaf=p+.218*vec+vv*(.022+.012*sin(t*3.14))*u(.46,1.36)
                    mid=(p+leaf)*.5+V((.0052,.0011,-.0063))
                    c=rnd.choice(spikes)
                    g.rod(p,mid,.00044,c,4,.00262)
                    g.rod(mid,leaf,.00253,c,4,.00034)
        cc.append(g.bake('芦荻分株',linkall=False))
    def spawn(x,y,h,r):
        return instance(rnd.choice(cc),'芦荻',(x,y,h),rot=u(-.84,.79),scale=(r,r,r))
    return spawn
