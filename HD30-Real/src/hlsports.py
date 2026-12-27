"""Hangzhou, inspired by the Huanglong Sports Center island platform, photo C07."""
from real import *
import math
from terminus import palette,boxhall,screen,pit,lightwell,psd
from drive import train

def platform(m,d):
    split('32  ·  黄龙体育中心  │  弧拱吊顶、金属格栅与引导灯')
    stone=d['stone'];metal=d['metal'];black=d['black'];ivory=d['white'];lightbox=d['lamp']
    sil=shade('亚光铝板','cacdcc',.29,.327,.148)
    blue=band(shade('场馆蓝','83aecc',.258,.147,.194),.209,.342,1.6,.00044)
    paint=shade('淡蓝白  ·  丝印','c5dce6',.309,.236,.175)
    grid=shade('深色缝','38454c',.466,.412)
    neutral=emit('天棚透光板','f3f7ff',3.268)
    smoke=glazing('防烟垂壁','a4afb7',.233,.037,'d1e3e8',.00024)
    warm=emit('箭头导向灯','f7cd26',1.88)
    tube=shade('镜面收边','8e9291',.22,.65)
    g=Build();mid=48.82;span=124.41
    g.box(mid,2.171,4.772,span,.752,.578,ivory)
    g.box(mid,2.543,4.592,span,.068,.204,metal)
    g.box(mid,2.353,4.466,span,.062,.022,lightbox)
    g.box(mid,1.951,4.249,span,.107,.473,sil)
    for j in range(7):g.box(mid,2.028,4.078+j*.062,span,.074,.034,ivory)
    # Staggered fluted-metal soffit and individual recessed light boxes.
    for sd in [-1,1]:
        edge=2.536 if sd<0 else 11.48
        for j in range(20):
            y=edge-sd*(j*.189+.108)
            z=4.591+.166*j/19
            g.box(mid,y,z,span,.132,.221,sil if j in (0,1,17,18,19) else ivory)
            if j in [1,17]:g.box(mid,y,z-.129,span,.089,.039,lightbox)
        g.box(mid,7.012+sd*1.46,4.489,span,.556,.414,ivory)
        g.box(mid,7.012+sd*1.426,4.279,span,.527,.038,sil)
        g.box(mid,7.012+sd*1.368,4.257,span,.067,.022,lightbox)
        for i in range(-3,60):
            x=i*1.942
            for j in range(3):
                y=7.021+sd*(2.14+j*.928)
                g.box(x,y,4.474,.541,.353,.111,ivory)
                for k in range(3):
                    xx=x+.144*(k-1)
                    g.rod((xx,y,4.412),(xx,y,4.386),.062,metal,14)
                    g.rod((xx,y,4.399),(xx,y,4.383),.052,lightbox,16)
    def edge(x,k):
        yy=1.653*k
        return (x,7.012+yy,5.135-.597*k*k)
    for j in range(12):
        t=j/6.-1.
        g.quad(edge(-11.,t),edge(-11.,t+1/6.),edge(113.,t+1/6.),edge(113.,t),neutral if 1<j<10 else ivory)
        g.box(mid,7.012+t*1.653,5.122-.597*t*t,span,.028,.051,sil)
    for i in range(-9,88):
        x=i*1.278
        for j in range(12):
            p1=edge(x,j/6.-1.);p2=edge(x,(j+1)/6.-1.)
            g.beam(p1,p2,.058,.063,sil)
    for sd in [-1,1]:
        y0=7.01+sd*1.147
        for i in range(-1,14):
            x=4.18+i*8.728
            if sd<0 and i<0:continue
            # Enamel supports carry a white on light blue relief of an athlete in motion.
            g.box(x,y0,2.78,1.032,1.095,3.41,sil)
            g.box(x,y0,1.211,1.128,1.179,.209,metal)
            g.box(x,y0,4.045,1.147,1.215,.516,ivory)
            g.box(x,y0,3.781,1.17,1.221,.126,tube)
            g.box(x,y0,2.516,1.119,1.183,2.453,blue)
            for k in (1.308,3.724):
                g.box(x,y0,k,1.143,1.209,.021,grid)
            for s in [-1,1]:
                xx=x+s*.564
                g.rod((xx,y0+.092,3.357),(xx+.003*s,y0+.092,3.357),.126,paint,27)
                # Tapered limbs, each ending in a rounded joint. Layers are fractionally offset to keep the solid enamel in front of the lettering.
                idx=0
                def limb(pts):
                    nonlocal idx
                    for (ay,az,ar),(by,bz,br) in zip(pts[:-1],pts[1:]):
                        idx+=1
                        omega=math.atan2(bz-az,by-ay)
                        q=[]
                        for a0,z0,r0,phi in [(ay,az,ar,omega+pi*.5),(by,bz,br,omega-pi*.5)]:
                            for h0 in range(11):
                                ang=phi+pi*h0/10.
                                q.append((xx+s*(.002+idx*.00021),a0+y0+r0*cos(ang),z0+r0*sin(ang)))
                        g.poly(q,paint)
                limb([(.044,3.104,.149),(-.027,2.954,.151),(-.153,2.681,.125),(-.137,2.551,.15)])
                limb([(.028,3.116,.086),(-.263,3.151,.061),(-.458,2.973,.041),(-.512,2.917,.043)])
                limb([(.095,3.114,.092),(.291,2.92,.059),(.489,2.871,.039),(.536,2.843,.043)])
                limb([(-.112,2.519,.152),(.146,2.262,.114),(.138,1.987,.067),(.329,1.768,.038),(.418,1.744,.043)])
                limb([(-.175,2.524,.139),(-.296,2.25,.098),(-.329,2.039,.077),(-.432,1.835,.038),(-.512,1.817,.033)])
                g.rod((xx,y0-.376,1.61),(xx+.005*s,y0-.376,1.61),.139,paint,28)
                g.box(xx+s*.015,y0,1.305,.03,.238,.119,d['sign'])
                g.box(xx+s*.032,y0,1.306,.01,.132,.029,d['exit'])
            for k in [-1,1]:
                g.box(x+.529*k,y0+.588,2.511,.031,.02,2.422,metal)
            if sd<0:
                g.box(x,y0-.616,2.547,.91,.059,.949,d['sign'])
                g.box(x,y0-.651,2.242,.839,.018,.036,d['band'])
                if i<4:
                    sign('黄龙体育中心',(x,y0-.661,2.692),.806,.143,d['letter'],th=.005)
                    sign('Huanglong Sports Center',(x,y0-.661,2.525),.787,.054,d['letter'],'arialbd.ttf',th=.003)
                    sign('10 号线',(x,y0-.661,2.348),.431,.089,d['band'],th=.004)
    for i in range(7):
        x=8.773+17.457*i
        g.box(x,5.259,4.064,.167,3.413,.48,black)
        g.box(x-.091,5.142,4.061,.036,3.139,.404,d['sign'])
        for k in [-1,1]:g.box(x,5.266+k*1.298,4.471,.064,.064,.416,metal)
        g.box(x-.111,4.271,4.065,.027,.277,.292,warm)
        g.box(x-.111,3.814,4.06,.018,.355,.31,d['exit'])
        if i<3:
            sign('↑',(x-.141,6.637,4.042),.231,.289,d['letter'],face='left',th=.003)
            sign('出口',(x-.133,6.162,4.111),.412,.159,d['letter'],face='left',th=.004)
            sign('Exit',(x-.133,6.162,3.958),.257,.078,d['letter'],'arialbd.ttf','left',.003)
            sign('换乘',(x-.133,5.355,4.111),.484,.164,d['letter'],face='left',th=.003)
            sign('Transfer',(x-.133,5.355,3.959),.427,.072,d['letter'],'arialbd.ttf','left',.002)
            sign('3',(x-.138,4.271,4.065),.164,.22,d['sign'],'arialbd.ttf','left',.003)
            sign('→',(x-.141,3.819,4.062),.267,.209,d['sign'],face='left',th=.003)
    g.box(49.05,12.354,2.917,123.614,.269,3.668,d['steel'])
    g.box(49.05,12.201,2.278,123.614,.052,2.318,d['black'])
    g.box(49.05,12.131,3.432,123.614,.076,.119,d['gold'])
    for i in range(-8,82):
        x=i*1.413
        g.box(x,12.122,2.273,.111,.13,2.286,d['metal'])
        g.box(x,12.126,2.132,1.409,.031,.044,d['band'])
        g.box(x,12.143,2.479,.936,.081,1.49,blue if i%3 else d['red'])
    for i in range(6):
        x=13.64*i+5.33
        g.box(x,3.794,4.158,.018,3.49,.525,smoke)
        g.box(x,3.789,3.888,.063,3.478,.022,metal)
    for i in range(16):
        x=4.65*i
        g.box(x,3.287,4.311,.066,.066,.452,metal)
        g.rod((x,3.287,4.185),(x,3.287,4.126),.093,ivory,14)
        ball(g,(x,3.287,4.115),(.082,.082,.088),d['black'])
    g.bake('黄龙体育中心  ·  顶棚与站台导向',bevel=.0033,segments=1)
    for i,x in enumerate(psd[:7]):
        if i%2==0:
            sign('黄龙体育中心',(x+.091,-2.17,2.777),1.55,.223,d['sign'],face='back',th=.003)
    for i in range(11):
        x=9.46*i+.71
        light('拱顶天光',(x,7.055,4.719),486.,'f6fbff',7.74,(x,7.199,1.1),2.763)
        if i>2:
            light('轨旁照明',(x,3.034,4.362),571.,'fafbff',7.126,(x,2.688,1.19),3.226)

