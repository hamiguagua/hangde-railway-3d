from real import *
from drive import train
from trackwork import pit
from pave import pavers
from plugs import phase
from coach import span,wall

length=93.744
psd=[4.202+i*4.56 for i in range(5)]+[26.352+c*22.8+i*4.56 for c in (0,1)for i in range(5)]+sorted(93.744-(4.202+i*4.56)for i in range(5))
def moves(m):
    tr=train(m,0.,0.)
    tr.animation_data_clear()
    # 3.022 m/s at entry, uniform service braking through the stopping mark. The doors don't move until the next shot.
    def x(t):return 3.626*max(0.,1.-t)**2 if K=='arrival' else 0.
    anim(tr,lambda t:dict(location=(x(t),0,0)),range(A-1,Z+3))
    for ob in b.data.objects:
        if '轮半径'in ob:
            ob.animation_data_clear()
            sign0=1 if ob.parent.rotation_euler.z<1. else -1
            anim(ob,lambda t:dict(rotation_euler=(0,x(t)*sign0/.421,0)),range(A-1,Z+3))
    for sd in (-1,1):
        obj=light('近光灯',(-.152,sd*.772,1.594),183,'edfdff',.074,(-11.31,sd*1.102,.106),typ='SPOT',parent=tr)
        obj.data.spot_size=1.021;obj.data.spot_blend=.732
    mtval(m['led'],'Emission Strength',9.03)
    mtval(m['hot'],'Emission Strength',39.5)
    mtval(m['read'],'Emission Strength',3.752)
    mtval(m['lit'],'Emission Strength',4.15)
    mtval(m['floor'],'Base Color',col('454b56'));luxnoise(m['floor'],.272,.579,20,.00165)
    return tr,x

def palette(m):
    d={}
    d['print']=shade('丝印白','ede8dd',.549,.014)
    d['white']=band(shade('搪瓷钢板  ·  月白','e5e7e3',.232,.19,.28),.132,.29,2,.00144)
    d['dull']=scan('站台暗纹','b7b6b2','concrete_wall_009',2.066,.561,1.54,(.172,.447),.00162,.183)
    d['stone']=pavers('磨光花岗岩地坪','a4a59f','granite_wall',(.91,.625),.729,.513,1.587)
    d['granite']=scan('防滑灰花岗岩','aaaaa6','granite_wall',1.2,.679,1.632,(.215,.497),.00175)
    d['con']=scan('轨旁清水混凝土','8e9292','concrete_panels',4.,.8,1.737,(.472,.812),.0045)
    d['metal']=band(shade('拉丝不锈钢','a9ada9',.312,.807,.101),.255,.422,31,.000062)
    d['black']=band(shade('屏蔽门黑铝框','161a20',.203,.325,.372),.104,.263,32,.000159)
    d['steel']=shade('亚光铝方通','9a9c99',.307,.581,.042)
    d['brass']=band(shade('香槟金饰面','b09a7f',.314,.752,.19),.221,.376,21,.00018)
    d['panel']=glazing('站台门玻璃','a0a9aa',.15,.033,'e5edec',.00063,1.24)
    d['band']=material('交通黄','ffbd09',.224,.089,.331,em=.108)
    d['gold']=material('线路标识  ·  暖黄','eda900',.388,.096,.12,em=.105)
    d['head']=material('屏蔽门导视底板','fffdf3',.35,.09,.069,em=.381)
    d['blue']=shade('短车停车区','1759b6',.274,.074,.163)
    d['green']=shade('候车线','17744f',.47)
    d['tape']=material('玻璃警示带','f4cb44',.295,.052,.173,em=.434)
    d['amb']=emit('门头灯  ·  开门指示','ffa21b',5.83)
    d['lamp']=emit('线性照明  ·  4250 K','fff7e7',7.33)
    d['cool']=emit('检修灯  ·  中性白','e3f1ff',5.167)
    d['letter']=emit('灯箱白字','fffdfa',1.081 if K=='open' else 1.412)
    d['exit']=emit('出口提示','53ec94',2.991)
    d['sign']=shade('标识黑','121925',.384,.036,.042)
    d['red']=material('篆印朱砂','9d1d18',.323,.174,.092,em=.091)
    if K=='open' and opt('lightbox','v5')=='v5':
        # A matte, amber enamel sign reads in the pool of light directly over the platform doors.
        for k,c in [('gold','b98300'),('band','d69b04'),('head','d3d4ce')]:
            mtval(d[k],'Base Color',col(c));mtval(d[k],'Specular IOR Level',.163)
            mtval(d[k],'Coat Weight',.058)
            mtval(d[k],'Roughness',.476)
            mtval(d[k],'Metallic',.031)
        mtval(d['head'],'Emission Strength',.106)
        mtval(d['panel'],'Coat Weight',.391)
    return d

