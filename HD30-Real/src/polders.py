from real import *
from crown import secondary
from patina import smears
from cab import wall
def weather(m):
    style=opt('dusk','drizzle')
    if style=='drizzle':
        # Similar sky and key direction to the curved track, no baked environment cards.
        sky('kloofendal_overcast_puresky',-112,.629,1.786,.302,None,1.232,.004)
        if K=='running':sun(115,22,3.682,'ffebc7',2.447)
        else:sun(34,34,4.469,'ffedcc',2.851)
    elif style=='fair':
        sky('qwantani_late_afternoon_puresky',-123,.602,1.376,.336,None,1.154)
    elif style=='bright':
        sky('kloofendal_overcast_puresky',-148,.87,1.627,.377,None,1.127)
    else:
        sky('industrial_sunset_02_puresky',-91,.563,1.229,.331,None,1.323,.014)
        sun(48,19,3.56,'ffe1b4',3.117)
    project(m['pave'],'concrete_floor_worn_02',2.146,.733,1.622,(.174,.534),.00223)
    project(m['bed'],'concrete_floor_02',2.919,.774,1.498,(.191,.639),.00275)
    project(m['con'],'concrete_wall_009',5.432,.77,1.839,(.313,.756),.0043)
    project(m['brown'],'brushed_concrete',.891,.609,1.073,(.239,.598),.000524)
    mtval(m['pave'],'Coat Weight',.293)
    mtval(m['bed'],'Coat Weight',.387)
    smears(m['con'],.493,.573,'564c41')
    smears(m['steel'],.18,3.19,'797b76')

def barrier(m):
    split('26  ·  接线端子、通风百叶与防护栏')
    g=Build()
    grating=band(shade('铝格栅','aaa9a1',.381,.618),.155,.417,16.5,.00071)
    line=shade('钢芯胶皮线','1b2127',.383,.067)
    white=scan('落水管与承插法兰','bdbfba','brushed_concrete',.747,.421,1.227,(.261,.54),.00121,.239,.213)
    dirt=scan('混凝土板拼缝','79746a','concrete_floor_worn_02',1.66,.774,1.34,(.171,.471),.00352)
    paint=shade('线路号蓝底','24486a',.417,.115)
    stain=scan('雨水、灰尘、铁锈','494544','asphalt_03',.891,.634,1.421,(.154,.389),.00108,.337)
    for j in range(16):
        x=j*2.-15.
        y=3.579
        g.box(x,y,.765,.061,.065,1.033,m['steel'])
        for h in (.534,.816,1.258):
            g.rod((x-1,y,h),(x+1,y,h),.026,m['steel'],9)
            g.rod((x-.066,y,h),(x+.066,y,h),.036,grating,10)
        g.box(x,y,.321,.183,.188,.062,m['iron'])
        for k in [-1,1]:
            g.rod((x+.06*k,y-.062,.322),(x+.06*k,y-.062,.398),.017,grating,6)
        g.box(x,y+.116,.154,.107,.118,.374,dirt)
        g.box(x,y-.511,-.149,1.964,.638,.128,m['pave'])
        for l in range(8):
            g.box(x-.891+.251*l,y-.481,-.078,.034,.574,.016,dirt)
            g.box(x-.891+.251*l,y-.484,-.071,.021,.517,.016,m['steel'])
        for r in (-1,1):
            y0=-2.36+5.979*r
            # Rounded drip edges and small exposed seams at the precast panel ends.
            g.box(x,y0+r*.256,-.521,1.993,.024,.17,dirt)
            g.rod((x-1,y0+r*.257,-.443),(x+1,y0+r*.257,-.443),.018,white,8)
            g.box(x-1.,y0+r*.262,-.481,.027,.013,.726,dirt)
            g.box(x,y0+r*.311,-.695,1.963,.036,.061,m['con'])
            for i in (-1,1):
                g.box(x+i*.803,y0+r*.279,-.474,.061,.063,.134,stain)
                g.rod((x+i*.803,y0+r*.286,-.473),(x+i*.803,y0+r*.346,-.473),.014,m['hub'],6)
            g.rod((x-1,y0-r*1.111,-.032),(x+1,y0-r*1.111,-.032),.041,line,10)
            g.rod((x-1,y0-r*1.011,-.017),(x+1,y0-r*1.011,-.017),.036,m['iron'],9)
            g.rod((x-1,y0-r*.971,-.053),(x+1,y0-r*.971,-.053),.022,line,7)
        for k in (-1,1):
            g.box(x-.998,-2.36+.544*k,-.186,.072,.119,.348,grating)
            g.rod((x-1,-2.36+.531*k,.01),(x+1,-2.36+.531*k,.01),.021,m['iron'])
    for r in (-1,1):
        yy=-2.36+r*1.989
        # Real downspouts with fixing straps, sleeves and elbows between the cap and the lower pier shaft.
        g.pipe([(14.345,yy,.042),(14.345,yy,-3.421),(14.495,yy,-3.587),(14.663,yy,-3.973),(14.741,yy,-4.479),(14.571,yy,-11.603)],.065,white,10)
        for i in range(6):
            z=-4.724-i*1.244
            x=14.739-i*.035
            g.rod((x,yy,z),(x,yy,z-.079),.08,dirt,9)
            g.box(x+.205,yy,z,.476,.119,.053,m['iron'])
            g.box(15.02,yy,z,.051,.357,.089,white)
        for j in range(2):
            g.box(16.,-2.36+r*2.718,-4.01-j*.074,2.21,.091,.039,dirt)
        for i in range(3):
            g.box(16.,-2.36+r*1.949,-8.12-i*.88,2.103,.088,.016,dirt)
    proto=g.bake('预制梁走道、盖板和排水',linkall=False)
    for i in range(-10,15):
        instance(proto,'梁侧附件',(32*i,0,0))
    # Trackside junction cabinets, bolt groups and poles carry an individual serial plate.
    for j in range(-5,6):
        x=j*40+10 
        g=Build()
        for y in [-7.736,3.016]:
            for h in [.725,.982,1.061,2.213,2.287,4.21]:
                g.rod((x,y,h),(x,y,h+.032),.127,m['hub'],11)
            g.box(x+.13,y,3.419,.056,.428,.229,paint)
            for q in range(6):g.box(x+.146,y+.056*(q-2.5),3.417,.038,.036,.084,white)
            g.box(x+.147,y,1.861,.066,.105,.205,white)
            g.rod((x+.141,y+.038,1.334),(x+.141,y+.038,.415),.018,grating,7)
            g.pipe([(x+.142,y+.04,1.361),(x+.143,y+.051,.612),(x+.253,y+.056,.516),(x+.34,y-.145,.446),(x+.451,y-.21,-.076)],.014,line)
            for q in (-1,1):g.box(x+.122*q,y,.536,.048,.452,.05,grating)
        y=-2.36
        g.box(x-3.9,y,.084,.625,.473,.364,m['iron'])
        g.box(x-3.9,y,.259,.657,.517,.051,grating)
        g.box(x-4.23,y,.109,.014,.361,.205,m['hub'])
        for l in range(3):
            g.rod((x-4.,y-.371,.187+l*.107),(x-4.,y-.371,.279+l*.107),.077,m['red'] if l%2==0 else white,9)
        g.bake('牵引接触网护线与接地 %d'%j)
    return grating

