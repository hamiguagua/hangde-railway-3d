from real import *
def weather(m,way,reshape):
    # A grey early-summer sky and grazing skylight from the open end of the bridge.
    root=b.data.objects['车厢 1']
    for o in root.children:
        if o.type=='LIGHT':
            if o.name.startswith('驾驶室灯组'):o.data.energy*=2.769
            if o.name.startswith('仪表照明'):o.data.energy*=1.483
    light('驾驶舱天光',(1.07,.522,2.933),5.811,'f8efe3',.68,(2.388,.592,2.547),.37,parent=root,gloss=.073)
    for key,v in [('hot',19.53),('led',1.618),('read',1.633)]:
        mtval(m[key],'Emission Strength',v)
    mtval(m['mask'],'Coat Weight',.458)
    mtval(m['mask'],'Metallic',.349)
    mtval(m['front'],'Base Color',col('b9c8ce'))
    nt=m['front'].node_tree
    mag=next(n for n in nt.nodes if n.type=='MATH'and n.operation=='MULTIPLY_ADD')
    mag.inputs[2].default_value=.291
    mag.inputs[1].default_value=.698
    pane=next(n for n in nt.nodes if n.type=='BSDF_TRANSPARENT')
    pane.inputs[0].default_value=col('bfc6c1')
    # Slightly damp, varying reflectivity of the rail channel. Restrict polished patches
    # to depressions. The fasteners remain matte and the crown of the steel stays clean.
    for mt in b.data.materials:
        if mt.name.startswith(('见水混凝土','雨后的预制枕轨')):
            nt=mt.node_tree;pl=nt.nodes['Principled BSDF']
            tc=nod(nt,'TexCoord');mp=nod(nt,'VectorMath',operation='MULTIPLY')
            link(nt,tc,'Object',mp,0);mp.inputs[1].default_value=(.811,1.438,.711)
            n=nod(nt,'TexNoise');link(nt,mp,0,n,0);val(n,'Scale',1.479);val(n,'Detail',5.762);val(n,'Roughness',.623)
            spec=nod(nt,'MapRange');link(nt,n,0,spec,0);val(spec,'From Min',.404);val(spec,'From Max',.554);val(spec,'To Min',.027);val(spec,'To Max',.773)
            link(nt,spec,0,pl,'Coat Weight')
            val(pl,'Coat Roughness',.055);val(pl,'Coat IOR',1.335)
            for i,q in enumerate((tc,mp,n,spec)):q.location=(-1813+i*307,1778)
        if mt.name.startswith('积水'):
            mtval(mt,'Coat Weight',.863);mtval(mt,'Metallic',.253);mtval(mt,'Coat Roughness',.032)
    split('28  ·  车顶弧形声屏障与远端支架')
    grate=scan('声屏障格栅','929a9b','brushed_concrete',1.091,.653,1.451,(.187,.336),.00174,.603)
    edge=band(shade('雨后防护横梁','b8bdbf',.337,.665),.185,.442,3.741,.00127)
    support=scan('灰色隔音板','929b9a','concrete_floor_02',.831,.643,1.376,(.22,.48),.00216,.43,.126)
    ash=shade('吸音棉阴面','535b5a',.523,.413)
    bolt=shade('钢架连接板','747b7d',.241,.645)
    strap=shade('黑色绑扎带','2e3232',.51,.286)
    g=Build()
    # The enclosure is behind the departing end of the curve. The camera stays outside it.
    base=float(opt('hoop',72))
    def post(x,k,j):
        y=2.36+k*6.312
        g.box(x,y,.16,.362,.571,.91,grate)
        g.box(x,y,.613,.441,.523,.103,bolt)
        g.box(x,y,3.487,.195,.243,5.837,edge)
        for s in [-1,1]:
            g.box(x,y+s*.114,3.319,.236,.032,5.524,grate)
            g.rod((x+s*.143,y-.157,.584),(x+s*.143,y-.157,.759),.021,strap,7)
        prev=(x,y,6.36)
        for n in range(1,15):
            ang=pi*.5*n/14
            p=(x,y-k*2.1*(1.-cos(ang)),6.36+2.1*sin(ang))
            g.rod(prev,p,.137,edge,9)
            if n%5==0:g.rod(prev,p,.163,bolt,10)
            prev=p
        g.rod(prev,(x,2.36,8.46),.142,edge,10)
        for z in (1.56,4.126,6.48):
            g.box(x,y,z,.269,.319,.148,bolt)
            g.rod((x-.131,y,z),(x-.167,y,z),.042,strap,7)
        if j:
            for h in (1.59,4.12,6.363):
                g.rod((x-5.12,y,h),(x,y,h),.071,grate,7)
            for v in (2.144,4.199):
                g.rod((x-5.12,2.36+k*v,8.494),(x,2.36+k*v,8.494),.089,grate,7)
            for h in (.52,1.03,1.54,4.37,4.88,5.39,5.90,6.41):
                g.box(x-2.56,y+k*.08,h,5.09,.136,.491,grate if h<4 else support)
                for v in (-.16,0.,.16):g.box(x-2.561,y-k*.003,h+v,5.032,.042,.028,ash)
            for v in range(5):g.box(x-.512-1.024*v,y,2.942,.064,.072,2.278,grate)
            g.box(x-2.56,y,2.942,5.088,.057,2.239,m['wglass'])
            for h in (2.38,2.53,3.09):g.box(x-2.56,y-k*.036,h,5.1,.016,.022,edge)
        if j%5==2:g.rod((x,y-k*.133,3.99),(x+4.99,y-k*.133,6.301),.054,edge,7)
    for j in range(39):
        for k in [-1,1]:post(base+j*5.12,k,j)
    reshape(g);g.bake('弧形龙骨、声屏障和透光带')
    g=Build()
    # Cable saddles, marks left by lashing straps, sleeves, suspension wires and earthing jumpers.
    u=random.Random(56085).uniform
    for j in range(-2,9):
        x=3.21+j*26.88
        for k in (-1,1):
            y=2.36+k*5.433
            for i in range(2):
                x0=x+k*(.08+i*.126)
                h=3.12+i*.165
                g.rod((x0,y-.179*k,h),(x0,y-.171*k,h+.337),.043,strap)
                for n in range(21):
                    def pt(s):
                        return x+26.88*s,y+.087*k+i*.053,h+.201-.417*sin(s*pi)+.013*cos(s*6.28)
                    g.rod(pt(n/21),pt((n+1)/21),.0138,ash,6)
            for h in (5.2,5.24,5.28,5.32,5.36):
                g.rod((x,y,h),(x,y,h+.0228),.131,strap,9)
            for i in range(7):
                g.rod((x-.122,y-.134*k,1.64+.21*i),(x-.122,y+.111*k,1.64+.21*i),.013,bolt,7)
            for i in range(2):
                g.rod((x,y,6.651),(x-3.221,2.36+k*(3.061+1.23*i),6.872),.0065,ash,7)
    for i in range(-39,108):
        x=i*1.283
        for k in (-1,1):
            y=2.36+k*5.836
            for n in range(3):
                g.box(x-.314+.116*n,y-k*.403,.062,.061,.947,.016,ash)
            g.box(x,y-k*.369,.064,.104,1.072,.024,edge)
            g.rod((x,y-k*.85,.064),(x,y-k*.85,.093),.032,bolt,6)
    reshape(g);g.bake('加密架空线、雨水沟盖板与支架')
