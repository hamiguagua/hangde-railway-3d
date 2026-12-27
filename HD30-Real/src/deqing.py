from real import *
from outdoors import woods
from people import pedestrians
from pave import pavers,paths,fence,channel

def mainwall(m):
    split('10  ·  德清站  │  石材与百叶')
    u=rnd.uniform
    slab=scan('白麻石板','e1ddd4','concrete_wall_009',6.,.264,1.145,(.29,.46),.0026)
    rib=band(shade('铝制外遮阳','dfdfd6',.26,.53,.2),.276,.393,1.7,.0009)
    ledge=scan('铝塑板','d5d7d8','concrete_floor_02',5.,.245,1.12,(.27,.36),.0005,.29)
    shadow=shade('板缝','474541')
    beam=shade('雨棚钢梁','3b424a',.36,.49)
    metal=shade('银灰幕墙龙骨','8a959d',.275,.65,.22)
    bronze=band(shade('浅青铜立柱','bb8c59',.264,.67,.3),.22,.355,2.3,.0014)
    grille=shade('夹层','464b53',.362,.46)
    parapet=scan('天窗维护边板','b9c0c0','smooth_concrete_floor',7,.51,1.44,(.25,.43),.0006,.36,.03)
    gold=band(shade('金色穿孔板','c19256',.35,.48),.31,.5,3,.0015)
    glass=[glazing('候车室 Low-E '+str(j),c,.515,.052,'b6cedb',.0046,.72)for j,c in enumerate(['6a7b88','748793','627886','6c7f8a'])]
    ht=13.85;span=33.264;w=span/21
    g=Build()
    g.box(0,17.6,14.31,121,31.3,.582,parapet)
    g.box(0,29.6,7.16,121,.55,14,slab)
    g.box(0,1.52,13.836,121,2.25,1.48,shadow)
    g.box(0,4,13.88,121,4.67,1.41,ledge)
    g.box(0,2.52,13.064,121,4.86,.09,metal)
    g.box(0,.143,14.562,121,.38,.124,rib)
    for j in range(80):
        for k in range(2):g.box((j-39.5)*1.5125,.246,13.46+.727*k,1.496,.342,.711,slab)
    for sd in [-1,1]:
        # side stairwells and ticket offices
        x=sd*46.885
        g.box(sd*60.22,15.,7.1,.62,30.,14.2,ledge)
        g.box(sd*41.53,4.76,3.1,16.28,11.44,5.73,shadow)
        for a in range(11):
            for b0 in range(7):
                x0=sd*(span+.75+a*1.485)
                g.box(x0,-.976,.643+b0*.809,1.466,.138,.795,slab)
                if a==0:g.box(sd*(span+.066),.254,.643+b0*.809,.131,2.46,.795,slab)
        g.box(x,.65,9.31,27.21,1.4,7.6,grille)
        for k in range(6):
            z=6.35+k*1.227
            for j in range(18):
                g.box(sd*(span+.757+j*1.513),-.363,z,1.501,.684,1.042,slab)
                g.box(sd*(span+.757+j*1.513),-.613,z-.471,1.504,.754,.079,rib)
            g.box(x,-.191,z-.59,27.21,.31,.128,shadow)
            g.box(sd*60.398,14.287,z,.44,29.999,1.037,slab)
            g.box(sd*60.511,14.287,z-.475,.48,30.,.093,rib)
        g.box(sd*55.053,-1.218,5.01,11.61,5.74,.42,beam)
        for j in range(12):
            g.box(sd*(49.8+j*.955),-1.,4.934,.081,6.46,.253,metal)
        for j in [50.01,55,60.1]:g.rod((sd*j,-3.544,.255),(sd*j,-3.544,4.966),.101,bronze,12)
        for j in range(8):
            x0=sd*(49.605+1.317*j)
            g.box(x0,1.6,2.979,.101,.231,5.476,metal)
            g.quad((x0,1.59,.31),(x0+sd*1.316,1.59,.31),(x0+sd*1.316,1.59,5.68),(x0,1.59,5.68),glass[j%4])
    g.bake('两端实墙  ·  分格、挑檐及侧厅')
    split('11  ·  玻璃幕墙与进站通道')
    g=Build()
    for j in range(-21,22):
        x=w*j
        g.box(x,1.224,6.685,.095 if j%5 else .193,.212,12.714,beam)
        g.box(x,1.121,6.687,.052,.108,12.71,metal)
        if j==21:continue
        for k0,k1 in [(.324,3.26),(3.26,4.76),(4.76,7.62),(7.62,10.286),(10.286,13.074)]:
            x1=x+w;y=1.171+u(-.009,.009)
            g.quad((x,y,k0),(x1,y,k0),(x1,y+u(-.01,.01),k1),(x,y,k1),rnd.choice(glass))
    for z in [3.24,4.76,7.61,10.29,13.07]:g.box(0,1.204,z,2*span,.188,.098,metal)
    for k in range(7):
        z=5.69+k*1.13
        g.box(0,.926,z,2*span,.244,.39,metal)
        g.box(0,.757,z-.176,2*span,.31,.052,rib)
        for j in range(41):g.box((j-20)*w,.626,z,.032,.074,.369,beam)
    for sd in (-1,1):
        for j in range(11):g.box(sd*(3.676+2.36*j),.801,1.53,2.304,.056,.071,slab)
    # Glass doors and low entrance surround
    for x in [-14.32,-7.162,0.,7.162,14.32]:
        for sd in [-1,1]:
            g.box(x+sd*1.463,.557,1.86,.121,.841,3.12,metal)
            g.box(x+sd*.687,.186,1.012,.056,.078,1.325,metal)
            g.box(x+sd*.691,.144,1.354,1.376,.071,.111,rib)
        g.box(x,.45,3.104,3.12,1.08,.287,beam)
    for x in [-18.104,18.104]:
        g.box(x,.096,2.596,2.613,2.,4.69,slab)
        g.box(x,-.918,.519,2.63,.18,.399,parapet)
    g.box(0,.032,4.698,38.822,2.174,1.213,slab)
    for j in range(-11,12):g.box(j*1.693,-1.074,4.689,.011,.041,1.12,shadow)
    g.box(0,-1.182,4.953,14.901,.484,1.385,beam)
    g.bake('蓝灰玻璃立面  ·  五组门及不锈钢收口')
    lettering=emit('导光字','fffbe8',3.84)
    sign('进  站  口',(0,-1.434,5.094),3.352,.581,lettering)
    sign('E N T R A N C E',(0,-1.439,4.577),2.605,.157,lettering,'arialbd.ttf')
    for sd,tx,en in [(-1,'售  票  厅','TICKETS'),(1,'出  站  口','EXIT')]:
        x=sd*54.941
        sign(tx,(x,-4.241,5.477),4.88,.765,m['back'],th=.159)
        sign(en,(x,-4.246,4.924),2.34,.22,lettering,'arialbd.ttf',th=.044)
    # The new front canopy has eight independent stone shoes with bronze fascia and sixteen rafter lines.
    split('12  ·  站前雨棚与青铜包柱')
    g=Build()
    roof=material('透光板','c4cdcf',.295,.173,.21,em=.155)
    lum=emit('雨棚下灯','fff0c8',5.04)
    g.box(0,-5.886,10.304,51.14,13.721,.287,roof)
    for y in [.202,-8.231,-11.986]:
        g.box(0,y,9.85,51.21,.536,.78,beam)
        for z in [9.447,10.232]:g.box(0,y,z,51.455,.709,.107,metal)
    g.box(0,-12.493,10.681,51.688,.386,.978,metal)
    for j in range(31):
        g.box((j-15)*1.66,-12.731,10.704,1.633,.141,.83,grille)
        g.box((j-15)*1.66,-12.818,10.982,1.649,.138,.14,bronze)
    for j in range(16):
        x=(j-7.5)*3.29
        g.box(x,-5.671,9.614,.422,13.971,.947,beam)
        g.box(x,-5.676,9.138,.588,14.,.058,grille)
        for j1 in range(2):
            y=-3.115-j1*6.63
            g.box(x,y,9.094,.196,2.243,.052,lum)
            g.box(x+.258,y,9.169,.068,6,.074,bronze)
    for j in range(8):
        x=(j-3.5)*6.58
        g.box(x,-8.408,.669,1.653,1.442,.722,parapet)
        g.box(x,-8.408,1.032,1.524,1.349,.102,metal)
        g.box(x,-8.408,5.22,.842,.975,8.28,bronze)
        g.box(x,-8.408,9.271,1.044,1.146,.285,grille)
        for sd in [-1,1]:
            g.box(x+sd*.401,-8.408,5.232,.036,1.021,8.287,metal)
            g.box(x+sd*.294,-8.9,5.173,.084,.031,8.104,grille)
        g.box(x,-8.921,5.048,.185,.05,7.961,bronze)
        g.box(x,-9.006,1.193,.46,.116,.091,lum)
    for j in range(8):
        x=(j-3.5)*6.58
        light('柱脚洗亮',(x,-9.228,1.24),71,'ffd181',.267,(x,-8.781,4.612),.317)
    g.bake('青铜立柱  ·  挑梁与天窗')
    split('13  ·  北侧山墙、斜肋采光顶与站名')
    g=Build()
    for n0 in range(17):
        x=(n0-8)*4.621
        p0=(x,.897,14.208);p1=(x,8.37,17.958)
        g.beam(p0,p1,.239,.566,metal)
        g.beam((x,1.,14.48),(x,8.46,18.185),.335,.139,rib)
        g.box(x,8.61,16.241,.316,.516,3.627,beam)
        if n0==16:break
        for k in range(7):
            a=x+k*.66
            g.quad((a,1.285,14.351),(a+.658,1.285,14.351),(a+.658,8.198,17.095),(a,8.198,17.095),gold if n0%4<2 else rib)
            g.beam((a,1.285,14.351),(a,8.198,17.095),.064,.113,parapet)
        for k in range(5):
            a=x+k*.924
            g.box(a+.447,8.567,17.24,.894,.138,2.195,parapet)
            g.box(a,8.448,17.19,.054,.24,2.218,grille)
    g.box(0,8.486,17.501,77.148,.263,1.526,parapet)
    g.box(0,8.499,18.331,77.232,.691,.163,rib)
    g.box(0,16.966,17.66,76.934,16.645,.496,metal)
    for sd in [-1,1]:
        for i in range(2):
            x=sd*(37.612+i*1.17)
            g.beam((x,.63,14.08),(x-sd*.643,8.426,17.871),.283,.467,metal)
        g.quad((sd*36.96,.76,14.2),(sd*39.741,.76,14.2),(sd*38.72,8.412,18.01),(sd*36.778,8.412,18.01),parapet)
        g.quad((sd*39.741,.76,14.2),(sd*39.741,10.22,14.2),(sd*38.72,9.67,17.93),(sd*38.72,8.412,17.93),parapet)
    red=material('搪瓷字背','ae220e',.294,.28,.12,em=.456)
    face=emit('红色站名字面','ff210a',3.12)
    for j,c in enumerate('德清站'):
        x=(j-1)*9.622
        for t in [-1,1]:
            g.box(x+t*1.028,3.35,15.973,.075,.25,3.224,beam)
            g.beam((x+t*.982,3.35,17.17),(x+t*.982,6.62,15.48),.092,.093,beam)
        for z in [15.86,17.267]:g.box(x,3.206,z,3.44,.117,.068,beam)
        sign(c,(x,2.965,16.857),3.707,3.244,red,'SIMLI.TTF',th=.428)
        sign(c,(x,2.725,16.857),3.636,3.209,face,'SIMLI.TTF',th=.077)
        light('站名反照',(x,3.262,16.866),249,'ff2410',2.654,(x,5.,15.82),1.)
    g.bake('金色条板与明架钢肋')
    return slab,beam,parapet,bronze,glass[0],lum

