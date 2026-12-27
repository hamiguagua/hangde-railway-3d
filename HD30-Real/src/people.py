from cinema import *
# Small background walkers. The foot trajectory is in the local +Y direction.
def pedestrians(m,groups=None,floor=0.,cases=False):
    split('32  ·  站前旅客与行李' if cases else '32  ·  林荫大道上的学生')
    upgraded=K in ('campus','plaza')and opt('life','')=='take2'
    if upgraded:
        from wardrobe import dress
    rn=random.Random(397 if not upgraded or groups else 4583);u=rn.uniform
    order=12 if K=='plaza' and floor>.2 else 0
    def palette(name,p):return [material(name+str(i),j,.718,.017)for i,j in enumerate(p)]
    hair=palette('发色',['241e1b','161819','130f0f','2d241e'])
    skin=palette('肤色',['c79171','ca9f87','ba805d'])
    pants=palette('长裤',['333330','2b3843','424e60','23222b','262831','ae9676'])
    top=palette('上衣',['e3e8e5','aca7a0','294465','e7e0ce','351b2b','446584','23313c','c15c46','322b2a','e5ddcd','e7e7e5'])
    def person(x,y,sd,vel):
        nonlocal order
        if upgraded and y<59:
            dress(m,x,y,sd,vel,floor,order)
            order+=1
            return
        height=u(.91,1.084);phase=u(.0,2*pi)
        root=empty('旅客' if cases else '学生');root.scale=(height,)*3;root.rotation_euler.z=pi if sd==-1 else (0. if sd==1 else sd)
        heading=root.rotation_euler.z;pull=cases and rn.random()<.48
        sk=rn.choice(skin);ha=rn.choice(hair);tee=rn.choice(top);pant=rn.choice(pants)
        bag=rn.choice([m['mask'],m['seal'],top[2],top[7]])
        r0=rn.random()
        g=Build()
        ball(g,(0.,.014,1.184),(.183,.116,.33),tee,12,10)
        g.rod((0.,.012,.905),(0.,.013,1.282),.15,tee,12,.17)
        ball(g,(0.,.011,.933),(.168,.122,.142),pant,10,7)
        g.rod((0.,.02,1.361),(0.,.025,1.541),.072,sk,9)
        ball(g,(0,.035,1.58),(.099,.112,.129),sk)
        ball(g,(0,.01,1.649),(.112,.133,.099),ha)
        if r0<.32:
            ball(g,(0,-.081,1.512),(.112,.057,.181),ha)
            ball(g,(.05,-.118,1.548),(.054,.059,.079),ha)
        if rn.random()<.74:
            ball(g,(0.,-.135,1.155),(.155,.101,.224),bag,12,8)
            for k in [-1,1]:
                g.pipe([(k*.126,-.16,1.27),(k*.132,.0,1.426),(k*.155,.1,1.334),(k*.17,.081,1.142),(k*.116,-.135,1.064)],.023,bag)
        if pull:
            shell=rn.choice([m['iron'],m['hub'],m['mask'],top[4],top[2],top[3]])
            g.box(.296,-.43,.342,.372,.263,.552,shell,(.231,0,0))
            for j in range(8):
                g.box(.14+j*.0413,-.564,.309,.019,.018,.5,m['steel'],(.231,0,0))
            for a in [.199,.396]:
                g.rod((a,-.41,.277),(a,-.128,.913),.013,m['chrome'])
                ball(g,(a,-.505,.052),(.026,.048,.048),m['seal'])
            g.rod((.199,-.128,.913),(.396,-.128,.913),.019,m['mask'])
        if K=='campus':
            for k in (-1,1):
                ball(g,(k*.091,.031,1.578),(.017,.021,.026),sk,10,7)
                ball(g,(k*.04,.138,1.595),(.008,.01,.006),ha,9,6)
                g.rod((k*.021,.134,1.609),(k*.052,.127,1.612),.005,ha,7)
            ball(g,(0,.143,1.564),(.017,.014,.025),sk,9,7)
            g.pipe([(-.053,.125,1.396),(0,.129,1.312),(.053,.125,1.396)],.0065,bag,7)
            g.box(0,.132,1.284,.051,.011,.064,top[0],(.063,.051,.031))
            g.box(0,.139,1.304,.051,.002,.015,top[2])
            # Thin waistband, t-shirt hem and folded cotton sleeve.
            for h in [1.014,1.042]:g.rod((0,.011,h),(0,.011,h+.012),.156,tee,14)
        g.bake('衣饰',root)
        for k in [-1,1]:
            g=Build()
            g.rod((0.,0.,-.015),(k*.044,0.,-.277),.072,tee,10,.051)
            ball(g,(0.,0.,-.009),.074,tee,12,7)
            g.rod((k*.044,0.,-.265),(k*.05,.106,-.514),.051,sk,10,.035)
            ball(g,(k*.05,.119,-.536),(.041,.061,.068),sk,10,7)
            arm=g.bake('手臂',root,location=(k*.172,.002,1.347))
            g=Build()
            g.rod((0,0,.023),(0,0,-.434),.081,pant,10,.067)
            ball(g,(0,0,-.418),.069,pant,9,7)
            thigh=g.bake('大腿',root,location=(k*.093,.005,.896))
            g=Build()
            g.rod((0,0,0),(0,0,-.399),.067,pant,9,.051)
            if K!='campus':ball(g,(0,.053,-.415),(.061,.133,.053),top[0],12,7)
            leg=g.bake('裤腿和鞋',thigh,location=(0,0,-.421))
            if K=='campus':
                g=Build()
                ball(g,(0,.049,0),(.059,.137,.048),top[0],12,7)
                ball(g,(0,.049,-.027),(.062,.14,.025),pants[0],12,7)
                g.box(0,-.023,.016,.087,.107,.061,top[0],(.11,0,0))
                for j in range(3):g.rod((-.044,.057+.018*j,.029),(.042,.069+.018*j,.037),.0037,bag,5)
                shoe=g.bake('鞋底和鞋面',leg,location=(0,0,-.415))
                for f in range(A-2,Z+4):
                    seconds=(f-A)/25
                    stride=1.317;end=.533;L=2*pi
                    t=(phase/L+seconds*vel/(stride*height)+(.5 if k<0 else 0))%1.
                    swing=max(0,(t-end)/(1-end))
                    foot=stride*(end*.5-t+swing*swing*(3-2*swing))
                    lift=.106*sin(pi*swing)**1.44
                    roll=.119*sin(L*t)-.36*sin(pi*swing)**2
                    hip=.837+.034*cos(2*L*(t-.258))
                    down=hip-.056-lift
                    d=min(.8355,hypot(foot,down))
                    a=atan2(foot,down)+acos(min(1.,(.421**2+d*d-.415**2)/(2*.421*d)))
                    bend=acos(max(-1,min(1,(.421**2+.415**2-d*d)/(2*.421*.415))))-pi
                    thigh.rotation_euler.x=a;leg.rotation_euler.x=bend
                    shoe.rotation_euler.x=roll-a-bend
                    arm.rotation_euler.x=-.288*cos(t*L-.105)-.13
                    for part in [thigh,leg,shoe,arm]:part.keyframe_insert(data_path='rotation_euler',index=0,frame=f)
                    if k==1:
                        sway=.0162*sin(t*L-.217)
                        root.location=(x-vel*seconds*sin(heading)+sway*cos(heading),y+vel*seconds*cos(heading)+sway*sin(heading),floor+height*(hip-.896))
                        root.keyframe_insert(data_path='location',frame=f)
                for part in (thigh,leg,arm,shoe):linear(part)
                continue
            for f in range(A-2,Z+4,2):
                sec=(f-A)/25;ang=phase+2*pi*sec*vel/(1.388*height)
                s=ang if k==1 else ang+pi
                arm.rotation_euler.x=-.512 if k==1 and pull else (-.285*sin(s)-.136)
                thigh.rotation_euler.x=.351*sin(s)+.093
                leg.rotation_euler.x=-.137-.522*max(0,cos(s+.387))**2
                for o in [arm,thigh,leg]:
                    o.keyframe_insert(data_path='rotation_euler',index=0,frame=f)
                if k==1:
                    root.location=(x-vel*sec*sin(heading),y+vel*sec*cos(heading),floor+.018+.023*cos(2.*s))
                    root.keyframe_insert(data_path='location',frame=f)
            for o in [arm,thigh,leg]:linear(o)
        linear(root)
    for x,y,sd,n in groups or [(-4.4,27.3,1,2),(2.87,34.84,-1,2),(.9,53.,1,1),(5.,50.,-1,1),(-6.4,76.,-1,3),(3.8,86,1,2),(-2.,96.,1,1),(6.1,119.,-1,2),(-1.4,107.,1,2),(3.4,159.,-1,3),(-4.7,150.,1,1),(-2.3,178.,-1,3),(-5.7,199.,1,2),(-3.5,45,-1,1)]:
        v=u(1.09,1.473)
        for j in range(n):
            if upgraded and cases:
                person(x+j*1.043*(1. if abs(sd)==1 else cos(sd)),y+u(-.138,.127)+j*(0. if abs(sd)==1 else 1.097*sin(sd)),sd,v+u(-.083,.083))
            else:person(x+j*.887*(1 if abs(sd)==1 else cos(sd)),y+u(-.312,.338)+j*(0 if abs(sd)==1 else .86*sin(sd)),sd,v+u(-.083,.083))
