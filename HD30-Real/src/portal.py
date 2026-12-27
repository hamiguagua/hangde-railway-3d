"""Segmented underground lining, distribution boxes and the sloped light at the tunnel portal."""
from real import *
def surfaces(m):
    for j,mt in enumerate([ma for ma in b.data.materials if ma.name.startswith('预制管片 ')]):
        project(mt,'concrete_wall_009',3.212+.272*j,.883,1.789,(.292,.768),.00571,.031*j)
    project(m['pave'],'brushed_concrete',2.561,.876,1.241,(.182,.617),.0036)
    project(m['con'],'concrete_panels',4.921,.821,1.249,(.176,.672),.00361)
    project(m['brown'],'concrete_floor_worn_02',.673,.822,1.354,(.331,.679),.00104)
    project(m['bed'],'concrete_floor_worn_02',2.114,.821,1.29,(.226,.752),.0042)
    # Additional clamps, running rails, point plates and wall-mounted switch boxes.
    split('26  ·  电缆支架与管廊附属设施')
    galvanized=scan('电缆桥架  ·  镀锌钢','797e80','granite_wall',1.97,.679,1.732,(.25,.513),.001161,.61)
    dull=scan('金属柜门','6e726e','concrete_panels',2.392,.641,1.366,(.179,.459),.00175,.482)
    orange=shade('里程牌黄','cf9a28',.383,.138)
    danger=shade('配电箱红','82201e',.39,.33,.21)
    black=m['seal']
    g=Build()
    for k in (-1,1):
        for i in range(8):
            x=.74*i
            g.box(x,k*2.901,1.924,.069,.071,1.031,galvanized)
            for j in range(3):g.box(x,2.798*k,2.045+.156*j,.037,.241,.041,galvanized)
            g.box(x,2.37*k,.815,.027,.755,.006,m['seal'])
            g.box(x,2.045*k,.74,.083,.131,.024,dull)
            g.box(x,2.153*k,.377,.12,.572,.07,m['iron'])
        for j in range(4):
            g.box(2.96,k*(2.262+.079*j),.824,5.912,.039,.008,dull)
            g.rod((0,k*(2.075+.097*j),4.196-j*.087),(5.92,k*(2.075+.097*j),4.196-j*.087),.021,m['wire'])
        for j in range(3):
            x=.913+1.973*j
            g.beam((x,k*1.931,4.544),(x,k*2.448,4.091),.07,.04,galvanized)
            g.beam((x,k*2.416,4.137),(x,k*2.247,4.463),.068,.048,galvanized)
        for j in range(5):
            x=.573+1.135*j
            for h in [.025,.082]:g.rod((x,k*.109,5.134+h),(x+.026,k*.109,5.134+h),.017,dull,9)
    rail=g.bake('螺栓、管卡与踏板',linkall=False)
    for i in range(-4 if K=='eyes' else -16,20):instance(rail,'电力线旁的冷弯支架',(5.92*i,0,0))
    g=Build()
    for i,x in enumerate(range(-16 if K=='eyes' else -71,98,12)):
        k=(-1)**i
        g.box(x,2.673*k,2.267,.463,.271,1.116,dull)
        g.box(x,2.522*k,2.271,.432,.061,1.053,danger if i%3 else galvanized)
        g.box(x,2.479*k,2.387,.321,.042,.264,m['iron'])
        g.box(x,2.451*k,2.404,.257,.029,.212,orange)
        for j in range(6):g.box(x,2.474*k,1.846+j*.045,.317,.051,.018,black)
        g.rod((x+.161,2.475*k,2.23),(x+.161,2.447*k,2.172),.025,galvanized,12)
        g.box(x+2.644,2.773*k,1.531,.75,.06,.274,dull)
        g.box(x+2.644,2.737*k,1.532,.707,.02,.248,m['board'])
        g.box(x+2.644,2.713*k,1.536,.531,.026,.051,orange)
        for j in range(3):g.box(x+2.76+j*.081,2.709*k,1.484,.053,.024,.03,m['shell'])
    g.bake('疏散灯箱与配电柜')