def passing(m,root):
    from coach import around
    split('28  ·  窗框漏水口、车窗内引导图和雨珠')
    g=Build()
    yellow=shade('橙黄印记','ffc72e',.216,.135)
    black=shade('橡胶条','101417',.427)
    white=shade('亚光白字','dfded7',.416)
    rain=band(shade('玻璃外叶雨珠','9caca9',.052,.782,.421),.054,.131,484.,.00005)
    r=random.Random(41161);u=r.uniform
    brand1=shade('侧门 · 德清蓝','177ca7',.33,.171)
    brand2=shade('侧门 · 莫干山青','719448',.286,.154)
    for y in (-1,1):
        name=sign('DEQING 德清',wall(3.048,2.385,y,.013),.317,.046,white,'msyhbd.ttc','back' if y>0 else 'front',.002,par=root)
        name.rotation_euler.x-=.055*y
        for i in range(5):
            pts=[]
            for j in range(26):
                q=j/25
                pos=wall(3.046+y*(q-.5)*.298,2.425+i*.009+.033*q+.015*sin(6.283*q+i*.567),y,.012)
                pts.append(pos)
            g.pipe(pts,.005,brand1 if i<2 else brand2,6)
        for i in range(22):
            x=3.064+(i-11)*.0118
            g.rod(wall(x,2.493,y,.013),wall(x,2.497+.022*abs(sin(.291*i))+.008*cos(i*1.24),y,.013),.0033,m['iron'],6)
        plac=sign('紧急解锁',wall(2.818,2.281,y,.021),.086,.018,white,'msyhbd.ttc','back' if y>0 else 'front',.001,par=root)
        plac.rotation_euler.x-=.055*y
        for i in range(4):
            z=2.253-.009*i
            g.rod(wall(2.774,z,y,.022),wall(2.852-.017*(i%2),z,y,.022),.0019,white,4)
    for j in range(4):
        x=6.482+j*4.56
        for y in (-1,1):
            # Dark frit glazing along the bonded edge of each window.
            for i in range(4):
                for k in range(123):
                    a=x+(k-61)*.0147
                    z=2.053+i*.00614
                    g.rod(wall(a,z,y,-.029),wall(a,z,y,-.027),.00244-.00033*i,black,5)
            for u0 in (2.03,3.075):
                for dx in [-.857,.858]:
                    pos=wall(x+dx,u0,y,.017)
                    g.box(*pos,.064,.008,.021,black)
            for k in range(7):
                z=.968+.011*k
                g.rod(wall(x-.208,z,y,.004),wall(x+.209,z,y,.004),.0037,m['hub'],7)
            for k in (-1,1):
                a=x+k*1.043
                g.pipe([wall(a,z,y,.007)for z in (1.626,1.913,3.278)],.0029,m['ink'],6)
                g.rod(wall(x+k*.869,2.19,y,-.029),wall(x+k*.869,2.19,y,-.027),.052,white,26)
                g.rod(wall(x+k*.869,2.19,y,-.026),wall(x+k*.869,2.19,y,-.025),.043,m['red'],26)
                g.rod(wall(x+k*.869,2.19,y,-.024),wall(x+k*.869,2.19,y,-.023),.037,white,26)
            if y==1:
                for i in range(520):
                    a=x+u(-.93,.93);h=u(2.05,3.05)
                    rr=u(.00032,.00229)
                    ball(g,wall(a,h,y,-.0296),(rr,.54*rr,rr*u(1.,2.76)),rain,5,3)
            for dx in [-.75,-.731,-.69,.69,.731,.75]:
                a=x+dx
                g.rod(wall(a,1.233,y,.008),wall(a,1.233,y,.012),.0051,m['hub'],7)
    for j in range(5):
        a=4.202+j*4.56
        for y in (-1,1):
            for l in range(9):
                x=a-.777+.191*l
                g.rod(wall(x,1.058,y,.019),wall(x,1.058,y,.026),.006,black,8)
            for x in [a-.517,a+.517]:
                g.box(*wall(x,3.306,y,.019),.053,.011,.021,m['steel'])
            g.pipe([wall(a+.836,h,y,.013)for h in [1.123,1.68,3.294]],.005,m['seal'])
    g.bake('曲面窗框与车门小件',root)
    # The protective glazing ends where the camera draws level with the front car.
    split('25  ·  半封闭廊架末端的槽钢与警示条')
    glass=next(mat for mat in b.data.materials if mat.name.startswith('青灰玻璃 · 吸声屏'))
    smears(glass,.211,2.36,'69787c')
    luxnoise(glass,.047,.146,2.587,.00163)
    wire=shade('暗电缆','323638',.34,.312)
    g=Build()
    for j in range(-1,11):
        x=4*j
        for l in range(4):
            xx=x+l
            for y in (3.826,-8.542):
                g.box(xx,y,1.253,.042,.101,1.642,m['steel'])
                for k in range(12):g.box(xx+.497,y,.38+k*.136,.927,.074,.033,m['iron'])
                for z in (1.932,3.625,5.416,6.353):g.box(xx+.5,y,z,1.003,.036,.021,m['iron'])
                for z in [2.192,2.211,2.325]:g.box(xx+.51,y-.044,z,1.004,.013,.016,white if z<2.31 else yellow)
            g.box(xx,3.513,.647,.074,.077,1.17,m['hub'])
        for y in [3.774,-8.521]:
            g.pipe([(x+2,y,4.821),(x+2.011,y,6.383),(x+2.041,y-.651,7.666)],.021,wire)
            for z in [1.11,1.88,2.61,3.474,3.986]:
                g.rod((x-.098,y,z),(x+.084,y,z),.032,m['steel'],8)
                g.rod((x-.083,y+.049,z),(x+.083,y+.049,z),.027,m['hub'],8)
    g.bake('金属鳍片和反光贴')