def build_hall(m):
    dark('172435',.069,-.696)
    scene.cycles.transparent_max_bounces=12
    project(m['pave'],'concrete_floor_worn_02',2.016,.842,1.315,(.229,.712),.00318)
    project(m['con'],'brushed_concrete',3.874,.86,1.53,(.32,.71),.005)
    tr=train(m,0.,0.);tr.animation_data_clear()
    def x(t):return -.636*t-3.01*t*t
    anim(tr,lambda t:dict(location=(x(t),0,0)),range(A-1,Z+3))
    for ob in b.data.objects:
        if '轮半径'in ob:
            ob.animation_data_clear()
            sign0=1 if ob.parent.rotation_euler.z<1. else -1
            anim(ob,lambda t:dict(rotation_euler=(0,x(t)*sign0/.421,0)),range(A-1,Z+3))
    tr['试镜速度 km/h']=11.1
    mtval(m['lit'],'Emission Strength',3.729)
    d=palette(m)
    from pave import pavers
    d['stone']=pavers('黄龙车站灰色磨光地板','b6b4ac','granite_wall',(.914,.627),.147,.667,1.56)
    flat(d['stone'],'Coat Weight',.425);flat(d['stone'],'Coat Roughness',.112)
    d['gold']=shade('黄龙  ·  站台灯箱琥珀色','d08c04',.371,.119,.169)
    d['letter']=emit('黄龙  ·  白字背光','fffdf6',1.396)
    mtval(d['head'],'Emission Strength',.186)
    pit(m,-2,11);boxhall(m,d);screen(m,d);lightwell(m,d,tr)
    platform(m,d)
    for o in list(b.data.objects):
        if o.type=='LIGHT' and o.name.startswith('檐下白光'):o.data.energy=53.43
    from people import pedestrians
    pedestrians(m,[(20.113,4.592,-1.49,2),(33.45,4.18,1.58,2),(21.78,7.268,1.631,1),(26.59,3.926,1.589,1)],floor=1.116)
    def path(t):
        p=(-.443+2.34*t,6.574-1.641*t,2.354+.293*t)
        q=(6.66-1.17*t,1.976+.079*t,2.741+.253*t)
        return p,q,25.14+1.65*t,5.97-2.29*t,-.1+.227*t
    camera(path,fstop=4.331,shutter=.478)
