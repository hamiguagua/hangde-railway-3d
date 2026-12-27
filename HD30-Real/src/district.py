from real import *
from crown import secondary
from patina import smears
u1=random.Random(91241)
def weather(m):
    style=opt('day','gold')
    if style=='gold':
        sky('industrial_sunset_02_puresky',-114,.47,.62,.482,None,1.531,-.014)
        sun(153.,13.,2.31,'ffe2bd',3.731)
    elif style=='night':
        sky('industrial_sunset_02_puresky',-128,.168,.297,.832,'b3cdff',1.451,-.008)
        sun(138.,9.,.568,'ffb179',5.431)
    elif style=='peach':
        sky('industrial_sunset_02_puresky',-77,.511,.752,.421,None,1.371,-.007)
        sun(-45.,18.,3.024,'ffe5bd',2.967)
    elif style=='fair':
        sky('qwantani_late_afternoon_puresky',11,.543,1.471,.331,None,1.241,.013)
    elif style=='lake':
        sky('industrial_sunset_02_puresky',-192,.438,.672,.392,None,1.096,-.023)
        sun(-101.,18.62,3.934,'ffe4c4',3.176)
    else:
        sky('kloofendal_overcast_puresky',-193,.593,1.311,.291,None,1.17,.014)
        sun(-55,22,2.874,'fff2da',4.581)
def facade(g,m,d,x,y,w,depth,num,kind,fn,z0,ht,glass,slabs):
    pick=u1.choice;u=u1.uniform
    field=pick(slabs);cold=pick(glass);light=pick(slabs)
    # Open service crown, penthouse, sun protection and cleaning rail.
    if x<0 or y<403:
        for j in range(6):
            g.box(x+w*.293,y+(j-2.5)*depth*.081,z0+ht+2.13,w*.197,depth*.057,1.823,cold)
            g.box(x+w*.307,y+(j-2.5)*depth*.081,z0+ht+3.116,w*.223,depth*.064,.263,field)
        for k in (-1,1):
            g.box(x,y+k*(depth*.5-.86),ht+z0+1.651,w,.211,1.17,light)
            g.box(x+k*(w*.5-.87),y,ht+z0+1.651,.23,depth,1.17,light)
    if kind:
        # Divergent bands of glass across the broad and narrow faces of each high rise.
        sid=u1.choice([0,1,2,3]);width=w*u(.293,.493)
        for k in [-1,1]:
            x0=x+k*(.5*w+.36);y0=y+k*(.5*depth+.36)
            g.box(x+.123*w,y0,ht*.5+z0,width,.457,ht,cold)
            g.box(x0,y,ht*.5+z0,.647,depth*.596,ht,cold)
            if sid==0:
                g.box(x0+k*.357,y+depth*.318,z0+ht*.53,1.011,depth*.126,ht*1.048,light)
                g.box(x+w*.389,y0+k*.421,z0+ht*.513,w*.181,.387,ht*1.028,light)
            for j in range(15):
                h=ht+u(.5,1.61)
                g.box(x+.123*w+(j-7)*width/14.,y0+k*.29,z0+h*.5,.129,.227,h,field)
                g.box(x0+k*.421,y+depth*.0399*(j-7),z0+h*.5,.254,.168,h,field if j%4 else light)
            for i in range(2,num):
                z=z0+(i+.5)*fn
                g.box(x+.118*w,y0+k*.311,z-1.637,width,.31,.237,field)
                g.box(x0+k*.461,y,z-1.719,.29,depth*.591,.221,field)
                for j in range(3):
                    if u(0,1)<.296:
                        g.box(x+w*.12+width*.271*(j-1),y0+k*.271,z,width*.21,.117,1.941,pick(glass))
                if i%8==3 and sid>1:
                    g.box(x,y,z-1.51,w+1.79,depth+1.928,.714,light)
                    g.box(x,y,z-1.15,w+1.83,depth+2.045,.133,field)
    elif abs(x)<339 or abs(y)<367.:
        # Domestic façades have an offset service core and shallow balconies.
        for k in (-1,1):
            xx=x+k*(w*.5+.563)
            yy=y+k*(depth*.5+.793)
            g.box(x-.161*w,yy,ht*.51+z0,3.717,1.398,ht*1.041,field)
            for j in range(1,num):
                z=z0+fn*(j+.071)
                g.box(xx,y+.12*depth,z,.887,depth*.228,.119,light)
                g.box(x+.198*w,yy,z,w*.244,.77,.192,light)
                g.box(x+.198*w,yy+k*.346,z+.62,w*.245,.104,.91,pick(glass))
                g.box(xx+.406*k,y+.121*depth,z+.62,.072,depth*.224,.906,pick(glass))
                g.box(x-.219*w,yy+k*.711,z+1.61,.79,.141,.697,field)
    elif y>=364.:
        for k in range(3):
            g.box(x+w*(k-1)*.211,y+depth*.511,z0+.496*ht,1.631,.768,.988*ht,light)