def boxhall(m,d):
    split('31  ·  车站结构  │  站台与轨行区')
    g=Build();metal=d['metal'];ivory=d['white'];black=d['black'];tile=d['stone']
    n=127.;mid=48.8
    g.box(mid,7.412,.357,n,11.412,1.491,d['con'])
    g.box(mid,7.429,1.076,n,11.311,.062,tile)
    g.box(mid,1.751,.636,n,.211,.82,d['dull'])
    g.box(mid,1.658,.983,n,.184,.232,d['granite'])
    g.box(mid,1.662,1.097,n,.193,.027,metal)
    g.box(mid,1.69,.39,n,.077,.248,m['void'])
    for j in range(3):g.box(mid,1.659,.307+.079*j,n,.071,.049,m['wire'])
    # Platform edge and stainless steel rail over the cables
    g.box(mid,1.693,.816,n,.038,.166,m['iron'])
    g.box(mid,1.626,.787,n,.126,.066,metal)
    g.box(mid,1.55,1.059,n,.046,.055,m['seal'])
    for i in range(-10,95):
        x=1.216*i
        g.box(x,1.654,.672,.038,.043,.56,metal)
        g.box(x,1.639,.374,.076,.054,.092,m['hub'])
    g.box(mid,-2.636,2.653,n,.354,6.041,d['con'])
    g.box(mid,6.111,5.83,n,18.841,.443,m['grim'])
    g.box(mid,-2.303,.611,n,.492,.708,d['con'])
    g.box(mid,-2.131,.981,n,.463,.07,metal)
    for j in range(6):
        z=1.219+.162*j
        g.rod((-14,-2.35,z),(111,-2.35,z),.051,m['wire']if j%3 else m['seal'])
    for j in range(11):g.box(mid,-2.293,3.92+j*.083,n,.154,.045,metal if j%4==0 else m['grim'])
    for i in range(-6,48):
        x=2.336*i
        g.box(x,-2.349,2.886,.11,.154,3.862,m['hub'])
        for j in range(3):g.box(x,-2.253,1.188+.391*j,.096,.308,.042,m['iron'])
        g.box(x,-2.371,3.382,2.312,.109,.982,d['dull'])
        if i%2==0:
            g.box(x,-2.105,3.661,1.879,.116,.149,m['grim'])
            g.box(x,-2.03,3.661,1.775,.047,.086,d['cool'])
            g.box(x,-2.09,1.825,1.322,.162,.41,d['black'])
        if i%2==1:
            g.box(x,-2.387,2.559,2.303,.15,.742,black)
            g.box(x,-2.296,2.488,2.305,.082,.392,ivory)
            g.box(x,-2.232,2.399,2.302,.066,.07,d['gold'])
        if i%3==0:
            g.box(x,-.279,5.311,.159,5.627,.214,d['steel'])
            g.box(x,0,5.252,.663,.365,.142,m['grim'])
            g.box(x,0,5.185,.319,.271,.062,m['hub'])
            for j in range(5):g.rod((x,-.03,5.32+j*.045),(x,-.03,5.339+j*.045),.114,m['insul'],9)
            g.rod((x,0,5.23),(x,0,5.667),.056,m['seal'])
        if i%4==0:g.box(x,-2.262,3.072,.731,.091,.467,m['board'])
    g.box(mid,0,5.202,n,.119,.103,metal)
    g.rod((-14,0,5.149),(112,0,5.149),.018,m['wire'],9)
    for y in (-1.968,-1.815,1.362,1.525):g.rod((-14,y,5.212),(111,y,5.212),.087,m['iron']if y<1.46 else m['red'])
    g.bake('护墙、灯具与刚性接触网')
    if K=='platform':return
    split('32  ·  岛式站台  │  吊顶、柱网、上行通道')
    g=Build()
    g.box(mid,1.923,4.928,n,.873,.791,d['steel'])
    g.box(mid,2.694,4.811,n,.729,.634,ivory)
    g.box(mid,6.318,5.376,n,8.137,.317,black)
    g.box(mid,2.342,4.477,n,.154,.032,d['lamp'])
    g.box(mid,13.,3.,n,.183,3.884,ivory)
    g.box(mid,12.88,3.02,n,.069,.162,d['band'])
    for j in range(8):
        a=j*1.183+3.056
        g.box(mid,a,4.967,n,1.174,.128,ivory)
        if j%3==0:g.box(mid,a,4.897,n,.115,.022,d['lamp'])
    for i in range(-28,252):
        x=.456*i
        g.box(x,7.455,4.857,.076,9.06,.271,d['steel'])
    for i in range(-2,14):
        x=8.52*i-.292
        for y in (4.321,10.622):
            g.box(x,y,2.911,.872,.963,3.664,black)
            for j in range(5):
                g.box(x,y,1.582+j*.702,.899,.987,.694,ivory)
            for z in [1.194,4.394]:g.box(x,y,z,.924,1.008,.167,metal)
            g.box(x,y,3.727,.91,1.001,.04,d['brass'])
            g.box(x,y,4.587,1.318,1.27,.273,ivory)
            g.box(x,y-.502,1.44,.337,.038,.149,black)
            g.box(x,y-.527,1.442,.148,.017,.093,d['exit'])
        g.box(x,7.453,4.154,.213,3.49,.539,d['sign'])
        g.box(x-.105,7.453,3.898,.03,3.48,.035,d['band'])
        for k in (-1,1):g.rod((x,7.453+k*.825,4.34),(x,7.453+k*.825,5.094),.016,black)
    for j in range(24):
        x=28.844+.302*j;z=1.182+.147*j
        g.box(x,7.434,z,.371,4.372,.153,d['granite'])
        for k in (-1,1):
            g.rod((x,7.43+k*2.263,z),(x,7.43+k*2.263,z+1.),.024,metal)
    for k in [-1,1]:g.rod((28.62,7.43+k*2.263,2.148),(36.12,7.43+k*2.263,5.837),.05,metal)
    g.bake('站台方柱、格栅与楼梯')
    for x in (-.292,8.228,16.748,25.268):
        sign('↑   出口     国铁德清站',(x-.127,7.45,4.143),2.836,.257,d['letter'],face='left')

