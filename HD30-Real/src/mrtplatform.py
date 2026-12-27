from cinema import *
def stationhall(m,tr):
    split('30  ·  地下站台与灯箱')
    ivory=material('搪瓷钢板','f1f2ee',.31,.25,.28,.0005)
    stone=material('芝麻灰地砖','abaeae',.19,.18,.15,.002,7.6)
    paste=material('门楣 │ 明黄','ffbf14',.24,.21,.34)
    charcoal=material('门框 │ 暗灰','191c20',.26,.514,.15,.0004)
    glass=material('防夹门 │ 安全玻璃','a8c7da',.067,.96,tint='ccdbd8')
    white=emit('站台反射灯带','f7fafc',8.2);warm=emit('防夹光幕','ffa12d',2.7)
    letters=emit('导向灯箱字','edf2f9',1.65)
    green=emit('下行线路信号','69f292',2.26)
    blue=material('短车地面标线','135997',.52)
    y=1.662
    g=Build()
    g.box(54,6.76,.376,127,10.17,1.424,stone)
    g.box(54,1.792,.211,127,.062,1.64,m['con'])
    g.box(54,1.702,1.064,127,.25,.103,m['hub'])
    g.box(53,4.821,5.688,146,17.43,.325,charcoal)
    g.box(54,-2.826,2.27,149,.36,6.61,m['con'])
    g.box(54,-2.472,1.101,149,.54,.12,m['bed'])
    g.box(53,10.708,2.68,130,.21,5.54,ivory)
    for j in range(38):
        g.box(54,1.74+j*.238,4.691,127,.16,.153,ivory if j%8 else m['steel'])
    for j in [2.15,3.54,6.034,8.75]:
        g.box(52,j,4.576,128,.141,.029,white)
    for j in range(21):
        g.box(55,-2.24-.012*(j%2),1.657+.088*j,132,.044,.035,m['grim'])
    for j in range(9):
        z=1.38+j*.197
        g.rod((-20,-2.446,z),(130,-2.446,z),.042,m['iron']if j%3 else charcoal,8)
    for j in range(-2,22):
        x=5.92*j
        g.box(x,0,5.351,.153,4.985,.198,m['steel'])
        g.box(x,-2.45,2.09,.127,.245,1.842,m['hub'])
        g.box(x,-2.543,3.96,.18,.2,1.529,m['bed'])
        g.box(x,-2.388,3.815,2.773,.188,.131,m['steel'])
        g.box(x,-2.278,3.803,2.612,.055,.087,white)
    for sd in [-1,1]:g.rod((-22,sd*.111,5.142),(132,sd*.111,5.142),.012,m['wire'],7)
    g.box(53,0,5.197,151,.221,.114,m['steel'])
    for j in range(-2,17):
        x=7.93*j
        for t in (3.032,10.32):
            g.box(x,t,2.904,.852,.852,3.656,m['con'])
            for k in range(4):g.box(x,t,1.55+.851*k,.864,.864,.845,ivory)
            g.box(x,t,1.179,.902,.902,.154,m['hub'])
            g.box(x,t,3.21,.894,.906,.176,paste)
            g.box(x,t,4.419,1.33,1.33,.272,ivory)
        g.box(x,7.213,4.224,5.113,.184,.648,charcoal)
        g.box(x,7.112,3.967,5.106,.03,.041,paste)
        g.box(x,7.101,4.25,.47,.032,.47,paste)
        g.box(x,10.507,2.657,5.9,.072,1.92,m['board'])
    g.bake('站台结构与灯箱')
    for i,x in enumerate((-3.0,4.93,12.86,20.79,28.72)):
        sculpt('十号线','10',(x+3,7.071,4.235),.337,charcoal,'arialbd.ttf')
        sculpt('地铁站导向','黄龙体育中心',(x+1.605,7.083,4.26),.437,letters)
        sculpt('地铁站导向','10 号线',(x+4.309,7.083,4.27),.344,letters)
    # Glass platform screen doors aligned to the four car formation.
    doors=[4.202+i*4.56 for i in range(5)]+[26.352+c*22.8+i*4.56 for c in (0,1)for i in range(5)]+sorted(93.744-(4.202+i*4.56)for i in range(5))
    g=Build()
    for i,x in enumerate(doors):
        a=doors[i-1]+.952 if i else -1.56
        l=x-.952
        for x0,x1 in [(a,l),(l,x),(x,x+.952)]:
            w=x1-x0;mid=.5*(x1+x0)
            if w<=0:continue
            g.box(mid,y,2.276,w-.046,.017,2.258,glass)
            g.box(x0,y,2.256,.068,.112,2.24,charcoal)
            g.box(x0,y-.063,2.259,.053,.023,2.213,m['hub'])
            g.box(mid,y,1.231,w,.063,.215,m['steel'])
            g.box(mid,y-.017,2.329,w,.035,.059,ivory)
            for j in range(4):
                g.box(mid+(j-1.5)*.106,y-.042,2.483,.071,.019,.023,warm)
            g.box(mid,y,3.446,w-.017,.158,.124,charcoal)
            g.box(mid,y,3.631,w,.198,.253,paste)
            g.box(mid,y,3.855,w-.017,.246,.192,m['hub'])
            g.box(mid,y,4.298,w-.019,.131,.703,m['bed'])
            for k in range(6):g.box(mid,y-.055,4.048+.093*k,w-.025,.053,.046,m['iron'])
            if x0!=a:
                g.box(mid,y+.486,1.109,w,.511,.012,blue)
                g.box(mid,y+.747,1.107,w,.08,.013,paste)
        g.box(x,y-.115,3.601,.475,.031,.208,charcoal)
        g.box(x,y-.129,3.755,.268,.018,.047,green)
        g.box(x,y-.02,1.125,1.926,.172,.028,m['chrome'])
        g.box(x,2.026,4.422,3.988,.395,.105,white)
        g.box(x,1.986,3.643,4.316,.469,.193,white)
        g.box(x+.911,1.424,2.942,.049,.278,.078,m['steel'])
        g.box(x+.911,1.502,3.567,.064,.24,.141,m['iron'])
    g.bake('屏蔽门 │ 密封条与蓝色候车线')
    for i in range(6):
        x=doors[i]
        sculpt('滑门编号',('%02d'%(i+1)),(x,y-.136,3.599),.193,letters,'arialbd.ttf')
        sculpt('屏蔽门安全标识','请勿倚靠车门',(x+.431,y-.07,2.333),.066,charcoal)
    g=Build();g.box(-1.512,3.256,2.635,.16,3.092,3.213,ivory)
    g.box(-1.61,2.971,2.714,.11,1.974,2.472,m['steel'])
    g.box(-1.685,2.981,2.714,.052,1.877,2.398,m['board'])
    g.box(-1.728,2.975,3.213,.05,1.876,1.016,paste)
    g.box(-1.761,2.976,2.048,.013,1.871,.033,white)
    g.box(-1.715,2.966,4.069,.173,2.05,.12,white)
    g.bake('短车候车标志')
    q=(pi/2,0,-pi/2)
    for tx,h,sz,clr,ff in [('10',3.281,.931,charcoal,'arialbd.ttf'),('黄龙体育中心',2.473,.339,letters,'msyhbd.ttc'),('四节编组',1.842,.281,letters,'msyhbd.ttc')]:
        sculpt('候车区标识',tx,(-1.793,2.975,h),sz,clr,ff,orient=q,maxw=1.678)
    split('35  ·  站台照明')
    for x in range(-9,65,6):
        light('站台灯带',(x,4.35,4.43),378,'fff9ef',5.882,(x,3.,1.),1.92)
        light('列车迎光',(x,.847,4.826),157,'c4e4ff',5.55,(x,-.54,1.),.78)
        light('检修灯',(x,-2.283,3.625),141,'e7f4ff',3.196,(x+.39,.751,1.964),.38)
    light('标识照明',(-3.12,2.609,4.05),48,'fff9e5',1.25,(-1.8,2.891,2.38),.422)
    tr.animation_data_clear()
    for f in (A-1,Z+1):
        dx=.324+(Z-f)*6.64/25.
        tr.location.x=dx;tr.keyframe_insert(data_path='location',index=0,frame=f)
        for wh in b.data.objects:
            if '轮半径'in wh:
                if f==A-1:wh.animation_data_clear()
                wh.rotation_euler.y=(dx/wh['轮半径'])*(1 if wh.parent.rotation_euler.z<1. else -1)
                wh.keyframe_insert(data_path='rotation_euler',index=1,frame=f)
                linear(wh)
    tr['试镜速度 km/h']=6.64*3.6;linear(tr)
    scene.cycles.samples=40
    expo(.008)
    camera(lambda t:((-8.682-.62*t,-1.813+.34*t,2.208-.481*t),(11.1-10.8*t,2.313-1.84*t,1.767),47.05-12*t,22.95-13.42*t),None,4.51,shutter=.39)