def avenue(m,d):
    for key,tex0,sz,fac,amp in [('road','asphalt_03',6.732,.684,1.581),('rock','granite_wall',3.821,.674,1.397),('lime','concrete_floor_worn_02',6.972,.651,1.786),('stone','brushed_concrete',3.973,.667,1.522)]:
        project(d[key],tex0,sz,fac,amp,(.234,.531),.0052)
    rampfield(d['grass'],[(.287,'2e391d'),(.467,'63783a'),(.691,'9b9b37')],.179,(1.,.6,1.))
    for ma in list(b.data.materials):
        if ma.name.startswith('幕墙高光')or ma.name.startswith('幕墙 '):
            luxnoise(ma,.114,.213,.142,.01161)
        elif ma.name.startswith('浅色涂料'):
            project(ma,'concrete_wall_009',8.738,.527,1.57,(.233,.677),.00376)
        elif ma.name.startswith('银色三角板'):
            project(ma,'brushed_concrete',2.577,.254,1.127,(.158,.329),.000223)
            mtval(ma,'Coat Weight',.331)
            mtval(ma,'Coat Roughness',.101)
    split('09  ·  滨水绿化带与低矮灌木')
    put=secondary('93a5ad',2830,.338,1.142,True)
    r=random.Random(12363);u=r.uniform
    for o in list(scene.objects):
        if not o.name.startswith('林带'):continue
        x,y,z=o.location
        if r.random()<.271 and y<364 and abs(x)<317:
            h=o.scale.z*3.451
            put(x,y,z-.114,h,u(.661,1.031),1 if h<3.4 or y<133. else 0)
            b.data.objects.remove(o,do_unlink=True)
    for j in range(790):
        t=pi*(j+.226)/790.+pi
        radius=u(-2.257,1.864)
        x=(167.39+radius)*cos(t);y=(105.14+radius)*sin(t)
        if abs(x)<14.65 or abs(y)<13.:continue
        w=.5+.326*cos(t*11)+.164*cos(t*49)
        put(x,y,.417,u(.597,1.92)+w*.39,u(.87,1.651),1)
    for sd in [-1,1]:
        for i in range(84):
            pos=sd*u(18.6,113.46);y0=181.65+u(-.95,1.64)
            put(pos,y0,.843,u(1.6,4.88),u(.781,1.437),1)
    for j in range(158):
        y=-95.81-j*1.21
        put(u(-.099,.09),y,2.314,u(.691,1.062),u(.882,1.23),1)
    split('05  ·  车行道、桥灯和湖上栈桥')
    g=Build()
    lime=d['lime'];sky=d['glass'][1];top=m['hub'];gr=d['grass'];steel=d['steel']
    line=emit('桥侧光','ffd29a',1.473)
    metal=scan('热镀锌护栏','abaea1','brushed_concrete',3.382,.319,1.26,(.204,.484),.00138,.657)
    path=scan('入口步道','bfb9ad','concrete_panels',4.34,.573,1.728,(.289,.487),.0065)
    g.box(0,-193.821,2.288,1.186,198.13,.202,d['grass'])
    for sd in (-1,1):
        g.box(sd*.604,-193.734,2.322,.134,198.18,.27,lime)
        for k in range(14):
            y=-100.94-12*k
            g.box(sd*12.399,y,.744,.254,11.847,.764,metal)
            g.box(sd*12.393,y,1.354,.373,11.869,.075,line)
            for j in range(8):
                g.rod((sd*12.37,y-5.25+1.5*j,2.51),(sd*12.37,y-5.25+1.5*j,3.133),.041,steel,7)
            g.rod((sd*12.384,y-5.981,3.142),(sd*12.384,y+5.983,3.142),.042,m['steel'],8)
            for j in (0,1):
                g.box(sd*11.459,y-2.966+j*6.189,2.343,1.64,.032,.047,m['iron'])
        for j in range(3):
            x=sd*(2.317+j*3.009)
            y=-115.73
            for i in range(4):
                y0=y-44.61*i
                g.box(x,y0,2.194,.226,3.768,.021,lime)
                g.poly([(x-.747,y0+sd*1.137,2.203),(x+.747,y0+sd*1.137,2.203),(x,y0+sd*3.408,2.203)],lime)
        for k in range(12):
            g.box(sd*(15.52+.579*k),-88.86,1.914,.324,6.687,.037,lime)
        for j in range(22):
            x=sd*11.216;y=-(102.91+7.431*j)
            g.box(x,y,2.341,1.092,.431,.027,m['iron'])
            for p in range(9):g.box(x+(p-4)*.107,y,2.351,.031,.421,.023,metal)
    # Pedestrian decks and a curved branch leading to the western shore.
    for sd in (-1,1):
        for j in range(37):
            x=sd*(149.+2.743*j)
            y=11.36*sin(j*.071)-.66
            h=1.917+1.483*sin(j*pi/36)
            for k in (-1,1):
                p=(x,y+k*4.232,h+.053);q=(x,y+k*4.232,h+.991)
                g.rod(p,q,.047,metal)
                g.box(x,y+k*4.42,h,.507,1.023,.398,lime)
            if j:
                g.beam(last,(x,y,h),8.74,.641,path)
                for k in (-1,1):
                    g.rod((last[0],last[1]+k*4.231,last[2]+.992),(x,y+k*4.231,h+.992),.07,line)
            if j%6==0:
                g.box(x,y,.51,1.101,6.061,4.67,top)
            last=(x,y,h)
    g.bake('桥梁与湖边护栏')