def endwall(m,d):
    # A real platform-end screen for the drive-by composition. The silver train stops clear of it.
    split('35  ·  站台端门、站名牌与隧道信号')
    g=Build()
    g.box(-1.212,6.941,2.944,.283,10.648,3.709,d['dull'])
    for i in range(8):
        y=1.628+(i+.5)*1.322
        for j in range(4):
            g.box(-1.38,y,1.589+.897*j,.075,1.312,.885,d['white'])
        g.box(-1.423,y,1.276,.036,1.312,.311,d['metal'])
    g.box(-1.417,1.644,2.728,.11,.117,3.219,d['metal'])
    g.box(-1.462,3.138,3.271,.12,2.893,.836,d['black'])
    g.box(-1.536,3.134,3.289,.053,2.817,.723,d['sign'])
    g.box(-1.573,3.134,2.959,.031,2.88,.09,d['band'])
    g.box(-1.575,3.132,3.649,.028,2.874,.014,d['metal'])
    g.box(-1.584,4.236,3.324,.03,.429,.431,d['gold'])
    g.box(-1.622,3.143,3.946,.249,2.907,.064,d['steel'])
    g.box(-1.688,3.143,3.889,.071,2.814,.05,d['lamp'])
    sign('10',(-1.606,4.237,3.332),.3,.218,d['letter'],'arialbd.ttf','left')
    sign('德清高铁站',(-1.586,2.906,3.403),1.721,.309,d['letter'],face='left')
    sign('Deqing Railway Station',(-1.586,2.902,3.13),1.611,.102,d['letter'],'arialbd.ttf','left')
    # Narrow end access gate and emergency intercom
    g.box(-1.458,2.313,1.977,.12,1.168,1.669,d['metal'])
    g.box(-1.522,2.313,1.976,.075,1.084,1.585,d['dull'])
    g.box(-1.556,2.31,2.282,.047,.791,.603,d['black'])
    g.box(-1.583,2.31,2.286,.02,.751,.556,m['iron'])
    g.box(-1.587,2.311,2.397,.018,.711,.098,d['red'])
    sign('非工作人员禁止入内',(-1.599,2.312,2.398),.618,.054,d['print'],face='left')
    g.rod((-1.614,2.673,1.766),(-1.614,2.673,1.955),.019,m['chrome'],12)
    g.box(-1.522,3.172,2.16,.24,.285,.412,d['red'])
    for z in (2.048,2.192,2.254):
        g.rod((-1.648,3.173,z),(-1.679,3.173,z),.041,d['metal']if z>2.2 else m['mask'],12)
    g.box(-1.498,3.978,1.504,.134,.579,.245,d['black'])
    sign('← 出口',(-1.571,3.978,1.512),.414,.136,d['exit'],face='left')
    g.box(-1.436,1.498,4.228,.112,.392,.671,m['iron'])
    g.box(-1.517,1.498,4.227,.132,.337,.613,m['seal'])
    for j in range(2):
        p=1.501;z=4.09+j*.271
        g.rod((-1.583,p,z),(-1.627,p,z),.116,m['grim'],18)
        g.rod((-1.628,p,z),(-1.635,p,z),.092,m['back']if j==1 else m['void'],18)
    for i in range(12):
        x=-1.74-i*.83
        for y in [1.768,2.777]:
            g.box(x,y,1.508,.044,.046,.868,d['metal'])
            g.box(x,y,1.107,.104,.123,.147,d['steel'])
    for y in [1.768,2.777]:
        for z in (1.293,1.72,1.967):g.rod((-11.173,y,z),(-1.476,y,z),.025,d['metal'],10)
    g.bake('端门  │  信号灯与安全栏杆')

