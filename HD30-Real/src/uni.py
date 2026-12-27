from outdoors import *
from roads import carlib
u=rnd.uniform
def gate(m,t):
    split('10  ·  莫干山校区正门')
    limestone=t['L'];brick=t['B'];stone=t['S'];roof=t['R'];deep=t['D']
    beacon=material('校名金属','edeeea',.235,.739,.299,em=.229)
    grout=material('石缝','8b8880',.527)
    g=Build()
    # Chiselled stone cladding is modelled with individual panels and returns.
    def ashlar(x,y,z,w,d,h,rows,cols):
        g.box(x,y,z,w-.024,d-(.021 if opt('life','')=='take2' else .045),h-.018,grout)
        for i in range(cols):
            for j in range(rows):
                g.box(x+w*((i+.5)/cols-.5),y,z+h*((j+.5)/rows-.5),w/cols-.012,d,h/rows-.011,rnd.choice(t['LC']))
    def crown(x,y,z,w,d):
        for j,(ext,h,c)in enumerate([(.19,.148,limestone),(.244,.092,stone),(.286,.257,limestone),(.419,.162,limestone),(.49,.078,deep)]):
            g.box(x,y,z+h*.5,w+ext,d+ext,h,c);z+=h
    def tower(x,y,h,w,d,main):
        g.box(x,y,.51,w+.178,d+.179,1.02,stone)
        g.box(x,y,1.005,w+.244,d+.251,.101,limestone)
        ashlar(x,y,(h+1.05)*.5,w,d,h-1.05,17 if main else 14,5)
        g.box(x,y,h+.725,w+.412,d+.414,.089,limestone)
        for sd in [-1,1]:
            g.box(x+sd*(w*.5+.162),y,h+.841,.174,d+.423,.273,limestone)
            g.box(x,y+sd*(d*.5+.163),h+.84,w+.517,.177,.281,limestone)
        g.box(x,y,h-1.413,w+.155,d+.155,.103,stone)
        crown(x,y,h,w,d)
        hn=h-3.034;z=1.27+hn*.5
        for sd in (-1,1):
            r=y+sd*(d*.5+.048)
            g.box(x,r,z,w*.671,.108,hn,brick)
            g.box(x,r,h-.684,w*.655,.107,1.013,brick)
            g.box(x+sd*(w*.5+.022),y,z,.061,d*.691,hn,brick)
            g.box(x+sd*(w*.5+.053),y,h-.633,.129,d*.683,1.089,brick)
            for i in [-1,1]:
                g.box(x+i*w*.257,r+sd*.166,z,.213,.266,hn-.709,limestone)
                g.box(x,r+sd*.166,z+i*(hn*.5-.429),w*.556,.265,.227,limestone)
                g.box(x+i*w*.198,r+sd*.086,h-.674,.119,.12,1.073,limestone)
        for a in [-1,1]:
            for c in [-1,1]:
                g.box(x+a*(w*.5-.269),y+c*(d*.5-.268),h-.643,.716,.712,1.244,limestone)
    for sd in (-1,1):
        tower(sd*12.44,0.,13.37,4.8,5.55,True)
        tower(sd*25.74,0.,10.89,3.66,4.28,False)
    def linkgate(x,y,z,w,d,h,nn):
        ashlar(x,y,z+.751,w,d,1.502,2,int(w/1.526))
        g.box(x,y,z+h*.51,w,d-.131,h*.861,brick)
        for sd in (-1,1):
            g.box(x+sd*w*.48,y,z-1.347,w*.041,d,2.694,limestone)
            g.box(x+sd*w*.46,y,z-.137,.115,d+.031,.277,stone)
        ashlar(x,y,z+h-.473,w,d,.951,2,int(w/1.529))
        crown(x,y,z+h,w,d)
        g.box(x,y,z+h+.861,w,d-.396,.412,roof)
        cap=1.967
        for i in range(nn):
            g.box(x-w*.5+(i+.5)*w/nn,y,z+h+1.291,.122,d-.634,1.343,deep)
        g.box(x,y,z+h+1.186,w,d-.906,1.421,deep)
        g.box(x,y,z+h+cap-(.071 if opt('life','')=='take2' else 0.),w,d-(.935 if opt('life','')=='take2' else .566),.063,deep)
        for j in [-1,1]:
            g.box(x,y+j*(d/2-.287),z+h+.992,w,.049,.062,deep)
    linkgate(0.,0.,6.347,20.543,4.716,4.188,79)
    for sd in (-1,1):
        linkgate(sd*19.419,.067,4.726,9.471,3.704,3.47,34)
        g.box(sd*17.987,.052,.399,.259,5.111,.804,deep)
        for j in range(-4,4):g.box(sd*17.987,.6*j,.73,.266,.195,.087,stone)
        for k in [-1,1]:
            g.box(sd*19.265,k*1.86,.166,8.977,.187,.321,m['iron'])
            for i in range(41):
                g.box(sd*19.265-4.39+i*.221,k*1.86,.91,.056,.071,1.52,m['chrome'])
            g.box(sd*19.265,k*1.86,1.523,8.977,.06,.071,m['hub'])
    g.bake('主门 · 四塔楼、檐线、花岗石与红砖墙',bevel=.0117,segments=2)
    g=Build()
    for sd in [-1,1]:
        for j in range(16):
            x=sd*(9.001-j*.177)
            g.box(x,0.,.757,.053,.605,1.412,m['chrome'])
            g.box(x,.021,1.479,.129,.624,.061,m['steel'])
            g.rod((x,-.232,.083),(x,-.274,.083),.077,m['void'],12)
        g.box(sd*6.134,0,.817,.415,.716,1.56,m['iron'])
        g.box(sd*6.14,-.37,1.125,.319,.052,.427,m['mask'])
        g.box(sd*6.14,-.391,1.321,.221,.032,.024,m['back'])

    g.bake('入口门禁 · 伸缩闸门与防撞柱',bevel=.008)
    from engrave import crest
    split('11  ·  浙工大校名  │  拉丝不锈钢字与背栓')
    backing=material('字背','393938',.253,.81)
    g=Build()
    for j,c in enumerate('浙江工业大学'):
        x=(j-2.5)*2.124
        w,h,offset=1.015,1.015,0
        for y,th,mat in [(-2.329,.055,backing),(-2.367,.022,beacon)]:
            crest('门'+c,(x,y,8.711+offset),w,h,mat,th,.0034,'校名')
        for xx in [-.13,.131]:
            g.rod((x+xx,-2.277,8.724),(x+xx,-2.319,8.724),.018,backing,10)
    g.bake('紧固栓')