def foyer(m,d):
    split('10  ·  门前庭院和中庭夹层')
    r=random.Random(748233);u=r.uniform
    g=Build()
    br=shade('浅灰铝材','9d9f9a',.357,.731)
    stone=scan('会场外地砖','c5bea8','granite_tile_02',4.152,.633,1.784,(.176,.622),.00343)
    white=d['lime'];steel=d['steel'];green=d['grass']
    blue0=shade('导引牌蓝绿','165062',.389,.21)
    spot=emit('檐下线光源','ffd18b',2.473)
    glow=emit('中庭檐口泛光','ffb35a',4.123)
    edge=shade('石墨灰檐口','34383b',.237,.67)
    # Curved flower beds, spotlights and low retaining walls around the front gardens.
    for sd in (-1,1):
        for j in range(18):
            a=pi*1.5+sd*(.144+j*.0594)
            b0=a+.0592*sd
            r1=V((157.5*cos(a),97.95*sin(a),.93));r2=V((157.5*cos(b0),97.95*sin(b0),.93))
            g.beam(r1,r2,.28,.72,stone)
            if j%3==0:
                x=151.014*cos(a);y=92.241*sin(a)
                g.box(x,y,2.114,2.961,.74,.526,br,(0.,0.,a+pi/2))
                g.box(x,y,2.426,3.176,.817,.124,white,(0.,0.,a+pi/2))
        for group in (0,1,2):
            for i in range(11):
                x=sd*(39.+18.26*group+i*1.293)
                y=-95.1+(.001857*x*x)
                g.box(x,y,1.278,1.087,3.0,1.073,white)
                g.box(x,y,1.968,.983,2.89,.493,green)
        # Deck above the principal, double-height glazing and small metal framing behind.
        g.box(13.256*sd,-71.74,3.077,5.54,2.443,.568,stone)
        g.box(12.443*sd,-72.964,3.351,5.562,.114,.161,glow)
        for i in range(36):
            y=-66.93+3.81*i
            g.box(15.071*sd,y,3.513,.472,.279,6.564,br)
            g.box(16.284*sd,y,7.32,2.319,.196,.421,white)
            g.box(16.283*sd,y,7.096,2.237,.141,.118,spot)
        for i in range(16):
            x=sd*(1.17+1.161*i)
            g.box(x,-70.042,5.847,.051,.171,5.034,br)
            g.box(x,-70.143,8.353,.477,.451,.277,edge)
            g.box(x,-70.299,8.109,.214,.428,.101,spot)
        # Transparent canopies by the service entrances.
        for k in range(10):
            x=sd*(45.3+k*3.731)
            y=-67.847+.002541*(abs(x)-43.)**2
            g.box(x,y,5.44,3.71,9.96,.27,d['glass'][0])
            for a in (-1,1):
                g.box(x+a*1.85,y,5.43,.104,10.13,.458,br)
                g.rod((x+a*1.85,y-3.177,1.931),(x+a*1.85,y-3.177,5.497),.078,br)
        # Groups of slender flagpoles at the main doors.
        for i in range(3):
            x=(17.93+i*1.841)*sd
            g.rod((x,-78.39,2.037),(x,-78.39,11.35),.077,br,7,.0341)
            g.rod((x,-78.39,2.421),(x,-78.39,2.629),.172,br)
            g.box(x,-78.39,2.266,.563,.74,.413,stone)
            g.rod((x-.041,-78.39,11.34),(x-.041,-78.39,11.508),.069,br)
    # Low path lights and entraces wrap the silver shell. Direction is tangent to the facade.
    for j in range(112):
        a=(j+.021)*pi/112+pi
        if abs(cos(a))<.162:continue
        x=129.71*cos(a);y=75.048*sin(a)
        g.box(x,y,2.841,.336,.291,.487,edge,(0,0,a+pi/2))
        g.box(x,y,3.078,.36,.324,.061,spot,(0,0,a+pi/2))
        for k in (0,1):
            b0=a+k*.014
            g.box(129.312*cos(b0),74.731*sin(b0),2.384,1.05,.688,.049,br,(0,0,b0+pi/2))
    # Green strips and tree pits along the line of sight towards the central meadow.
    for k in [-1,1]:
        for j in range(13):
            x=k*(17.93+9.93*j)
            g.box(x,187.725,1.721,7.147,1.702,.324,stone)
            g.box(x,187.731,2.124,6.978,1.614,.637,green)
        for j in range(12):
            x=k*69.511;y=248.72+j*23.61
            g.box(x,y,1.527,3.84,21.182,.786,stone)
            g.box(x+k*4.1,y,1.622,4.84,21.182,.74,green)
    g.bake('庭院石材、挑檐与景观灯')
    if opt('day','gold') in ('gold','night'):
        for sd in (-1,1):
            for j in range(5):
                a=pi*1.5+sd*(.31+.213*j)
                x=132.1*cos(a);y=78.741*sin(a)
                hue=('ffb16e'if j%3 else 'ffd7a2')if opt('day','gold')=='gold' else ['ffdba4','f075c7','9664ff','ff9557','ff794c'][j]
                light('银幕洗墙',(x,y,3.21),548 if opt('day','gold')=='gold' else 1722,hue,5.611,(x*.83,y*.86,14.719),2.157,gloss=.69)
        for k in (-1,1):light('厅内散射',(k*7.68,-73.76,6.746),811,'ffb559',9.58,(k*6.417,-71.,3.09),1.1)

