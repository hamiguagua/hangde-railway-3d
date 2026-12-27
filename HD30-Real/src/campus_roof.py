"""Coping joints, stains, curtainwall subdivisions and glints on the distant teaching blocks."""
from real import *
def trim(m,t):
    split('34  ·  门楼屋面、泛水与滴水槽')
    g=Build();sr=random.Random(20269135);u=sr.uniform
    mt=t['D'];stone=t['S'];cream=t['L'];iron=m['iron'];dark=m['grim'];edge=m['hub']
    cap=scan('蘑菇顶灰白压顶','b1b0ac','concrete_floor_02',2.26,.728,1.12,(.393,.61),.0021,.18)
    metal=scan('镀锌钢包边','84868a','brushed_concrete',.934,.886,1.09,(.217,.429),.00061,.521,.18)
    zinc=band(shade('校门屋脊','393d3f',.294,.352),.152,.496,8.4,.00108)
    gloss=band(shade('灰瓦薄水','57595a',.217,.532,.311),.109,.379,19.33,.00097)
    rain=shade('水迹','494a44',.303,.394,.78)
    for x,y,h,w,d in [(0.,0,12.5335,19.988,4.15),(-19.419,.067,10.1945,8.984,3.138),(19.419,.067,10.1945,8.984,3.138)]:
        count=round(w/.421);span=w/count
        # Short standing seams down to the drip edge, with an exposed cap at the ridge.
        for k in range(count):
            pos=x-w*.5+(k+.5)*span
            for sd in (-1,1):
                g.beam((pos,y,h+.263),(pos,y+sd*(d*.5-.025),h+.029),span-.005,.038,zinc if sr.random()<.82 else gloss)
                g.rod((pos-span*.503,y,h+.301),(pos-span*.503,y+sd*(d*.5-.037),h+.054),.024,mt,6)
                g.rod((pos+span*.503,y,h+.302),(pos+span*.503,y+sd*(d*.5-.04),h+.052),.013,metal,6)
        g.box(x,y,h+.295,w,.224,.094,mt)
        for i in range(1,round(w/1.5)):
            g.box(x-w*.5+i*1.5,y,h+.296,.045,.244,.111,metal)
        for s in [-1,1]:
            g.box(x,y+s*(d*.5-.037),h+.022,w-.145,.106,.086,mt)
            g.box(x,y+s*(d*.5-.087),h+.042,w-.151,.057,.067,iron)
            g.box(x,y+s*(d*.5-.012),h+.052,w-.15,.017,.096,edge)
            for j in range(1,int(w/.734)):
                x0=x-w*.5+j*.734
                g.box(x0,y+s*(d*.5-.064),h+.065,.031,.151,.026,metal)
        for s in [-1,1]:
            g.box(x+s*(w*.5-.214),y,h+.251,.119,d-.215,.127,zinc)
    for sd in [-1,1]:
        for xx,w,d,h in [(12.44,4.8,5.55,13.37),(25.74,3.66,4.28,10.89)]:
            x=sd*xx
            z=h+.765
            g.box(x,0,z+.045,w+.085,d+.068,.063,cap)
            for f in range(7):
                g.box(x,.136*d*(f-3),z+.085,w-.073,.028,.044,metal)
            for f in [-1,1]:
                g.box(x+f*w*.427,0,z+.083,.118,d-.076,.056,stone)
                g.box(x+f*w*.429,0,z+.112,.032,d-.086,.037,dark)
                for row in range(5):
                    g.box(x+(row-2)*w/5,f*(d*.5+.178),h+.983,w*.198,.213,.041,cap)
                    g.box(x+f*(w*.5+.18),(row-2)*d/5,h+.986,.219,d*.198,.039,cap)
                g.box(x+f*.414*w,0,h+.854,.15,d*.758,.055,cap)
                for j in [-1,1]:
                    g.box(x+f*(w*.5-.042),j*(d*.5-.043),h+.82,.156,.147,.053,rain)
                # Fine side seams. We keep the brick infill free from panel joints.
                count=17 if xx<20 else 14
                for j in range(1,count):
                    z0=1.05+(h-1.05)*j/count
                    for k in [-1,1]:
                        g.box(x+f*(w/2+.009),k*d*.426,z0,.019,d*.144,.014,stone)
            for j in range(9):
                x0=x+u(-w*.436,w*.433)
                g.box(x0,-d*.5-.105,h-.441,u(.006,.016),.008,u(.422,.684),t['B'])
            # Downpipe on the rear face with pipe clips; branches never cross the inscription.
            rx=x+sd*w*.369;ry=d*.5+.084
            g.rod((rx,ry,.12),(rx,ry,h-.02),.063,metal,9)
            for j in range(7):g.rod((rx,ry,.381+j*1.607),(rx,ry,.447+j*1.607),.08,edge,8)
            g.rod((rx,ry,.22),(rx,ry+.117,.103),.069,metal,9)
            for x1 in [-1,1]:
                g.box(x+x1*w*.366,-d*.5-.017,1.683,.134,.018,.051,metal)
    g.bake('压顶、灰瓦、水槽与钢板拼缝',bevel=.0039,segments=1)
    split('35  ·  教学楼窗间墙与遮阳板')
    g=Build()
    windows=[shade('百叶帘 · '+str(j),c,.48,.244,.094)for j,c in enumerate(['8a9493','6d8282','9f9e91','456171','536a76','68757c'])]
    for sd in [-1,1]:
        for x,y,n,f,d in [(65.48,91.1,22,5,22.4),(85.36,153.4,30,5,27.1)]:
            x*=sd;front=y-d*.5;ht=4.14*f
            for j in range(n):
                x1=x+(j-(n-1)*.5)*3.75
                for i in range(f):
                    z0=2.283+i*4.14
                    if sr.random()<.32:
                        w0=1.964 if i in (0,f-1)else 2.256
                        height=u(.115,1.586)
                        g.box(x1,front-.31,z0+1.206-height*.5,w0,.027,height,sr.choice(windows))
                    for k in (-1,1):g.box(x1+1.23*k,front-.309,z0,.065,.139,2.761,stone)
                g.box(x1,front-.531,ht-.226,3.716,.24,.158,t['L'])
                g.box(x1,front-.52,ht-.416,3.715,.149,.058,iron)
                if j%4==1:
                    g.rod((x1-1.669,front-.347,.132),(x1-1.669,front-.347,ht-.159),.114,t['L'],9)
            for a in (-1,0,1):
                xc=x+a*round(n/2-2)*3.75
                for i in range(f):
                    for k in (-1,0,1):
                        x1=xc+3.18*k;z0=2.113+i*4.14
                        if sr.random()<.35:
                            ht0=u(.285,1.713)
                            g.box(x1,front-1.339,z0+1.31-ht0*.5,1.916,.019,ht0,sr.choice(windows))
                        g.box(x1,front-1.37,z0-1.396,2.42,.431,.106,t['L'])
                        g.box(x1,front-1.365,z0,.074,.12,2.704,stone)
                        for v in [-1,1]:g.box(x1+v*1.029,front-1.361,z0,.072,.217,2.72,cream)
                for k in [-1,1]:
                    for i in range(1,5):
                        g.box(xc+k*(1.141*i),front-1.792,ht+.867,.064,.037,.623,mt)
    g.bake('教室百叶窗与遮阳檐口')