def treebelt(m):
    put=secondary('bcced2',1342,.759,.982)
    r=random.Random(10134);u=r.uniform
    for o in list(scene.objects):
        if not (o.name.startswith('沿岸树丛')or o.name.startswith('沿线阔叶树')):continue
        x,y,z=o.location
        if abs(x)>258 or abs(y)>261:continue
        if abs(y)<18 and K=='viaduct' and (o.name.startswith('沿岸') or u(0,1)<.49):
            for j in range(r.choice([2,3,5])):
                h=u(.79,2.841)
                put(x+u(-2.6,2.6),y+u(-1.,1.),z-.244,h,u(1.026,1.617),r.choice([1,2]))
            b.data.objects.remove(o,do_unlink=True)
        elif u(0.,1.)<.432:
            put(x,y,z-.399,3.3*o.scale.z,u(.437,.914),r.choice([0,0,0,1,2]))
            b.data.objects.remove(o,do_unlink=True)
        elif y<26 and y>-46:
            for j in range(r.choice([2,3,4])):
                put(x+u(-2.8,2.8),y+u(-1.7,1.7),z-.147,u(1.773,4.236),u(.91,1.61),r.choice([1,2]))
    if K=='running':
        for x0 in [-22.,-51.,-76.,-121.]:
            for j in range(11):
                put(x0+u(-6.5,6.5),u(12.27,17.88),-12.473,u(12.33,18.472),u(.526,.873))
    for ma in b.data.materials:
        if ma.name.startswith('树干')or ma.name.startswith('乡道'):
            project(ma,'asphalt_03',5.796,.63,1.485,(.29,.418),.0033)
        elif ma.name.startswith('乡居白墙'):
            project(ma,'concrete_wall_009',5.14,.441,1.296,(.27,.523),.0033)
        elif ma.name.startswith('鱼塘'):
            mtval(ma,'Metallic',.521)
            mtval(ma,'Coat Weight',.701)
            mtval(ma,'Coat Roughness',.067)
            mtval(ma,'Base Color',col('284a42'))
            luxnoise(ma,.073,.239,1.94,.0087)



