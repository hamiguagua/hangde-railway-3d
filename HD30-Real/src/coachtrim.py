from real import *
def fittings(m,g,c,sd,white,ivory,steel,seal,alloy,yellow,red,pale):
    # Linked recessed covers, running screen and grab poles.
    glass=band(shade('液晶屏  ·  '+str(sd),'192739',.139,.466,.377),.066,.207,1.286,.00094)
    screen=material('站点灯箱 '+str(sd),'93abc9',.22,.135,.19,em=.502)
    warning=shade('安全丝印'+str(sd),'af3025',.412)
    green=shade('安全疏散'+str(sd),'217862',.514)
    grey=shade('镶嵌'+str(sd),'95a09e',.48,.124)
    for k in [-1,1]:
        for xx in [k*.49,k*.96]:
            g.box(xx,sd*1.018,2.246,.007,.216,.021,alloy)
        g.box(k*1.412,sd*.982,2.249,.012,.328,.023,grey)
        g.box(k*1.443,sd*1.207,1.016,.009,.055,1.98,alloy)
        g.box(k*1.385,sd*1.154,1.978,.081,.023,.013,alloy)
        g.box(k*1.369,sd*1.158,.32,.121,.016,.012,alloy)
        for z in [.36,.971,1.928]:
            g.rod((k*1.378,sd*1.162,z),(k*1.378,sd*1.151,z),.011,alloy,8)
            g.rod((k*1.378,sd*1.151,z),(k*1.378,sd*1.147,z),.004,seal,6)
        for j in range(9):
            g.box(k*(1.478+j*.088),sd*1.26,.021,.014,.192,.017,alloy)
        g.box(k*1.813,sd*1.413,2.004,.656,.094,.04,alloy)
        for dz in [.318,.401,.462]:
            g.box(k*2.206,sd*1.361,dz,.013,.021,.051,alloy)
        if k<0:
            g.box(k*1.351,sd*1.15,1.686,.096,.02,.068,seal)
            g.box(k*1.35,sd*1.132,1.691,.071,.012,.032,red)
            for j in range(3):g.box(k*1.349,sd*1.139,1.773+j*.021,.069,.021,.007,white)
        for xx in [1.22,1.284]:
            for z in [.67,1.476]:g.rod((k*xx,sd*1.129,z),(k*xx+.024,sd*1.129,z),.019,steel,10)
        g.rod((k*1.108,sd*.658,2.238),(k*1.108,sd*.658,2.299),.035,alloy,12,.042)
        g.rod((k*1.108,sd*.658,2.273),(k*1.108,sd*.658,2.299),.041,steel,14,.054)
        for z in [2.039,2.086]:
            g.rod((k*1.108,sd*.658,z),(k*1.108,sd*.658,z+.013),.034,seal,12)
        # Advertising frames and regulatory pictograms above each bay.
        mat=green if k>0 else warning
        rx=M.Rotation(sd*1.092,3,'X')
        def at(x,w,z):
            return V((x,sd*1.168,2.15))+rx@V((0.,sd*w,z))
        g.box(*at(k*.986,-.001,0),.51,.007,.194,white,rx)
        for a in range(4):
            x=k*(.844+.092*a)
            z=.008
            g.rod(at(x,-.006,z),at(x,-.007,z),.0341,mat,21)
            g.rod(at(x,-.0071,z),at(x,-.008,z),.0283,white,21)
            g.rod(at(x-.024,-.01,z+.021),at(x+.024,-.01,z-.019),.003,mat)
            if a==0:
                g.rod(at(x,-.0095,z+.012),at(x,-.012,z+.012),.004,seal,8)
                g.rod(at(x,-.0095,z-.013),at(x,-.0095,z+.006),.0035,seal,8)
            if a==1:g.box(*at(x,-.0093,z),.012,.002,.029,seal,rx)
            if a==2:
                for k1 in [-1,1]:g.box(*at(x+k1*.008,-.0097,z),.004,.002,.024,seal,rx)
            if a==3:g.box(*at(x,-.0095,z),.022,.003,.017,seal,rx)
            for ij in range(4):g.box(*at(x+.011*(ij-1.5),-.01,-.041),.008,.002,.007,mat,rx)
        g.box(*at(k*.982,-.009,-.064),.396,.002,.014,mat,rx)
        rx=M.Rotation(sd*.584,3,'X')
        g.box(k*.498,sd*1.101,2.128,.339,.017,.133,green if k==1 else ivory,rx)
        if k>0:
            for j in range(7):g.box(k*(.389+j*.037),sd*1.087,2.119,.018,.012,.047,white,rx)
        else:
            g.box(k*.543,sd*1.089,2.122,.075,.021,.081,red,rx)
            for j in range(6):g.box(k*.457,sd*(1.074+.008*j),2.144-.012*j,.079,.009,.004,seal,rx)
    # Meter-width automatic passenger information display above the opening, centred over the moving leaves.
    rx=M.Rotation(sd*.681,3,'X')
    def part(dx,dy,dz,w,h,q,mt):
        x,y,z=rx@V((dx,sd*dy,dz))
        g.box(2.28+x,sd*1.121+y,2.1+z,w,h,q,mt,rx)
    part(0,0,0,1.365,.149,.257,glass)
    part(0,-.077,-.005,1.296,.008,.198,screen)
    part(.0,-.085,-.011,1.244,.003,.012,yellow)
    for j in range(21):
        x=(j-10)*.0597
        part(x,-.089,-.012,.019,.004,.019,seal)
        part(x,-.092,-.012,.013,.003,.013,white)
        for k in range(3+j%3):
            part(x,-.089,.014+.012*k,.015,.004,.006,seal)
    part(-.491,-.088,-.062,.219,.003,.036,green)
    part(.48,-.089,-.062,.239,.003,.036,pale)
    part(-.762,-.011,.031,.122,.036,.056,ivory)
    part(-.762,-.035,.031,.102,.019,.026,m['red'])
    # Stainless window ledges, double USB outlets and small panel returns.
    g.box(0,sd*1.317,.917,2.107,.091,.044,white)
    g.box(0,sd*1.253,.312,2.35,.149,.199,grey)
    for k in range(3):
        x=-.831+k*.832
        g.box(x,sd*1.261,.89,.139,.022,.043,grey)
        g.box(x,sd*1.244,.886,.086,.017,.032,seal)
        g.box(x+.019,sd*1.233,.886,.026,.012,.013,steel)
        g.box(x-.021,sd*1.231,.886,.024,.012,.01,alloy)
    g.box(2.277,sd*.489,.002,.039,.947,.004,grey)
    for j in range(6):
        g.box(2.15,sd*(1.212+j*.024),.018,.257,.011,.009,steel)
    g.box(2.279,sd*1.083,.005,1.676,.035,.013,yellow)
    for k in range(5):
        x=k*1.14-2.277
        g.box(x,sd*.259,2.344,.004,.524,.008,grey)
    g.rod((0,0,.066),(0,0,.073),.032,seal,12)
    g.rod((0,0,2.298),(0,0,2.337),.041,alloy,12,.058)
    g.rod((0,0,2.337),(0,0,2.345),.069,steel,14)