def drone():
    mode=opt('lens','loft')
    def view(t):
        if mode=='loft':
            p=(-167.44+46.43*t,-258.99-21.44*t,111.37-16.81*t)
            q=(1.83-3.75*t,17.823-9.83*t,6.64+1.7*t)
            return p,q,32.63-.94*t,(V(q)-V(p)).length,.683-.891*t
        if mode=='gimbal':
            p=(-189.44+51.43*t,-268.99-23.44*t,117.37-14.46*t)
            q=(4.35-5.64*t,14.12-11.873*t,4.62+2.63*t)
            return p,q,33.103-.382*t,(V(q)-V(p)).length,.592-.681*t
        if mode=='orbit':
            p=(-195.41+51.3*t,-279.4-26.42*t,154.615-18.97*t)
            q=(7.131-16.44*t,35.16-8.351*t,9.1+2.86*t)
            return p,q,32.418-.761*t,(V(q)-V(p)).length,.312-.61*t
        if mode=='aerial':
            p=(-164.42+34.531*t,-266.481-16.34*t,151.131-15.82*t)
            q=(0,24.21,5.84)
            return p,q,31.723-.763*t
        if mode=='height':
            return (-132.711+53.24*t,-264.32-7.15*t,72.41-14.06*t),(1.32,6.32,13.718),32.827-1.24*t
        return (-189.+63.4*t,-267.416-14.87*t,38.17-12.7*t),(1.4,6.32,14.361),33.719-.542*t
    camera(view,fstop=6.169,shutter=.473)



