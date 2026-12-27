from real import *
from crown import secondary
from patina import smears
from basin import BankBuild
def weather(m):
    style=opt('sun','evening')
    if style=='evening':
        sky('qwantani_late_afternoon_puresky',-3,.561,1.446,.238,None,1.21,.021)
    elif style=='overcast':
        sky('kloofendal_overcast_puresky',-82,.538,1.843,.327,None,1.177,.012)
        sun(67,22,3.685,'ffebca',3.473)
    elif style=='honey':
        sky('industrial_sunset_02_puresky',-116,.63,1.11,.326,None,1.156,.0276)
        sun(-49,18,4.137,'ffdda9',3.736)
    else:
        sky('industrial_sunset_02_puresky',15,.723,1.447,.196,None,1.193,.028)
        sun(57,26,4.5,'ffdfbf',4.173)
    project(m['pave'],'concrete_floor_worn_02',2.89,.689,1.61,(.192,.572),.0042)
    project(m['bed'],'concrete_floor_02',4.93,.832,1.647,(.268,.609),.00476)
    project(m['con'],'concrete_wall_009',5.613,.738,1.892,(.312,.719),.0043)
    project(m['brown'],'brushed_concrete',.91,.681,1.172,(.175,.534),.000413)
    mtval(m['pave'],'Coat Weight',.194)
    mtval(m['bed'],'Coat Weight',.364)
    smears(m['con'],.596,.244,'5c5746')
    smears(m['steel'],.148,3.721,'838280')