def wayfinding(m,ivory,steel,red,darkred):
    split('12B  ·  客室安全告示和扶手标志')
    # Lettering sits on the physical doors. Distant cars use mesh instances of each glyph.
    text=shade('警语白字','eeeede',.384)
    ink=shade('中文印字','912524',.481)
    center=shade('浅灰门板','f2f4f1',.267,.177,.224)
    grey=shade('窗带银灰','aaa59c',.238,.482)
    g=Build()
    for sd in [-1,1]:
        face='front' if sd==1 else 'back'
        for j,x in enumerate([2.183,2.377]):
            for a,s in [(j,['请勿倚靠','小心夹手'][j])]:
                for i,char in enumerate(s):
                    c=sign(char,(x,sd*1.339,1.442-i*.047),.032,.036,ink,face=face,th=.0008,bevel=.0002)
                    for k in range(-1,4):
                        if a==j:
                            if k!=0:instance(c,'警语',(x+k*4.56,sd*1.339,1.442-i*.047),scale=c.scale).rotation_euler=c.rotation_euler.copy()
                    if a!=j:b.data.objects.remove(c,do_unlink=True)
            c=sign('安全',(x,sd*1.337,1.49),.065,.025,text,face=face,th=.0007,bevel=.0001)
            for k in [-1,1,2]:
                clone=instance(c,'警示牌',(x+k*4.56,sd*1.337,1.49),scale=c.scale);clone.rotation_euler=c.rotation_euler.copy()
            for k in range(-1,7):
                xx=k*4.56+x
                g.box(xx,sd*1.345,1.351,.069,.003,.262,center)
                g.rod((xx,sd*1.341,1.633),(xx,sd*1.332,1.64),.008,darkred,9)
                g.rod((xx,sd*1.342,1.606),(xx,sd*1.338,1.628),.006,darkred,7)
                if k in [-1,0,1,2,3]:continue
                for ix in range(4):g.box(xx,sd*1.338,1.431-ix*.043,.019,.006,.021,darkred)
            for k in range(16):
                xx=x+.109+k*.286
                g.box(xx,sd*.894,2.313,.013,.026,.028,grey)
        for k in range(-1,6):
            xx=2.28+k*4.56
            for p in [-.614,.614]:
                g.box(xx+p,sd*1.336,1.448,.027,.024,.315,ivory)
            for p in [-.507,.507]:
                g.box(xx+p,sd*1.17,.015,.014,.194,.018,steel)
            g.box(xx,sd*1.152,2.213,1.346,.121,.014,steel)
    g.bake('丝印标牌与磨砂条')