def inside(m,slab,beam,parapet,bronze,glass,lum):
    split('15  ·  候车厅  │  进深与照明')
    g=Build()
    u=rnd.uniform
    frost=emit('高侧窗','ffdeb2',1.486)
    office=emit('出站侧天光','d8edff',1.357)
    orange=emit('导视橙','ff933e',3.)
    board=emit('进站车次显示屏','376aa7',1.34)
    g.box(0,11.4,12.7,117,26,.28,slab)
    g.box(0,12.86,.166,122,35,.33,parapet)
    g.box(0,26.64,6.,111,.36,11.,frost)
    for j in range(23):
        x=(j-11)*4.776
        for k in range(3):
            y=6.76+k*7.743
            g.rod((x,y,.348),(x,y,12.695),.274,slab,12)
            g.box(x+1.961,y,12.288,3.399,.36,.124,lum)
        for y in [3.584,11.562,18.]:
            g.box(x,y,8.11,3.98,.156,.128,frost)
            for sd in [-1,1]:g.rod((x+sd*1.011,y,8.118),(x+sd*1.011,y,12.372),.024,beam)
        g.box(x,24.831,5.161,.381,.62,9.9,beam)
        g.box(x,19.235,1.97,3.69,.211,3.94,bronze)
        g.box(x,18.92,4.394,3.721,.183,.664,office if j%4 else frost)
        g.box(x-2.,13.,5.078,3.568,.16,2.126,beam)
        g.box(x-2.,12.908,5.092,3.38,.034,1.91,board)
        for k in range(6):g.box(x-2.,12.864,4.421+k*.261,3.246,.041,.077,orange if k in [2,5] else lum)
    for x in range(-32,33,2):
        g.box(x,7.185,.939,.418,1.743,1.04,m['steel'])
        g.box(x,6.684,1.473,.36,.26,.081,m['display'])
        g.box(x,7.105,1.042,1.176,.106,.615,glass)
    for j in [-55,-28,-16,0,16,28,55]:
        light('候车室内',(j,7.958,9.61),1391 if abs(j)<33 else 1163,'ffdeb4',11,(j,3.876,2.2),5.7)
    for j in [-19.74,-13.16,-6.58,0,6.58,13.16,19.74]:
        light('雨棚筒灯',(j,-6.57,9.),636,'ffcf94',2.741,(j,-7.816,.42),3.4)
    for j in range(-27,28,3):
        g.box(j,-1.121,3.945,2.611,.452,.113,lum)
    for j in [-24,-15,-5,5,15,24]:
        light('檐下',(j,-1.506,3.864),178,'ffedc9',4.,(j,-1.846,.14),.395)
    g.bake('候车厅  ·  高窗、内柱与闸机')