def faculty(m,t):
    split('20  ·  红砖教学组团')
    lime=t['L'];brick=t['B'];stone=t['S'];roof=t['R'];shale=t['D'];glass=t['gl']
    g=Build()
    def hip(x,y,h,w,d):
        g.box(x,y,h,w+.735,d+.834,.316,lime)
        g.box(x,y,h+.217,w+.984,d+1.107,.18,shale)
        g.box(x,y,h+2.243,w-d+.31,.421,.297,roof)
        for sd in (-1,1):
            g.poly([(x-w*.5-.42,y+(d*.5+.412)*sd,h+.29),(x+w*.5+.42,y+(d*.5+.412)*sd,h+.29),(x+(w-d)*.5,y,h+2.311),(x-(w-d)*.5,y,h+2.311)],roof)
            g.poly([(x+sd*(w*.5+.45),y-d*.5-.412,h+.29),(x+sd*(w*.5+.45),y+d*.5+.412,h+.29),(x+sd*(w-d)*.5,y,h+2.311)],roof)
            for a in [-1,1]:
                g.rod((x+sd*(w*.5+.412),y+(d*.5+.412)*a,h+.29),(x+sd*(w-d)*.5,y,h+2.311),.143,stone)
    def block(x,y,n,f,d=22.4):
        w=n*3.75;h=f*4.14
        g.box(x,y,h*.5,w,d,h,brick)
        for z,rh,k,mt in [(2.075,4.15,.291,lime),(4.263,.28,.377,lime),(h-2.096,4.192,.303,lime),(h-4.176,.322,.646,lime),(h-.482,.316,.524,stone)]:
            g.box(x,y,z,w+k,d+k,rh,mt)
        hip(x,y,h,w,d)
        for j in range(n):
            X=x+(j-(n-1)*.5)*3.75
            for sd in (-1,1):
                g.box(X-1.738,y+sd*(d*.5+.121),h*.5,.592,.388,h-.46,lime if j%7==0 else brick)
                for i in range(f):
                    z=2.283+i*4.14
                    w0=2.043 if i in (0,f-1)else 2.374
                    g.box(X,y+sd*(d*.5+.172),z,w0+.222,.217,2.794,shale)
                    g.box(X,y+sd*(d*.5+.266),z,w0,.051,2.577,rnd.choice(glass))
                    g.box(X,y+sd*(d*.5+.297),z+.665,w0,.066,.073,t['S'])
                    g.box(X,y+sd*(d*.5+.299),z,.081,.074,2.606,t['S'])
                    g.box(X,y+sd*(d*.5+.262),z-1.445,w0+.292,.431,.149,lime)
        for sd in (-1,1):
            for j in range(5):
                Y=y+(j-2)*3.441
                for i in range(1,f-1):
                    g.box(x+sd*(w*.5+.189),Y,2.162+i*4.14,.083,2.119,2.725,rnd.choice(glass))
            for j in [-1,0,1]:
                X=x+j*round(n/2-2)*3.75
                y0=y+sd*(d*.5+.61)
                g.box(X,y0,h*.5,11.603,1.242,h,lime if j==0 else brick)
                g.box(X,y0+sd*.368,h-3.711,12.121,1.537,.29,lime)
                g.box(X,y0,h+.151,12.312,2.119,.286,lime)
                g.poly([(X-6.33,y0+sd*1.152,h+.19),(X+6.33,y0+sd*1.152,h+.19),(X,y0+sd*1.152,h+2.778)],brick)
                for a in (-1,1):
                    g.beam((X+a*6.32,y0+sd*1.24,h+.078),(X,y0+sd*1.24,h+2.739),.473,.477,lime)
                for i in range(0,f):
                    for k in (-1,0,1):
                        g.box(X+3.18*k,y0+sd*.656,2.113+i*4.14,1.986,.136,2.767,rnd.choice(glass))
                        g.box(X+3.18*k,y0+sd*.742,2.651+i*4.14,2.101,.078,.121,stone)
                        g.box(X+3.18*k,y0+sd*.742,2.133+i*4.14,.097,.081,2.782,stone)
                        g.box(X+3.18*k,y0+sd*.768,.65+i*4.14,2.47,.296,.15,lime)
                        g.box(X+3.18*k,y0+sd*.768,3.617+i*4.14,2.39,.26,.119,lime)
        for a in [-1,1]:
            for sd in [-1,1]:g.box(x+a*(w*.5-.27),y+sd*(d*.5-.38),h*.5,1.36,1.312,h,lime)
    for sd in (-1,1):
        block(sd*65.48,91.1,22,5)
        block(sd*85.36,153.4,30,5,27.1)
        block(sd*182.8,89.,28,4,24.)
        block(sd*159.89,221.86,32,6,29.)
        block(sd*91.6,321.,20,5,22.)
    g.bake('教学楼连廊、山花与分格窗')
    split('21  ·  校园中轴尽端图书馆')
    g=Build()
    y=296
    g.box(0,y,16.75,111,55,33.5,lime)
    g.box(0,y,31.27,113,56.31,.737,lime)
    for z in [4.324,26.37,32.252,33.548]:
        g.box(0,y,z,114,56,.649,lime)
        g.box(0,y,z-.632,113,56,.127,stone)
    g.box(0,y-27.111,15.211,67,2.21,21.332,glass[2])
    for j in range(-21,22):g.box(j*1.55,y-28.283,15.12,.139,.23,21.67,shale)
    for i in range(3):g.box(0,y-28.327,10.411+5.131*i,66.87,.157,.176,shale)
    for a in [-1,1]:
        for j in range(4):
            g.box(a*(19.381+4.039*j),y-29.782,15.276,1.487,5.3,21.551,lime)
            for i in range(6):
                g.box(a*(38.101+4.519*j),y-27.77,5.087+3.819*i,2.67,2.527,3.067,rnd.choice(glass))
        g.box(a*44.274,y-27.894,26.816,22.673,4.892,1.21,lime)
        g.box(a*14.913,y-31.345,8.967,2.916,5.342,9.121,lime)
    g.box(0,y-31.345,13.237,31.563,5.342,2.014,lime)
    g.box(0,y-29.877,26.353,68,5.483,1.691,lime)
    for j in range(-10,11):g.box(j*4.838,y-27.532,29.879,2.118,1.,2.564,rnd.choice(glass))
    for j in range(-12,13):g.box(j*2.334,y-30.606,7.221,.149,6.031,5.677,shale)
    for j in range(26):g.box(0,y-35.-j*.519,4.337-.166*j,41,.535,.31,stone)
    g.bake('图书馆 · 通高幕墙与石阶')
