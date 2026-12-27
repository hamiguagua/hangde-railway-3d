from cinema import *
def carlib(m):
    split('48  ·  城市车流')
    win=material('车窗玻璃','172535',.18,.68,.31)
    wheel=material('轿车轮胎','181b1f',.775)
    strip=emit('制动灯','ca2413',.671)
    from real import band,shade
    plate=shade('小客车蓝牌','1d4780',.293,.214)
    tireband=shade('汽车轮毂阴影','30333a',.503,.34)
    rubber=shade('汽车轮眉','171718',.387,.049)
    edge=shade('镀铬压条','c5c4c2',.267,.817)
    bright=emit('日间行车灯','edfcff',1.936)
    styles=[]
    for i,pigment in enumerate(['ebeee8','dedddc','273549','14191c','939897','881b19','162635']):
        paint=material('烤漆车身',pigment,.24,.41,.42)
        g=Build()
        for j,(w,front,back,z)in enumerate([(.865,-2.08,2.071,.187),(.919,-2.236,2.24,.344),(.952,-2.211,2.239,.704),(.923,-2.171,1.955,.914),(.91,-1.711,1.253,.996),(.731,-1.115,.433,1.443),(.636,-.939,.287,1.491)]):
            if i in [1,2,4]and j>=4:back-=.513;z+=.136
            y1,y2=front,back
            r=[(-w,y1+.321,z),(-w+.144,y1+.061,z),(0,y1,z),(.749*w,y1+.031,z),(w,y1+.246,z),(w,y2-.209,z),(.763*w,y2+.026,z),(0,y2+.095,z),(-w+.18,y2,z),(-w,y2-.181,z)]
            if j:g.join(prev,r,win if j==5 else paint,True,True)
            else:g.poly(r,wheel)
            prev=r
        g.poly(r,paint)
        for sd in [-1,1]:
            for k in [-1,1]:
                g.rod((sd*.846,k*1.461,.36),(sd*.972,k*1.461,.36),.348,wheel,16)
                g.rod((sd*.973,k*1.461,.36),(sd*.981,k*1.461,.36),.237,edge,24)
                g.rod((sd*.981,k*1.461,.36),(sd*.982,k*1.461,.36),.206,tireband,24)
                g.rod((sd*.982,k*1.461,.36),(sd*.992,k*1.461,.36),.07,m['steel'],12)
                for a in range(9):
                    c=a*pi*2/9
                    g.beam((sd*.985,k*1.461+.058*sin(c),.36+.058*cos(c)),(sd*.985,k*1.461+.219*sin(c-.18),.36+.219*cos(c-.18)),.014,.041,m['steel'])
                g.box(sd*.699,k*2.19,.657,.391,.112,.122,rubber)
                g.box(sd*.684,k*2.221,.657,.39,.079,.096,strip if k<0 else bright)
                g.beam((sd*.819,k*2.199,.679),(sd*.94,k*1.827,.733),.059,.038,strip if k<0 else bright)
                g.box(sd*.966,k*.77,.736,.027,.179,.033,edge)
                w=-1.056 if k<0 else 1.031
                g.beam((sd*.916,w,.925),(sd*.94,w+.051,.357),.014,.017,rubber)
            g.box(sd*.948,.012,.315,.057,2.178,.051,rubber)
            g.box(sd*.952,.005,.397,.037,2.142,.018,edge)
            g.beam((sd*.939,-.31,.931),(sd*.967,-.293,.311),.018,.014,rubber)
            g.beam((sd*.915,-1.623,.935),(sd*.918,1.065,.94),.021,.034,edge)
            g.box(sd*.961,.778,1.004,.157,.081,.073,rubber)
            g.beam((sd*.92,-.27,.93),(sd*.726,-.34,1.461),.075,.075,paint)
            g.box(sd*.996,.677,1.016,.19,.185,.111,paint)
        g.box(0,2.332,.59,1.083,.098,.267,rubber)
        for j in range(4):g.box(0,2.391,.509+j*.056,1.044,.017,.018,m['steel'])
        for k in (-1,1):
            y=2.418 if k>0 else -2.264
            g.box(0,y,.483,.464,.059,.161,m['seal'])
            g.box(0,y+k*.032,.483,.443,.019,.14,plate)
            for j in range(7):g.box(.055*(j-3),y+k*.044,.49,.022,.008,.071,m['shell'])
        styles.append(g.bake('街道车辆',linkall=False))
    def park(x,y,z,rot=0,k=0,speed=0):
        o=instance(styles[k%7],'路面车辆',(x,y,z+.005),None,rot)
        if speed:
            filmcurve(o,'location',[(A,(x,y,z)),(Z,(x-sin(rot)*speed*(Z-A)/25,y+cos(rot)*speed*(Z-A)/25,z))])
        return o
    return park