def paddies(m,sites,xy,rot):
    split('06  ·  杭嘉湖平原、稻穗和河埠')
    seed=random.Random(2217);u=seed.uniform;pick=seed.choice
    # An irregular roadside shoulder and vegetation mask along the service road.
    for i,ma in enumerate(list(b.data.materials)):
        if ma.name.startswith('水稻'):
            n=int(ma.name[-1])
            for node in ma.node_tree.nodes:
                if node.type=='MIX_RGB' and node.blend_type=='MULTIPLY':
                    node.inputs[0].default_value=.951
                if node.type=='VALTORGB':
                    va,vb=node.color_ramp.elements
                    if va.color[0]>.19 and va.color[0]<.3:
                        va.color=(.128,.161,.056,1)
                        vb.color=(1.317,1.086,.371,1)
                        va.position=.313;vb.position=.683
                    else:
                        tint=col(['aba434','c99734','c3a334','91a937','b08a27','ae8625','d4aa2d','98a82e','859931','779533'][n])
                        va.color=tuple(c*.593 for c in tint[:3])+(1.,)
                        vb.color=tuple(c*1.334 for c in tint[:3])+(1.,)
            mtval(ma,'Specular IOR Level',.124)
        if ma.name in ('田边青草','低草丛','泥质田埂'):
            rampfield(ma,[(.234,'3a3222'),(.422,'35451c'),(.617,'6f7b31'),(.74,'977736')],.322,(.317,.721,1.),distort=.618)
        elif ma.name=='砂砾':
            project(ma,'concrete_floor_worn_02',7.81,.843,1.451,(.527,.921),.073)
        elif ma.name=='鱼塘 · 细浪':
            ma.diffuse_color=col('184346')
            for node in ma.node_tree.nodes:
                if node.type=='EMISSION':val(node,'Strength',.784)
    # Linked groups of wind-bent blades and drooping seed heads. One patch occupies four square metres.
    greens=[material('茎叶 · '+str(k),c,.794,fog=2107)for k,c in enumerate(('626c2b','85852f','a3a238','7f882e','848c39','9f7b29','707323','a4a141'))]
    spikes=[material('稻穗 · '+str(k),c,.817,fog=1886)for k,c in enumerate(('aa7f28','dbb73e','c9a132','c7b039','b7ac42','a9a344','cd9941'))]
    greens2=[material('草梢 · '+str(k),c,.781,fog=1024)for k,c in enumerate(('626731','535c23','7a7625','55572a','7c7828','645433','a09644','4e6017','43481b'))]
    for ma in greens+spikes+greens2:mtval(ma,'Specular IOR Level',.148)
    proto=[[],[],[]]
    for k in range(3):
        for v in range(4):
            g=Build()
            for i in range([190,208,123][k]):
                j=i//19;h0=u(.104,.39)
                x=(i%19)*.176+u(-.079,.079)
                y=j*.181+u(-.067,.067)
                if k==2:x=u(0,3.31);y=u(0,.738);h0=u(.133,.744)
                a0=3.+u(-.618,.611)
                for l in range(3):
                    a=a0+u(-1.,1.81)
                    dx=cos(a);dy=sin(a)
                    L=u(.13,.291) if k!=2 else u(.141,.481)
                    w=u(.013,.044)
                    h=h0*u(.684,1.236)
                    p=(x-.025*dx,y-.025*dy,-.083);q=(x+.32*L*dx,y+.32*L*dy,h*.652)
                    t=(x+L*dx,y+L*dy,h)
                    mat=pick(greens2 if k==2 else greens)
                    g.poly([p,(q[0]+dy*w,q[1]-dx*w,q[2]),t,(q[0]-dy*w,q[1]+dx*w,q[2])],mat)
                    if l==1 and k<2:
                        h2=u(.016,.046)
                        g.poly([(t[0]-.033, t[1]-.012,h-.012),(t[0]+.02,t[1]+h2,h+.046),(t[0]+.106,t[1]+h2,h+.018),(t[0]+.154,t[1]-.02,h-.063)],pick(spikes if k==0 else greens))
            proto[k].append(g.bake('水稻集群' if k!=2 else '堤岸草束',linkall=False))
    g=Build()
    moss=shade('苔岸','4a5727',.877);silver=shade('河埠电箱','b6c1b5',.571,.274);blue=shade('增氧泵','317e8d',.489,.272)
    raft=shade('聚乙烯浮筒','275a68',.311,.418)
    def patch(k,x,y,z,a,s):
        px,py=xy(x,y)
        if abs(py+2.25)<9.1:return
        instance(pick(proto[k]),'稻穗'if k!=2 else '野生杂草',(px,py,z),None,a,s)
    for x,y,w,d,z,nm,wet in sites:
        if wet:
            for j in range(int(w/3.2)):
                patch(2,x+j*3.2,y-.463,z+.056,rot,(u(.92,1.227),u(.84,2.235),u(.31,.996)))
                patch(2,x+j*3.2,y+d-.045,z+.077,rot,(u(.92,1.227),u(.84,1.564),u(.42,1.023)))
            for j in range(int(d/3.2)):
                patch(2,x-.071,y+j*3.27,z+.057,rot+pi/2,(u(.932,1.197),u(.67,1.12),u(.38,1.024)))
            if u(0,1)<.673:
                px,py=xy(x+w*u(.26,.82),y+d*u(.317,.716))
                if abs(py+2.25)<9.1:continue
                g.box(px,py,z+.294,.397,1.541,.453,blue)
                for sd in [-1,1]:
                    g.box(px+.621*sd,py,z+.087,.31,1.973,.287,raft)
                    g.rod((px,py+.861*sd,z+.321),(px,py+.132*sd,z+.372),.113,silver)
                    for i in range(7):
                        a=i*pi*2/7
                        g.box(px+.21*cos(a),py+.571*sd,z+.35+.22*sin(a),.118,.45,.074,spikes[5],(0,-a,0))
                g.rod((px,py,z+.32),(*xy(x-.247,y+4.64),z+.139),.016,m['iron'])
                for j in range(13):
                    a=pi*.17*j
                    g.rod((px+1.04*cos(a),py+1.22*sin(a),z+.002),(px+1.05*cos(a+.334),py+1.21*sin(a+.334),z+.002),.01,silver,4)
            continue
        if not nm.startswith('水稻')or y<-98 or x>185:continue
        if x+w< -63:continue
        height=u(.413,.873)
        k=1 if int(nm[-1])>=8 else 0
        for i in range(int(w/3.333)):
            for j in range(int(d/1.831)):
                a=x+.117+i*3.322;b0=y+.107+j*1.824
                if a>147 and b0>21:continue
                if b0<-50 and u(0,1)>.117:continue
                if u(0,1)<.042:continue
                chunk=.743+.411*sin(.338*a+.455*b0)+.114*cos(a*.138-b0*.335)
                patch(k,a,b0,z-.035,rot,(1.+u(-.037,.109),1.+u(-.104,.093),height*chunk))
        for j in range(int(w/3.31)):
            patch(2,x+j*3.31,y-.485,z-.19,rot,(u(.93,1.21),u(.62,1.27),u(.54,1.023)))
    g.bake('水塘 · 增氧机、线缆和浮筒')
    for k in range(248):
        x=u(-71.,189.);y=pick([-5.421,1.495,2.26,5.856,6.714,8.44,9.612])+u(-.84,.74)
        instance(pick(proto[2]),'乡道人行带',(x,y,-11.537),None,u(-.488,.488),(u(.922,2.414),u(.86,2.26),u(.681,1.436)))