def land(m,t,tree):
    split('29  ·  门前广场和杏林大道')
    green=material('草坪','748637',.77,micro=.044)
    rampfield(green,[(.242,'475429'),(.463,'677334'),(.682,'93a146'),(.81,'857b41')],.229,(.76,1.032,2),.639,.3)
    red=material('花岗岩','b29285',.479,.023,.134,.0031,3.5)
    lime=t['L'];stone=t['S'];brick=t['B']
    tar=material('柏油','555552',.662,micro=.007,noise=4.5)
    g=Build()
    g.box(0,180,-1.643,1200,520,2.18,green)
    g.box(0,-.25,-.351,642,61,.532,green)
    g.box(0,166,-.351,642,224,.532,green)
    g.box(0,42,-.114,42,25,.17,stone)
    g.box(0,127,-.351,36,204,.267,t['S'])
    g.box(0,151,-.119,21,254,.197,red)
    g.box(0,160,-.052,19.807,275,.117,material('大道拼花','c6b6a8',.537,.049,.077,.0096,4.13))
    g.box(0,6,-.275,76,15,.47,stone)
    g.box(0,18,-.271,332,12,.419,tar)
    g.box(0,18,-.060,254,.109,.0034,m['mark'])
    for sd in (-1,1):
        for j in range(-16,17):
            g.box(j*6.8,18+sd*4.47,-.060,4.1,.12,.0034,lime)
        for j in range(6):
            for i in range(8):g.box(sd*(14.+3.07*j),13.85+i*1.346,-.06,1.94,.564,.0032,lime)
        g.box(sd*22.374,137,-.22,4.738,220,.431,t['LC'][0])
        g.box(sd*11.8,133,.11,2.948,214,.46,green)
        for s in [-1,1]:g.box(sd*(11.8+s*1.451),133,.182,.179,214,.472,stone)
    for y in [62.9,128.4,198.7]:
        g.box(0,y,-.152,363,12.08,.353,stone)
        g.box(0,y,-.123,364,9.363,.32,tar)
    g.box(0,-31.,-.336,201,62,.507,green)
    g.box(0,-24.,-.11,63,51,.151,stone)
    tiles=[material('磨光石板 '+str(i),c,.342,.017,.128,.0022,2.51)for i,c in enumerate(['ccbfab','e2dccb','bcbbad','b2aca2','c0bbb0','ece3da'])]
    for i in range(-23,24):
        for j in range(-28,6):
            x=i*1.283;y=j*1.397
            mt=rnd.choice(tiles[2:5]) if abs(i)<8 else rnd.choice(tiles)
            if abs(i)in [8,9]or abs(i)<9 and (abs(i)%3==2):mt=t['S'] if abs(i)!=9 else red
            if abs(i)>9:mt=rnd.choice(tiles[-2:]) if j%5 in (0,1) or abs(i)<13 else red
            g.box(x,y,-.031,1.276,1.39,.065,mt)
    g.box(0,-.438,.038,55,.129,.081,m['steel'])
    for j in range(60):
        g.box(0,23.91+3.234*j,.016,19.703,.064,.026,stone)
    for j in [-9,-8,8,9]:
        g.box(j,110,.017,.148,169,.034,stone)
    for i in range(12):
        g.box(0,32+13.5*i,.015,18.98,.287,.034,stone)
    for sd in [-1,1]:
        g.box(sd*45.582,-17.82,-.213,24.783,34,.258,tar)
        for k in range(9):g.box(sd*(34.22+2.812*k),-9.521,-.054,.089,6.297,.061,stone)
        g.box(sd*31.78,-18.,-.017,3.67,36,.236,green)
        g.box(sd*31.78,3.5,-.014,3.67,7,.264,green)
        for s in [-1,1]:
            g.box(sd*(31.78+s*1.81),-15,.085,.168,43,.25,stone)
    g.bake('广场拼花、路缘石与树池')
    park=carlib(m)
    for sd in [-1,1]:
        for j in range(8):
            if rnd.random()<.8:park(sd*(35.623+2.812*j),-9.84,-.072,0 if j%2 else pi,rnd.choice([0,0,1,3,5,4,6]))

        park(sd*57.,18.+2.1*sd,-.072,sd*pi/2,1,7.92)
        if sd<0 and opt('life','')=='take2':
            from commuter import sedan
            sedan(m)
        else:park(46.2 if sd==1 else -16.92,18.+2.1*sd,-.072,sd*pi/2,0 if sd>0 else 3,6.78)
    split('30  ·  林荫步道与路灯')
    g=Build()
    lamp=material('路灯罩','eff2df',.457,.082,em=.29)
    for sd in [-1,1]:
        for j in range(17):
            x=sd*10.536;y=27.08+12.27*j
            if 56.<y<69. or 123.<y<134.:continue
            g.rod((x,y,0),(x,y,.842),.14,t['D'],12,.082)
            g.rod((x,y,.842),(x,y,4.391),.063,t['D'],12,.041)
            g.rod((x,y,4.391),(x,y,4.856),.163,lamp,12,.286)
            g.rod((x,y,4.856),(x,y,4.984),.343,t['D'],12,.065)
        for j in range(34):
            y=26.521+6.07*j
            if 56.<y<69 or 123<y<134:continue
            tree(sd*12.118+u(-.352,.35),y+u(-.49,.386),.113,u(6.61,10.32),u(.502,.947),j<15)
            tree(sd*17.74+u(-.66,.78),y+u(-1.1,1.1),-.112,u(5.921,9.011),u(.791,1.143))
        for j in range(61):
            x=sd*(23.+j*3.683)
            tree(x+u(-.56,1.31),28+u(-2.621,2.837),-.208,u(6.124,10.641),u(.613,1.27),j<17)
            tree(x+u(-.98,1.05),71.8+u(-2.592,1.26),-.117,u(6.234,10.113),u(.641,1.221))
        for j in range(9):tree(sd*(31.814+u(-.51,.51)),4.72-5.672*j,.131,u(6.34,10.88),.957,True)
        for j in range(116):
            x=u(26.,142.)
            yy=u(-1.688,11.822)
            if x<33:continue
            tree(sd*x,yy,-.345,u(2.456,10.32),u(.713,1.63),x<53)
        for j in range(100):
            x=u(27.8,166.);yy=u(31.,55.)
            tree(sd*x,yy,-.113,u(2.24,9.621),u(.913,1.63),x<52)
    g.bake('步道庭院灯')
    for i in range(1257):
        x=u(-410.,410.);y=u(220.,473.)
        if abs(x)<54 and y<325:continue
        tree(x,y,-.893,u(4.812,22.219),u(.783,1.58))
    water('校河与岸线',-.155,235,'3c6c7a',True,.59,.758,.123)
    g=Build()
    for sd in (-1,1):
        g.box(sd*76.158,42,-1.23,107.012,23,1.732,m['bed'])
        g.box(sd*22.07,42,-.253,1.658,23,.576,stone)
        for j in range(26):g.box(sd*(28.+4.214*j),30.19,-.079,4.006,.361,.362,stone)
    g.bake('护岸与水庭')