def details(m):
    r=random.Random(4478);u=r.uniform
    for name,ma in [(ma.name,ma)for ma in b.data.materials]:
        if name.startswith('主塔'):
            project(ma,'concrete_wall_009',9.77,.713,1.826,(.39,.761),.0051)
            smears(ma,.477,.553,'675f54')
        if name=='河滩草坡':
            mtval(ma,'Specular IOR Level',.102)
        if name=='沿线道路':
            project(ma,'clean_asphalt',7.028,.713,1.921,(.218,.664),.0072)
        if name=='护岸块石':
            project(ma,'granite_wall',6.63,.872,1.761,(.34,.55),.0264)
        if name=='粉墙':
            project(ma,'concrete_wall_009',5.414,.673,1.717,(.22,.613),.0079)
        if name=='船舷氧化红':
            project(ma,'concrete_floor_worn_02',2.47,.853,1.617,(.279,.518),.014)
        if '沿岸农田'in name:
            mtval(ma,'Specular IOR Level',.092)
    shrubs=secondary('b1c9d3',1332,.813,.913,True)
    for o in list(scene.objects):
        if not o.name.startswith('林带'):continue
        x,y,z=o.location
        if abs(x)>374 or abs(y)>296:continue
        if abs(x+74.)<5. or abs(x-14.)<5.:
            o.scale.z*=.687
            o.scale.x*=.746;o.scale.y*=.72
        if u(0,1)<.281:
            h=3.36*o.scale.z
            shrubs(x,y,z-.12,h,u(.579,.926),1 if r.random()<.271 else 0)
            b.data.objects.remove(o,do_unlink=True)
    split('48  ·  堤岸藤蔓与护坡')
    # Low banks on both sides, stepped quay, mooring rings, ladders, fenders and reeds.
    z=-14.14
    green=shade('岸边青苔','4e5839',.667)
    rampfield(green,[(.139,'372e22'),(.486,'43522c'),(.789,'918a42')],.343)
    mat=scan('石驳岸 · 木桩','756858','brushed_concrete',3.591,.871,1.544,(.372,.632),.0164)
    chalk=scan('护岸白石','bbb6a7','concrete_wall_009',4.314,.703,1.745,(.266,.659),.0091)
    steel=shade('护栏','8c908f',.347,.663)
    wire=shade('氧化镀锌钢','55413a',.43,.517)
    flat=shade('橙色标志','cb5e20',.231,.138)
    rub=shade('系船垫','2c2e2e',.67)
    g=BankBuild()
    for k,xx in [(-1,-69),(1,9)]:
        g.box(xx-.338*k,0,z+.371,.339,917,.777,green)
        for j in range(-139,73):
            y0=j*2.663
            g.box(xx-k*.33,y0,z+1.246,.387,2.582,.137,mat)
            g.box(xx-k*.336,y0,z+1.929,.406,2.589,.314,chalk)
            if j%6==0:
                for y1 in [y0-.6,y0+.6]:
                    g.rod((xx-.64*k,y1,z-.6),(xx-.64*k,y1,z+1.724),.066,wire,9)
                for j1 in range(9):
                    h=z-.546+.264*j1
                    g.rod((xx-.64*k,y0-.67,h),(xx-.64*k,y0+.67,h),.049,mat)
                g.box(xx-.706*k,y0+2.,z+.91,.221,.681,1.821,mat)
            if abs(y0)<7:continue
            for jj in range(r.choice([1,2,3,5])):
                tt=abs(1.+sin(y0*.079+4.33*k))
                shrubs(xx-k*u(.816,1.917),y0+u(-1.9,1.67),z-.75,u(1.45,3.071)*(.37+.45*tt),u(.814,1.819),1)
            if u(0,1)<.782:
                shrubs(xx+k*u(6,9.63),y0+u(-1.953,1.82),z+1.262,u(1.983,4.571),u(.923,1.37),1)
    g.bake('护岸步道与系船柱')
    split('24  ·  桥塔施工分缝、灯具与斜拉索锚头')
    g=Build()
    cy=-2.36
    steelgrey=scan('预制段分界','888782','smooth_concrete_floor',5.913,.691,1.843,(.431,.719),.0041)
    for sd in (-1,1):
        x=sd*115.
        for k in (-1,1):
            for j in range(18):
                h=3.96*j+.31
                y=cy+k*max(1.51,10.811-.1462*h)
                a=3.024-.01672*min(51.,h);w=1.909-.0071*h
                g.box(x,y,h,a*2.+.042,2*w+.083,.034,steelgrey)
            for zz in (31.843,32.884,69.27):
                g.box(x+2.01*k,cy,zz,.221,11 if zz<45 else 2.691,.136,steelgrey)
            g.rod((x-.89,cy+1.773*k,74.75),(x-.819,cy+1.773*k,75.94),.04,steel)
            g.rod((x+1.591,cy+1.884*k,74.75),(x+1.591,cy+1.884*k,76.892),.033,steel)
            g.rod((x,cy+k*10.656,-2.298),(x+1.176,cy+k*8.481,-3.883),.292,m['iron'])
            for j in range(-27,28):
                xx=x+4.*j
                yy=cy+k*6.821
                g.box(xx+2.,cy+6.31*k,-1.749,3.983,.172,.226,m['iron'])
                g.box(xx,cy+6.311*k,-1.706,.246,.305,.371,steelgrey)
                g.beam((xx,cy+4.215*k,-3.127),(xx,yy,-1.14),.174,.194,steel)
                for a in [-1,1]:g.beam((xx+a*2.,cy+5.42*k,-2.632),(xx,yy,-1.218),.129,.143,m['steel'])
                for i in range(4):
                    g.box(xx+i,cy+7.56*k,-.57,.026,.037,1.243,steelgrey)
                for i in [-1,1]:
                    g.box(xx+i,cy+7.561*k,-.146,.266,.064,.196,chalk)
                    g.box(xx+i,cy+7.608*k,-.133,.163,.021,.077,flat)
                for h in (-.09,.01):
                    g.rod((xx-2,cy+k*5.344,h),(xx+2,cy+k*5.344,h),.054,m['iron'],8)
                if j%4==1:
                    g.box(xx,yy-.561*k,.626,.243,.131,1.19,steel)
                    g.box(xx,yy-.551*k,1.23,.344,.166,.186,m['seal'])
                    g.box(xx,yy-.673*k,1.245,.289,.112,.092,m['board'])
    g.bake('主跨翼板、边桁和钢托架')
    if K=='tiaoxi':
        split('51  ·  货船栏杆、驾驶室与船尾涟漪')
        vessel=b.data.objects['内河货船']
        g=Build()
        lifering=shade('救生圈','ff572d',.541)
        foam=shade('船舷浪花','d4e1db',.488,.043)
        rust=scan('货船舱盖','39464a','brushed_concrete',2.483,.76,1.594,(.237,.449),.0087,.43)
        for k in (-1,1):
            g.box(3.192*k,-12.865,6.207,.182,.099,2.49,m['board'])
            for s in range(11):g.box(s*.644-3.191,-13.141,6.66,.071,.084,1.338,m['board'])
            g.box(3.599*k,-15.29,6.784,.075,4.312,.125,m['board'])
            for j in range(5):
                g.box(3.61*k,-13.23-j,6.714,.034,.109,1.115,m['board'])
            for h in (2.43,2.744,3.166):
                g.rod((4.843*k,-18,h),(4.843*k,16,h),.039,steel,8)
            for y0 in range(-18,17,2):
                g.rod((4.841*k,y0,1.898),(4.841*k,y0,3.169),.044,steel,7)
            for j in (-1,1):
                for a in range(12):
                    v=a*pi/6
                    g.rod((4.847*k,-12.2+j*1.54+.481*cos(v),3.032+.481*sin(v)),(4.847*k,-12.2+j*1.54+.481*cos(v+.53),3.032+.481*sin(v+.53)),.073,lifering if a%3 else m['board'],8)
            for j in range(826):
                y0=u(-46.3,20.86)
                free=max(0.,-y0-16.)
                x0=k*(4.886+.191*free+u(.08,1.096)+u(-.04,.039)*free+.211*sin(.641*y0+k)-max(0.,y0-16)*.255)
                ball(g,(x0,y0,u(-.12,.013)),(u(.063,.239),u(.094,.367),u(.032,.116)),foam,5,3)
            for j in range(587):
                t0=u(0.,1.)**2.158
                y0=-20.92-31.5*t0
                x0=k*(.936+u(-1.023,1.32)+t0*u(-1.39,3.16)+.281*sin(y0))
                ball(g,(x0,y0,u(-.096,.021)-.082*t0),(u(.086,.382),u(.101,.432),u(.043,.128)),foam,5,3)
        for j in range(4):
            g.box(0,3.417+6.239*(j-2),2.974,8.,6.13,.37,rust)
            for i in range(6):g.box(0,1.11+6.239*(j-2)+1.03*i,3.132,8.06,.256,.139,m['hub'])
        g.rod((0,-15.31,9.447),(0,-15.31,10.881),.102,m['iron'])
        g.box(0,-15.31,10.6,2.53,.149,.157,m['board'])
        g.bake('货轮甲板、驾驶舱围栏与缆绳',vessel)
        split('48  ·  远处的城镇轮廓')
        plaster=shade('远城建筑','bcbab6',.662)
        glass=shade('远城幕墙','344756',.243,.383)
        for mt in (plaster,glass):fogmat(mt,'a1b5c1',1241,.693)
        g=Build()
        for j in range(61):
            x=236+(j%9)*46.7+u(-2,3);y=-517+(j//9)*53.396+u(-9.2,10.4);h=u(27.,72.)
            if x<336 and y> -266:continue
            g.box(x,y,z+h/2,14.,24.,h,plaster)
            g.box(x,y,z+h+.65,12.6,16.68,1.412,plaster)
            g.box(x,y,z+h+2.08,6.32,7.97,1.962,glass)
            for q in range(2,round(h/3.21)):
                for jj in (-1,0,1):
                    g.box(x-7.11,y+7.3*jj,z+3.18*q,.186,5.78,1.771,glass)
                    g.box(x+4.2*jj,y+12.11,z+3.18*q,3.47,.231,1.803,glass)
            for k in (-1,1):g.box(x+5.323*k,y,z+h*.5,1.3,24.5,h+.65,plaster)
        g.bake('远岸建筑群')