def terrace(m,d):
    split('10  ·  湖边小径与绿岛')
    g=Build();r=random.Random(42454);u=r.uniform
    brass=shade('铜质步道扶手','8d7866',.32,.74)
    wall=d['lime'];glass=d['glass'];road=d['road'];sl=d['stone'];floor=d['grass']
    bulb=emit('步道星光','ffdfa3',2.796)
    yellow=d['yellow'];hull=m['hub'];st=m['steel']
    # Break up the sloping edge into steps, raised beds and lookouts.
    for k in [1,-1]:
        def ring(s,t,h):return V((k*(129.+s)*sin(t),-(74.+s*.753)*cos(t),h))
        for j in [0,1,2,3,5,6]:
            t0=.192+j*.214
            if j<4:
                for i in range(32):
                    t=t0+.071*i/32.
                    a=ring(25.35,t,1.431)
                    q=ring(26.97,t,1.415)
                    if i:g.poly((ap,a,q,qp),sl)
                    ap=a;qp=q
                for iw,h in enumerate([.183,.327,.531]):
                    for i in range(6):
                        t=t0+.092+.079*i/5
                        a=ring(9.9+iw*.438,t,2.08)
                        q=ring(9.9+iw*.438,t,2.08+h)
                        v=ring(10.33+iw*.438,t,2.08+h)
                        if i:
                            g.poly((ap,a,q,qp),sl);g.poly((qp,q,v,vp),wall)
                        ap=a;qp=q;vp=v
                for i in range(16):
                    t=t0+.005+.088*i/15
                    o=ring(9.84,t,2.06)
                    g.rod(o,o+V((0,0,1.03)),.031,hull,6)
                    if i:
                        for h in [.41,.75,1.03]:
                            dv=V((0,0,h));g.rod(prev+dv,o+dv,.024,brass,6)
                    prev=o
            for j1 in range(13):
                t=t0+.15*j1/12
                c=ring(32.5,t,1.1)
                g.rod(c,c+V((0,0,.586)),.076,st,7)
                g.rod(c+V((0,0,.58)),c+V((0,0,.681)),.075,bulb,7)
        for i in range(39):
            t=.117+.038*i
            c=ring(10.889,t,1.99)
            g.rod(c,c+V((0,0,1.41)),.054,st,7)
            if i%4!=1:g.rod(c+V((0,0,1.41)),c+V((0,0,1.583)),.09,bulb,8)
        # Walkways and linear planting along the north side of the lake.
        for i in range(19):
            x=k*(18.151+12.*i)
            g.box(x,190.,1.639,11.73,7.437,.18,sl)
            g.box(x,194.257,1.495,11.81,.747,.396,floor)
            g.box(x,198.31,1.33,11.735,.211,.3,wall)
            for f in [-1,1]:
                g.box(x+f*3.71,193.35,1.94,1.88,.627,.429,hull)
                g.box(x+f*3.71,193.35,2.18,1.928,.713,.071,brass)
            g.box(x,205.1,1.354,6.99,.122,.033,wall)
            g.box(x,210.8,1.354,6.99,.122,.033,wall)
            if i%2==1:
                g.rod((x,197.9,1.6),(x,197.9,9.723),.104,st,7)
                g.rod((x,197.9,9.6),(x,200.41,10.434),.08,st,7)
                g.box(x,200.631,10.415,.448,1.447,.175,bulb)
        for x0,y0 in [(49.,325.),(50,419.),(53,495.),(185.,366.)]:
            x0*=k;wh=u(33,45);dep=u(40,49);nf=r.choice([2,3,5,6,8])
            g.box(x0,y0,1.2,wh+7.5,dep+5.,1.003,sl)
            for j in range(nf):
                g.box(x0,y0,3.68+3.96*j,wh,dep,3.927,glass[j%2])
                g.box(x0,y0,5.57+3.96*j,wh+2.27,dep+1.87,.557,wall)
                for s in [-1,1]:
                    for i in range(10):
                        x=x0+wh*(i/10-.448)
                        g.box(x,y0+s*(dep*.5+.363),3.94+3.96*j,.37,1.01,3.365,sl)
                        if r.random()<.074:g.box(x+1.61,y0+s*(dep*.5+.121),3.95+3.96*j,2.119,.163,2.238,bulb)
            g.box(x0+1.781,y0+2.431,3.34+3.96*nf,wh*.46,dep*.64,3.256,sl)
            g.box(x0+1.781,y0+2.431,4.998+3.96*nf,wh*.47,dep*.648,.344,wall)
    g.bake('沿湖小筑、栏杆与景观灯柱')