def square(m,slab,beam,parapet,bronze,glass,lum):
    split('21  ·  站前广场与落客区')
    g=Build();u=rnd.uniform
    tile=pavers('浅灰花岗岩  ·  雨后','b3b3b1','concrete_floor_02',(1.242,.731),1.,.492,1.535)
    band=pavers('机刨石嵌边','5d6162','concrete_floor_worn_02',(.632,.632),.879,.47,1.415)
    paths(g,0,tile,band,10.04,.477,(218,97),-61.7)
    detail=opt('life','')=='take2'
    if detail:
        # Stone arcs in the forecourt approach the central entrance from either side.
        inset=pavers('浅褐色弧形嵌带','a8947d','concrete_floor_worn_02',(.526,.592),.954,.28,1.631)
        for k in (-1,1):
            def arc(t):
                p=V((k*(.2615+22.61*t**1.92),-56.6+41.24*(1.-(1.-t)**1.36),.006))
                n=V((41.24*1.36*(1.-t)**.36,-k*22.61*1.92*t**.92,.0)).normalized()
                return p,n
            for j in range(104):
                p,n=arc(j/104);q,r=arc((j+.981)/104)
                g.quad(p-.261*n,p+.261*n,q+.261*r,q-.261*r,inset)
        darksign=material('广告板  │  深蓝','1c3b57',.451,.103,em=.16)
        papersign=material('广告板  │  象牙白','e1e2dd',.61,.02,em=.096)
        mintsign=material('广告板  │  水青','388192',.52,.123,em=.159)
        wavesign=material('广告板  │  靛蓝','527485',.528,.088,em=.156)
        chinese=['文明出行','安全乘车','请勿翻越','有序进站','平安回家']
    g.box(0,-4.534,.123,148,18.375,.408,tile)
    for k in range(3):
        g.box(0,-13.48-.458*k,.295-.115*k,126,.621,.112,parapet)
        g.box(0,-13.732-.458*k,.334-.115*k,126,.081,.038,band)
    channel(g,0,-15.421,100,0,m['rail'],m['seal'])
    for x in [-54,-13,13,54]:
        if detail:
            # Model the ramp as a wedge. The upper landing meets the first riser
            # and the nose is flush with the forecourt, including the side reveals.
            lo=-17.326;hi=-13.73;top=.355
            wide=1.723
            g.quad((x-wide,lo,.002),(x+wide,lo,.002),(x+wide,hi,top),(x-wide,hi,top),slab)
            for i in (-1,1):
                at=x+i*wide
                g.poly([(at,lo,.002),(at,hi,.002),(at,hi,top)],slab)
                g.beam((at,lo,.024),(at,hi,top+.031),.081,.059,parapet)
                g.beam((at,hi,top+.031),(at,-12.883,top+.018),.081,.059,parapet)
                a=at-.038*i
                for j in range(4):
                    r=.031+.306*j
                    g.rod((a,lerp(lo,hi,r),lerp(.002,top,r)),(a,lerp(lo,hi,r),.854+lerp(.002,top,r)),.021,beam,10)
                for z in [.542,.847]:
                    g.rod((a,lo,z),(a,hi,top+z),.023,m['hub'],12)
            for j in range(27):
                r=(j+.42)/27;z=lerp(.002,top,r);y=lerp(lo,hi,r)
                g.box(x,y,z+.001,3.28,.018,.011,band)
        else:g.box(x,-15.186,.12,3.3,3.5,.123,parapet,(-.089,0,0))
    for j in [-1,1]:
        x=-46.1 if j<0 else 7.
        fence(g,x,-11.946,39.1,.353,slab,beam,1.132)
        for a in [5.1,9.,16.5,27,35]:
            g.box(x+a,-12.087,.927,3.08,.053,.712,m['board'] if a!=9 else m['display'])
            if detail:
                ix=[5.1,9.,16.5,27,35].index(a)
                if j==-1:ix=(6-ix)%5
                bg=darksign if ix in [0,2]else papersign
                fg=papersign if ix in [0,2]else darksign
                g.box(x+a,-12.126,.935,3.076,.022,.721,bg)
                for i in range(24):
                    def pt3(t):
                        return x+a+3.068*(t-.5),-12.147,.605+.11*(1.-t)+.038*sin(6.9*t+.672*ix)
                    hh=pt3(i/24);tt=pt3((i+1)/24)
                    g.quad((hh[0],hh[1],.583),(tt[0],tt[1],.583),tt,hh,wavesign if ix in (2,3)else mintsign)
                g.box(x+a,-12.153,1.247,2.97,.01,.022,fg)
                sign(chinese[ix],(x+a,-12.151,.972),1.762,.321,fg,th=.012)
                for k0 in [-1,1]:
                    for t0 in [1.18,.654]:g.rod((x+a+1.489*k0,-12.16,t0),(x+a+1.489*k0,-12.18,t0),.017,m['hub'],8)
            else:
                for i in range(3):g.box(x+a,-12.132,.862+i*.124,1.992,.014,.042,slab)
        for xx in [3.,4.8,6.3,16,21,26,31,36,41,46,51]:
            g.rod((j*xx,-13.574,.325),(j*xx,-13.574,.898),.294,band,16,.398)
            g.rod((j*xx,-13.574,.813),(j*xx,-13.574,.866),.4,parapet,16)
    for x in [k*2.35 for k in range(-31,32)if abs(k)not in [0,1,2,3,12,13]]:
        g.rod((x,-19.12,.007),(x,-19.12,.773),.075,m['steel'],12)
        g.rod((x,-19.12,.625),(x,-19.12,.72),.078,m['red'],12)
    for k in [-1,1]:
        x=37*k
        g.box(x,-23.866,1.884,.93,.167,3.761,beam)
        g.box(x,-23.956,3.23,.84,.045,.818,m['board'])
        g.box(x,-23.977,2.375,.74,.044,.595,slab)
        sign('P',(x,-24.009,3.226),.476,.543,m['lit'],'arialbd.ttf')
    g.bake('雨后广场  ·  嵌边铺装与站前栏杆')
    split('23  ·  广场景观与路灯')
    lamps=emit('广场高杆灯','fff0cc',14)
    g=Build()
    for sd in [-1,1]:
        for j in range(3):
            x=sd*(41.-4.2*j);y=-18-20*j
            g.rod((x,y,0.),(x,y,11.421),.109,beam,12,.071)
            g.box(x,y,.481,.473,.473,.953,parapet)
            for zz in [.76,1.2,1.324,9.812,10.781,11.194]:
                g.rod((x,y,zz),(x,y,zz+.09),.139,bronze,10)
            for k in [-1,1]:
                g.beam((x,y,10.72),(x+k*1.542,y,11.289),.092,.092,beam)
                g.box(x+k*1.633,y,11.271,.971,.48,.131,beam)
                g.box(x+k*1.633,y,11.197,.815,.426,.066,lamps)
            light('路灯',(x,y,10.88),433,'ffe8ca',2.26,(x,y,0),1.35)
        for j in range(3):
            x=sd*(27.3+j*1.025);y=-32-20.08*j
            g.box(x,y,.31,16.4,4.21,.612,parapet)
            g.box(x,y,.584,16.694,4.336,.176,band)
            g.box(x,y,.691,15.5,3.691,.052,m['brown'])
            g.box(x,y-2.181,.42,15.99,.03,.043,lum)
            for u1 in [-4.,0.,4.]:
                g.box(x+u1,y-2.482,.401,3.562,.598,.123,bronze)
    g.bake('路灯  ·  种植池与座椅')
    tree=woods('718cae',1182,.23)
    for sd in [-1,1]:
        for j in range(3):
            x=sd*(27.3+j*1.025);y=-32-20.08*j
            for a in [-5.6,0.,5.6]:
                tree(x+a,y,.659,u(5.73,8.87),.951,True)
            for t in range(38):tree(x+u(-7,7),y+u(-1.25,1.25),.564,u(.71,1.456),1.14)
        for i in range(33):tree(sd*u(61,84),u(-65,12),0,u(7.36,12.27),1.)
    for i in range(42):tree(u(-118,118),u(-140,-105),0,u(3.6,9.3),1.25)
    # The ridge directly behind the station and a more distant, lower chain.
    split('24  ·  远山、树林和接触网')
    g=Build()
    back=fogmat(shade('山林','304333',.934),'809bd2',1021,.26)
    g.box(0,85,-.87,711,285,1.05,back)
    for k in [0,1]:
        prev=None
        for i in range(181):
            x=(i-90)*2.
            y=96+k*159+1.5*sin(i*.523)
            h=10+28*exp(-.00123*(x+27)**2)+sin(i*.224)*2.+.938*cos(i*.82)+1.871*cos(i*.187)+k*(18+11*sin(i*.059))
            h+=u(-.25,.69)
            if detail:
                # Lower the far skyline behind the metal roof, keeping the wooded crest in the station reference.
                h-=8.43 if k else 1.926*exp(-.00133*(x+27)**2)
            if prev:g.join(prev,[(x,y,-1),(x,y,h)],back,False)
            prev=[(x,y,-1),(x,y,h)]
            if not k:
                tree(x,y-1,h-4.,u(4.3,7.683),.84)
                tree(x,y-6,h-8.,u(5.,9.42),.94)
                if -100<x<83:
                    for j1 in range(3):tree(x+u(-1.33,1.33),y-12-j1*6.1,h-13.-5*j1,u(6.,11.234),1.11)
    for j in range(18):
        x=(j-9)*15.95
        g.box(x,43.,5.664,.266,.403,11.586,beam)
        g.box(x,44.845,9.46,.095,5.673,.112,beam)
        g.rod((x-8,45.88,9.04),(x+8,45.88,9.04),.016,beam)
    g.box(0,47.324,7.746,297,16.168,.541,parapet)
    g.bake('站后山脊与远处站台')
    groups=[(-4.343,-21.643,1,2),(3.75,-24.317,1,1),(-11.47,-6.78,-1,2),
            (-26.84,-17.877,-1.568,2),(-16.1,-25.183,1.708,2),(15.,-19.921,.371,1),
            (12.7,-31.274,-1.621,2),(17.56,-9.9,-.249,1),(-4.85,-10.849,.188,1),
            (-6.294,-34.192,-.136,1),(27.92,-22.71,-1,1),(1.217,-8.841,.1,2)]
    if detail:
        groups[2]=(-12.74,-6.582,-1,2)
        groups[3]=(-26.84,-16.347,-1.568,2)
        groups[5]=(14.81,-25.16,.639,1)
        groups[7]=(18.42,-9.93,-.062,1)
        groups[-1]=(.413,-8.246,.126,2)
    pedestrians(m,[a for a in groups if a[1]<-15],cases=True)
    pedestrians(m,[a for a in groups if a[1]>=-15],floor=.339,cases=True)

def build(m):
    sky('industrial_sunset_02_puresky',-84,.414,.497,.031,'b3caff',1.026)
    parts=mainwall(m)
    inside(m,*parts)
    square(m,*parts)
    camera(lambda t:((-21.86+12.743*t,-93.235+14.48*t,7.683+2.57*t),(1.11-1.086*t,1.58,7.832),29.837+.27*t),fstop=5.9,shutter=.48)