def cut(m,end):
    x0=-5.92*end
    sky('industrial_sunset_02_puresky',-114.62,1.463,5.391,-.428,'eef6ff',1.136,.012)
    sun(167,18,3.464,'fff1d6',7.673)
    split('27  ·  由暗入明  │  明挖敞开段')
    mesh=Build()
    wall=scan('敞开段  ·  防渗水墙','81857e','concrete_panels',5.118,.712,1.621,(.244,.547),.00271)
    trim=scan('门式钢架','a2a19f','concrete_wall_009',2.02,.611,1.749,(.27,.549),.00108,.471)
    metal=m['steel'];black=m['iron'];line=m['wire']
    # Overhead beams admit progressively wider strips of daylight.
    for k in [-1,1]:
        prev=None
        for j in range(49):
            x=x0-4.32*j
            hi=max(.52,5.812-.051*(x0-x))
            y=k*3.157
            edge=[(x,y,-.978),(x,y,hi),(x,y+k*.558,hi)]
            if prev:mesh.join(prev,edge,wall,False)
            prev=edge
            mesh.box(x,3.128*k,hi*.5,.153,.135,hi+.58,trim)
            mesh.rod((x,y,hi+.073),(x-4.334,y,hi-.141),.045,metal,8)
            if j<22:
                mesh.box(x-2.16,k*2.473,.684,4.311,.936,.164,wall)
                mesh.rod((x,2.799*k,1.486),(x-4.318,2.799*k,1.486),.057,black)
                for h in range(6):mesh.rod((x,2.939*k,2.387+h*.121),(x-4.324,2.939*k,2.387+.121*h),.036,line)
            if j%4==0:
                mesh.box(x,2.525*k,3.169,.166,.183,6.412,metal)
                mesh.beam((x,2.54*k,6.369),(x,1.549*k,5.381),.127,.106,black)
    mesh.box(x0-107,0,-.776,214,14,.783,wall)
    for j in range(32):
        x=x0-1.22*j
        if j>6 and j%2 or j>14 and j%3:continue
        mesh.box(x,0,6.205,.773 if j<6 else .397,6.74,.332,wall)
        mesh.box(x,0,6.027,.371,6.514,.074,trim)
        for k in (-1,1):
            mesh.box(x,k*3.254,5.321,.358,.438,1.656,wall)
            mesh.beam((x,k*3.22,5.171),(x,k*2.463,6.033),.131,.171,trim)
            mesh.box(x,k*3.11,5.714,.421,.32,.072,black)
    for k in [-1,1]:
        mesh.box(x0-18.992,3.223*k,5.916,38.476,.408,.366,wall)
        mesh.box(x0-18.992,3.006*k,5.644,38.476,.112,.083,metal)
        for i in range(9):
            q=x0-4.32*i
            mesh.box(q,k*3.252,4.663,.467,.416,2.403,wall)
            for v in range(3):
                mesh.box(q,2.984*k,.86+v*1.22,.153,.123,.184,trim)
        for j in range(12):
            q=x0-9.6-j*8.64
            mesh.box(q,k*2.892,1.849,.318,.163,.394,black)
            mesh.box(q,k*2.771,1.862,.184,.096,.281,m['mark'])
        mesh.box(-357.45,k*.751,-.082,234,.076,.152,m['rail'])
    mesh.box(-355.,0.,-.528,245,6.641,.655,m['pave'])
    for j in range(14):
        x=x0-17.28*j
        mesh.box(x,0,5.422,.129,5.25,.107,trim)
        mesh.box(x,0,5.278,.086,1.114,.257,metal)
        for k in (-1,1):
            mesh.rod((x,.111*k,5.138),(x-17.28,.111*k,5.137),.012,line,7)
            mesh.rod((x,1.101*k,5.411),(x-17.28,1.101*k,5.413),.022,line,7)
    mesh.bake('敞口、架空线和出洞光栅')
    from outdoors import hills,woods
    hills(-5.163,'d4e0e9',425,2.812,[(591.,34),(836.,57),(1112.,81)],.513,72)
    tree=woods('c4ddef',433,2.43)
    for i in range(138):
        tree(-rnd.uniform(66.,266.),rnd.choice([-1,1])*rnd.uniform(9.3,47.),-.534,rnd.uniform(6.,12.),rnd.uniform(.801,1.142))
    light('露天段天光',(x0-48.8,0,6.57),13884,'fff3dc',27.411,(x0-49.043,.318,1.718),5.124)
    light('洞口散射',(x0-1.53,0,3.576),1174,'dfedff',4.117,(x0+6.96,0,1.754),2.244)
    light('天光过渡',(x0-12.14,0,5.1),1562,'cee6ff',5.753,(x0-9.241,0,1.372),2.953)