def screen(m,d):
    split('33  ·  全高屏蔽门  │  站名、门扇和安全线')
    mm=d['metal'];black=d['black'];steel=d['steel'];cream=d['head'];yellow=d['band'];glass=d['panel']
    g=Build()
    def stripe(c,w,y,g):
        n=int(w/.024)
        if abs(c)<14. and K in ('open','platform'):
            for j in range(-n//2,n//2):
                a=c+.024*j+.007
                if abs(a-c)<.102:continue
                for k in range(4):
                    z=2.181+.022*k
                    g.poly([(a+.0085*cos(k*pi/4),y+.0013,z+.0085*sin(k*pi/4)) for k in range(8)],d['tape'])
        else:
            for k in range(3):g.box(c,y,2.177+.028*k,w-.047,.004,.013,d['tape'])
    def fixed(a,b):
        if b-a<.04:return
        w=b-a;c=.5*(a+b)
        g.quad((a,1.765,1.159),(b,1.765,1.159),(b,1.765,3.384),(a,1.765,3.384),glass)
        for xx in (a+.032,b-.032):
            g.box(xx,1.766,2.23,.059,.073,2.166,black)
            g.box(xx,1.816,2.239,.019,.02,2.174,mm)
        g.box(c,1.766,1.216,w,.083,.152,mm)
        g.box(c,1.766,1.303,w,.084,.038,black)
        g.box(c,1.761,3.297,w,.101,.116,black)
        stripe(c,w-.028,1.774,g)
    # panel leaves, glass and safety information remain aligned throughout the opening
    panels=[]
    for t in (-1,1):
        h=Build();a,b0=sorted((.016*t,.977*t));y=1.674
        h.quad((a,y,1.224),(b0,y,1.224),(b0,y,3.294),(a,y,3.294),glass)
        for x0 in [.038*t,.942*t]:
            h.box(x0,y,2.246,.071,.074,2.215,black)
            h.box(x0,y+.041,2.26,.032,.009,2.217,m['mask'])
        h.box(.497*t,y,1.218,.969,.074,.151,mm)
        for k in range(8):h.box(.497*t,y+.038,1.16+k*.014,.948,.006,.0043,steel)
        h.box(.497*t,y,1.317,.967,.073,.067,black)
        h.box(.497*t,y,3.268,.987,.077,.151,black)
        h.box(.011*t,y,2.232,.021,.083,2.22,m['seal'])
        for z in [1.187,1.269,3.251,3.294]:
            for x0 in (.083,.886):h.rod((x0*t,y+.039,z),(x0*t,y+.044,z),.0063,black,9)
        # Vertical warning strips and door direction arrows
        h.box(.046*t,y+.051,2.356,.079,.002,.273,yellow)
        h.box(.046*t,y+.052,2.645,.079,.002,.278,cream)
        for z in [2.578,2.668]:
            h.rod((.046*t,y+.058,z+.014),(.046*t,y+.06,z+.014),.006,black,8)
            h.box(.046*t,y+.059,z-.007,.008,.002,.021,black)
        for z in [2.578,2.668]:
            h.rod((.046*t,y+.054,z),(.046*t,y+.056,z),.033,m['red'],16)
            h.rod((.046*t,y+.056,z),(.046*t,y+.057,z),.024,cream,14)
            h.beam((.024*t,y+.058,z+.019),(.067*t,y+.058,z-.019),.006,.005,m['red'])
        h.poly([(.012*t,y+.054,2.725),(.081*t,y+.054,2.725),(.046*t,y+.054,2.782)],black)
        h.poly([(.024*t,y+.056,2.731),(.068*t,y+.056,2.731),(.046*t,y+.056,2.772)],yellow)
        h.rod((.046*t,y+.057,2.745),(.046*t,y+.057,2.762),.0035,black,5)
        stripe(.491*t,.852,1.681,h)
        for z,r,mat in [(2.482,.129,cream),(2.482,.121,black),(2.482,.112,glass),(2.225,.075,d['red'])]:
            if mat==glass:continue
            h.rod((.491*t,y+.009,z),(.491*t,y+(.012 if mat==cream else .014),z),r,mat,42)
        for v in (-1,1):
            a=.491*t
            h.poly([(a+.016*v,y+.016,2.417),(a+.016*v,y+.016,2.548),(a+.094*v,y+.016,2.482)],cream)
        for k in (-1,1):h.box(.491*t+.027*k,y+.018,2.227,.013,.003,.071,cream)
        h.box(.491*t,y+.018,2.25,.068,.003,.013,cream)
        h.box(.491*t,y+.018,2.213,.012,.004,.084,cream)
        for k in [-1,1]:
            h.beam((.491*t+.023*k,y+.018,2.24),(.491*t+.051*k,y+.018,2.26),.009,.009,cream)
        panels.append((h.bake('屏蔽门原型',linkall=False),t))
    for i,x in enumerate(psd):
        a=psd[i-1]+.977 if i else -1.188
        w=x-.977-a
        n=max(1,round(w/1.542))
        for k in range(n):fixed(a+w/n*k,a+w/n*(k+1))
        if not i:fixed(-1.2,-1.181)
        if i==len(psd)-1:fixed(x+.977,97.682)
        for leaf,sd in panels:
            o=instance(leaf,'站台门 %02d  │  %s'%(i+1,'前'if sd<0 else '后'),(x,0,0))
            if K=='open':
                anim(o,lambda t:dict(location=(x+sd*.937*ramp((t-.124-.001*i)/.691),0,0)),range(A-1,Z+2))
            if i<3 and K in ('open','platform'):
                for j,letter in enumerate('先下后上' if sd>0 else '小心夹手'):
                    sign(letter,(sd*.046,1.729,2.454-j*.067),.053,.053,black,face='back',th=.001,par=o)
        for sd in [-1,1]:
            xx=x+.983*sd
            g.box(xx,1.778,2.241,.096,.139,2.216,mm)
            g.box(xx,1.712,2.246,.074,.054,2.186,black)
            g.box(xx,1.851,2.243,.049,.014,2.214,mm)
        # Top light box, continuous line strip, door number and air inlet towards the tracks.
        lo=x-2.279;hi=x+2.279
        if i==0:lo=-1.289
        w=hi-lo;c=.5*(lo+hi)
        g.box(c,1.805,3.669,w-.005,.389,.664,cream)
        g.box(c,2.008,3.375,w-.006,.039,.088,yellow)
        g.box(c,2.011,3.976,w-.011,.021,.033,mm)
        g.box(c,1.787,4.279,w-.009,.295,.559,d['dull'])
        g.box(c,1.633,4.257,w-.012,.077,.451,black)
        for k in range(7):g.box(c,1.586,4.07+.069*k,w-.031,.058,.038,m['iron'])
        g.box(c,1.613,3.593,w-.021,.114,.382,d['steel'])
        g.box(c,1.545,3.432,w-.024,.024,.048,yellow)
        g.box(c,1.558,3.784,w-.023,.083,.093,d['metal'])
        g.box(x,1.61,3.352,2.019,.307,.117,mm)
        g.box(x,2.024,3.466,.323,.059,.077,black)
        for j in (-1,0,1):g.box(x+j*.086,2.062,3.466,.072,.019,.044,d['amb']if j==0 or K=='open' else m['back'])
        g.box(x,1.823,3.099,.036,.01,.01,black)
        g.box(x+1.119,1.862,3.206,.184,.04,.186,d['sign'])
        g.box(x+1.119,1.891,3.231,.172,.019,.116,cream)
        g.box(x+1.119,1.902,3.231,.002,.002,.118,black)
        g.box(x,1.762,1.127,1.969,.345,.04,mm)
        for jj in range(8):g.box(x,1.661+jj*.038,1.152,1.946,.012,.011,m['iron'])
        g.box(x,2.062,1.112,3.216,.428,.009,d['blue'])
        for j in (-1,1):
            g.box(x+j*.979,2.818,1.111,.028,.97,.008,d['green'])
            g.box(x+j*1.254,2.051,1.121,.049,.143,.003,black)
            for k in (-1,1):g.beam((x+j*1.254+ k*.063,2.068,1.12),(x+j*1.254,1.952,1.12),.024,.006,black)
        if (i<4 and K=='open') or (i<10 and K=='platform'):
            g.box(x,2.012,3.724,1.39,.052,.338,d['gold'])
            g.box(x+1.011,2.021,3.73,.45,.053,.32,d['gold'])
            sign('10',(x+1.087,2.052,3.737),.2,.183,d['letter'],'arialbd.ttf','back',.004)
            sign('号线',(x+.882,2.052,3.745),.126,.078,d['letter'],face='back',th=.003)
            sign('Line 10',(x+.883,2.052,3.667),.109,.039,d['letter'],'arialbd.ttf','back',.003)
            sign('黄龙体育中心' if K=='platform' else '德清高铁站',(x,2.048,3.778),1.046,.166,d['letter'],face='back',th=.004)
            sign('Huanglong Sports Center' if K=='platform' else 'Deqing Railway Station',(x,2.047,3.615),.961,.057,d['letter'],'arialbd.ttf','back',.003)
            for j in (-1,1):
                sign(str(1+i//5),(x+1.119+.043*j,1.905,3.22),.036,.054,black,'arialbd.ttf','back',.002)
            sign('短车  长车',(x+1.119,1.907,3.26),.158,.024,black,face='back',th=.001)
            sign('PSD-1%03d'%(i+1),(x+1.118,1.887,3.135),.152,.027,cream,'arialbd.ttf','back',.003)
            sg=sign('短车（四编组）停车区',(x,2.016,1.119),1.928,.123,d['print'],face='floor',th=.002)
            sg.rotation_euler.z=pi
            sg=sign('4-Car Train Boarding Area',(x,2.153,1.119),1.754,.061,d['print'],'arialbd.ttf','floor',.002)
            sg.rotation_euler.z=pi
    for x in [1.166,6.434,10.945]:
        g.box(x,2.018,3.678,1.838,.019,.018,d['gold'])
        for j in range(-3,4):
            xx=x+j*.252
            g.rod((xx,2.032,3.676),(xx,2.043,3.676),.028,d['gold'],16)
            g.rod((xx,2.043,3.676),(xx,2.047,3.676),.018,cream,12)
            if (K=='open' and x<8) or K=='platform':
                s=(['花园岗','和睦','北大桥','翠柏路','学院路','文三路','黄龙体育中心'] if K=='platform' else ['德清高铁站','浙工大莫干山校区','德清体育中心','春晖公园','地信小镇','舞阳','下渚湖'])[j+3]
                tag=sign(s,(xx-.028,2.049,3.796),len(s)*.039,.036,black,face='back',th=.001)
                tag.rotation_euler.rotate_axis('Z',.523)
    g.box(45.51,2.312,1.114,94.67,.072,.011,yellow)
    for j in range(-4,94):
        x=j*.93
        g.box(x,3.318,1.112,.926,.283,.012,d['granite'])
        for t in range(4):g.box(x,3.214+t*.066,1.124,.908,.032,.012,d['granite'])
        g.box(x,2.61,1.105,.923,.52,.012,d['granite'])
    g.bake('站台门  │  站名箱、盲道和安全标识')

def lightwell(m,d,tr):
    split('39  ·  照明  │  客室、站台及检修带')
    for i in range(-1,12 if K=='arrival' else 4):
        x=8.952*i+.763
        light('檐下白光',(x,2.451,4.406),81.7 if K=='open' and opt('lightbox','v5')=='v5' else 139,'fffced',8.35,(x,2.251,1.037),.193)
        light('站台顶照',(x,5.349,4.626),461,'f3f9ff',7.136,(x,5.418,1.31),1.76)
        light('轨行区检修灯',(x,-2.068,3.663),76 if i>=0 else 56,'dddfff',2.281,(x,.241,2.228),.103)
        if i<4:light('内侧门楣反照',(x,1.436,3.84),29.17,'fff0d6',6.436,(x,.84,2.538),.118)
        if i>=0:
            for sd in [-1,1]:
                y=sd*.872
                light('车厢线性灯',(x+5.92,y,3.295),104.,'fff9e9',8.17,(x+5.92,0,1.58),.148,parent=tr,gloss=.46)
    light('端门洗墙',(-1.863,3.154,3.82),11.2,'fff3dd',.08,(-1.556,3.15,2.704),2.618)
    if K=='arrival':
        light('车站端部检修灯',(-4.311,1.702,4.454),104,'fff6df',3.322,(.35,.54,1.807),.149)
        light('轨旁散射',(-5.72,-1.355,4.893),65,'d9e9ff',1.056,(1.356,-.719,2.481),2.96)
        light('轨底回光',(-1.511,-1.932,.97),13.41,'fdf7ee',1.45,(.23,-.24,.674),.111)
    if K=='open':
        light('站台另一侧的顶灯',(3.77,11.43,4.462),339,'e7f1ff',8.244,(4.3,1.21,1.853),.196)
        light('客室上方漫射',(4.2,.551,3.333),61.3,'fff9ed',2.17,(4.2,-.469,1.722),.541,gloss=.26,parent=tr)
def build(m):
    dark('142635',.13,.122 if K=='arrival'else -.338)
    scene.cycles.transparent_max_bounces=12
    project(m['pave'],'concrete_floor_worn_02',2.21,.863,1.31,(.243,.742),.0034)
    project(m['con'],'brushed_concrete',2.877,.876,1.56,(.323,.688),.0049)
    tr,x=moves(m)
    d=palette(m)
    pit(m,-1,11);boxhall(m,d);endwall(m,d);screen(m,d);lightwell(m,d,tr)
    furnishings(m,d,tr)
    if K=='arrival':
        def path(t):
            p=(-9.493+1.221*t,-1.542+.513*t,2.418-.396*t)
            q=(x(t)+.254,1.809-.578*t,2.187-.057*t)
            return p,q,38.66-3.57*t,(V(p)-V((x(t)+.35,0,2.36))).length,-.144+.206*t
        camera(path,fstop=4.7,shutter=.49)
    else:
        def path(t):
            p=(3.588-1.407*t,6.816-1.384*t,2.721-.257*t)
            q=(4.202+.107*t,1.523,2.529+.011*t)
            return p,q,30.51-6.63*t,(V(p)-V((4.204,1.618-1.603*ramp(t),2.476))).length,-.113+.164*t
        camera(path,fstop=5.64,shutter=.455)



def furnishings(m,d,tr):
    if K=='arrival':
        split('38  ·  端门标牌、机电附件与线缆')
        g=Build()
        for x in [-4.672,0.,4.672,9.344,14.016,18.688]:
            g.box(x,-2.081,1.529,.501,.319,.94,m['iron'])
            g.box(x,-1.913,1.531,.466,.041,.888,d['steel'])
            g.box(x-.129,-1.887,1.563,.073,.036,.233,m['grim'])
            g.box(x+.045,-1.882,1.826,.217,.026,.081,d['band'])
            g.box(x+.052,-1.882,1.723,.183,.026,.066,d['sign'])
            for i in range(7):
                g.box(x+.038,-1.889,1.179+i*.031,.244,.016,.011,m['grim'])
            g.box(x-.271,-2.105,2.748,.148,.231,.327,d['metal'])
            g.rod((x-.346,-2.103,2.747),(x-.421,-2.103,2.747),.069,m['grim'],14)
            g.rod((x-.42,-2.103,2.747),(x-.428,-2.103,2.747),.054,m['back'] if x in [0.,14.016] else m['seal'],16)
            g.box(x-.231,-2.31,2.746,.141,.364,.144,d['steel'])
            for i in range(3):
                g.pipe([(x+.061*i,-2.024,2.),(x+.034*i,-2.024,2.214),(x+.736,-2.031,2.241+i*.072),(x+.832,-2.064,3.061),(x+.867,-2.19,3.56)],.018,m['seal'])
            if x in [0.,14.016]:
                sign('有电',(x-.464,-2.169,2.222),.216,.11,d['letter'],face='left',th=.004)
                g.box(x-.445,-2.169,2.222,.027,.276,.156,d['red'])
                g.box(x-.434,-2.269,2.222,.047,.276,.046,d['metal'])
            for z0 in (2.569,2.628,2.896):
                g.box(x-.403,-2.104,z0,.027,.199,.029,m['iron'])
        for xx in [-1.988,-2.72,-3.552,-4.384,-5.212,-6.041]:
            for y in (1.765,2.777):
                for z in (1.251,1.717,1.953):g.rod((xx,y,z),(xx,y,z+.065),.034,m['chrome'],8)
            g.box(xx,1.717,.633,.107,.121,.392,m['grim'])
        for j in range(20):
            y=1.638+.146*j
            g.box(-1.472,y,3.972,.085,.112,.027,m['seal'])
        # gradient on the end rail and decals on the far wall
        g.box(-1.477,4.134,2.251,.101,.66,.747,d['metal'])
        g.box(-1.532,4.134,2.252,.021,.587,.66,d['head'])
        g.box(-1.549,4.134,2.478,.023,.517,.138,m['red'])
        sign('禁止通行',(-1.568,4.134,2.475),.381,.087,d['print'],face='left',th=.002)
        sign('乘客止步',(-1.561,4.134,2.235),.322,.079,d['black'],face='left',th=.002)
        for j in range(5):g.box(-1.556,4.133,1.988+j*.035,.009,.377,.015,m['iron'])
        g.bake('隧道机柜、扶手与安全告示')
        return
    split('37  ·  到站客室  │  线路屏、座椅与门上标识')
    g=Build();ivory=d['white'];mm=d['metal'];black=d['black']
    amber=shade('弧形靠背  ·  聚酯黄','f6b624',.263,.021,.318)
    gold=emit('屏显黄','ffb90c',1.32)
    text=emit('发光白','fffaff',1.928)
    navy=emit('线路屏蓝底','17304b',.489)
    for x in [4.202,8.762]:
        g.box(x,-1.106,3.167,1.65,.109,.254,black)
        g.box(x,-1.045,3.161,1.579,.019,.202,navy)
        g.box(x+.609,-1.026,3.166,.314,.027,.16,d['gold'])
        sign('终点站',(x+.607,-1.005,3.166),.224,.066,text,face='back',th=.002,par=tr)
        sign('德清高铁站',(x-.106,-1.021,3.177),.601,.113,text,face='back',th=.002,par=tr)
        for j in range(3):
            g.rod((x-.548-j*.082,-1.021,3.153),(x-.548-j*.082,-1.008,3.153),.018,gold,9)
        for t in [-1,1]:
            g.box(x+t*.865,-1.221,2.465,.137,.054,1.49,ivory)
            g.box(x+t*.866,-1.188,2.697,.119,.023,.354,d['red'])
            for ii in range(4):g.box(x+t*.866,-1.169,2.591+ii*.047,.078,.009,.019,ivory)
            g.box(x+t*.779,-1.358,2.761,.074,.035,.242,d['band'])
            for i in range(15):
                z=1.241+i*.115
                g.box(x+t*.817,-1.207,z,.034,.055,.122,black)
                g.box(x+t*.818,-1.171,z,.031,.011,.058,d['band'],(0,.455,0))
            # seals and emergency door handle
            g.box(x+t*.069,-1.403,1.492,.031,.139,.766,black)
            g.box(x+t*.068,-1.385,2.237,.024,.032,.887,m['seal'])
            g.box(x+t*.073,-1.347,2.297,.096,.035,.256,ivory)
            sign('请勿倚靠',(x+t*.074,-1.324,2.235),.073,.019,d['red'],face='back',th=.001,par=tr)
            g.rod((x+t*.073,-1.326,2.351),(x+t*.073,-1.318,2.351),.032,m['red'],16)
            g.rod((x+t*.073,-1.317,2.351),(x+t*.073,-1.31,2.351),.025,ivory,16)
            g.beam((x+t*.051,-1.306,2.373),(x+t*.094,-1.306,2.329),.006,.004,m['red'])
        for j in range(7):g.box(x,-1.31+.016*j,1.119,1.751,.011,.018,d['metal'])
        for t in (-1,1):
            g.box(x+.908*t,.03,1.117,.027,2.514,.011,d['band'])
            g.box(x+t*.796,1.176,2.117,.031,.03,1.957,black)
    # Four ergonomic seat backs and integral surrounds seen through the opening.
    x0=6.482
    for j in range(6):
        x=x0+(j-2.5)*.412
        q=rr(x,1.806,.395,.481,.059,6)
        a=[(u,-1.274,v)for u,v in q]
        b0=[(u,-1.281,v)for u,v in shrink2(q,.916,.938)]
        g.join(a,b0,ivory)
        g.poly([(u,-1.264,v)for u,v in shrink2(q,.916,.931)],amber)
        for h in (.0,.02):g.box(x,-1.152,1.624+h,.385,.388,.011,amber)
        g.box(x,-.943,1.59,.404,.063,.071,ivory)
    g.box(x0,-1.172,1.542,2.593,.516,.069,ivory)
    for sd in [-1,1]:
        x=x0+sd*1.277
        g.pipe([(x,-1.296,1.968),(x,-1.23,2.081),(x,-.942,1.991),(x,-.934,1.725),(x,-1.037,1.515)],.017,mm,12)
        g.box(x,-1.148,2.193,.084,.176,1.281,ivory)
    g.box(6.352,-1.266,3.138,2.527,.078,.188,ivory)
    g.box(6.542,-1.218,3.13,1.312,.041,.121,navy)
    sign('杭德市域铁路',(6.515,-1.191,3.127),.633,.078,text,face='back',th=.001,par=tr)
    for j in range(9):
        for sd in [-1,1]:
            g.box(3.17+j*.312,.412*sd,3.381,.122,.122,.021,d['lamp'],(0,0,.779))
    g.bake('客室内饰  ·  导向与座椅',tr,.002,segments=1)

def shrink2(q,x,y):
    from coach import shrink
    return shrink(q,fx=x,fz=y)

