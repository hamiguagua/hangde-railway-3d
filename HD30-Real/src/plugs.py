from real import *
from coach import span,outline,sidewalls,wall,around,panel,shrink
# Five double-leaf plug doors per side on each car, including physically distinct inboard linings.
def phase(t):
    pop=ramp((t-.054)/.165)
    run=ramp((t-.17)/.651)
    return pop,run
def doorbuilder(m):
    gasket=m['seal'];sill=shade('挤压铝合金门槛','a4abb0',.31,.67)
    innerwall=shade('车门内饰板','edece7',.413,.082)
    innerlip=shade('内侧密封','373a3c',.461,.056)
    black=shade('车门立柱烤漆','1a1c20',.239,.27,.31)
    digit=emit('车门状态灯','ffa927',2.85)
    g=Build();leaves={}
    for sd in (-1,1):
        sidewalls(g,-.873,.873,sd,m,.905,1.101)
        sidewalls(g,-.873,.873,sd,m,3.303,3.394)
        panel(g,-.858,.858,3.296,3.321,sill,sd,.016)
        panel(g,-.869,.869,1.064,1.092,m['seal'],sd,.003)
        for t in (-1,1):
            a,z=sorted([t*.869,t*.836])
            sidewalls(g,a,z,sd,m,1.09,3.326)
            for z0,z1 in [(1.099,1.61),(1.61,3.309)]:
                g.quad(wall(.841*t,z0,sd),wall(.841*t,z1,sd),wall(.841*t,z1,sd,-.139),wall(.841*t,z0,sd,-.142),innerwall)
                g.quad(wall(.84*t,z0,sd,.001),wall(.84*t,z1,sd,.001),wall(.84*t,z1,sd,-.032),wall(.84*t,z0,sd,-.032),gasket)
        g.box(0,sd*1.439,1.093,1.774,.192,.033,sill)
        for j in range(9):
            g.box(0,sd*(1.414+j*.014),1.111,1.724,.008,.005,m['steel']if j%2 else m['iron'])
        g.box(0,sd*1.429,1.062,1.775,.226,.031,gasket)
        g.box(0,sd*1.31,3.328,1.69,.13,.196,m['ceiling'])
        g.box(.641,sd*1.435,3.348,.123,.019,.039,gasket)
        g.box(.64,sd*1.45,3.349,.088,.018,.022,digit)
        for t in (-1,1):
            h=Build()
            def pt(x,z,r=.011):return wall(x*t,z,sd,r)
            def rect(x0,x1,z0,z1,mt,r=.011):
                panel(h,*sorted((t*x0,t*x1)),z0,z1,mt,sd,r)
            def fill(pts,mt,r=.011):h.poly([pt(a,b,r)for a,b in pts],mt)
            def strip(pts,mt,r=.011,w=.007):h.pipe([pt(a,b,r)for a,b in pts],w,mt,8)
            # section rings build the actual clear aperture and open edges of the sliding leaves
            aperture=[(.118,1.37),(.238,1.37),(.642,1.627),(.642,2.937),(.25,3.161),(.118,3.161)]
            outer=[(.011,1.11),(.316,1.11),(.831,1.11),(.831,3.298),(.306,3.298),(.011,3.298)]
            # curved bodyside requires another vertex on edges crossing the waist
            def ring(shape,r):
                pp=[]
                for a,b1 in zip(shape,shape[1:]+shape[:1]):
                    pp.append(pt(*a,r))
                    if (a[1]-1.61)*(b1[1]-1.61)<0:pp.append(pt(a[0]+(1.61-a[1])/(b1[1]-a[1])*(b1[0]-a[0]),1.61,r))
                return pp
            def hoop(pts,r):return [pt(a,b,r)for a,b in pts]
            def aperture_path(scale):
                points=[((a-.377)*scale+.377,(b-2.265)*(1.+(scale-1.)*.365)+2.265)for a,b in aperture]
                return rounded(points,.062*scale,6)
            # Solid leaf exterior by framing the glass with six outside runs
            rect(.012,.832,1.108,1.286,m['shell'])
            rect(.012,.062,1.246,3.265,m['mark'])
            rect(.012,.832,3.25,3.295,m['shell'])
            rect(.696,.832,1.609,1.892,m['strip'])
            rect(.697,.832,1.891,3.254,m['ink'])
            rect(.692,.832,1.243,1.612,m['shell'],.012)
            fill([(.057,1.246),(.057,1.318),(.29,1.328),(.712,1.611),(.832,1.609),(.832,1.58),(.304,1.195),(.057,1.195)],m['mark'],.021)
            fill([(.285,1.194),(.832,1.566),(.832,1.143),(.285,1.143)],m['shell'],.013)
            fill([(.025,3.194),(.288,3.198),(.728,2.924),(.728,3.254),(.025,3.254)],m['ink'],.012)
            fill([(.028,1.255),(.35,1.255),(.723,1.497),(.721,1.619),(.328,1.396),(.028,1.353)],m['mark'],.013)
            # Black line, yellow surround, recessed rubber channel, then the pane.
            ext=aperture_path(1.318);mid=aperture_path(1.241);in0=aperture_path(1.086);inn=aperture_path(1.)
            for rr0,rr1,dp,d1,mt in [(ext,mid,.018,.019,black),(mid,in0,.019,.021,m['mark']),(in0,inn,.021,.014,gasket),(inn,inn,.014,-.006,innerlip)]:
                h.join(hoop(rr0,dp+.0055),hoop(rr1,d1+.0055),mt)
            # duplicate roof corner seams are covered by an inset inner door skin
            h.poly(hoop(inn,-.008),m['wglass'])
            h.join(hoop(inn,-.009),hoop(in0,-.055),innerlip)
            h.join(hoop(in0,-.055),hoop(mid,-.058),innerwall)
            for k in range(6):
                j=(k+1)%6
                fill([outer[k],outer[j],aperture[j],aperture[k]],innerwall,-.061)
            h.join(ring(outer,-.061),ring(outer,.011),innerlip)
            rect(.001,.029,1.105,3.302,gasket,.029)
            rect(.812,.839,1.105,3.302,gasket,.018)
            rect(.028,.813,1.104,1.117,gasket,.019)
            rect(.028,.813,3.29,3.302,gasket,.019)
            rect(.028,.072,1.187,3.253,m['mark'],.0255)
            rect(.031,.06,1.112,1.187,m['shell'],.027)
            strip([(.025,1.14),(.025,1.61),(.025,3.289)],black,.034,.006)
            # Black contact rubber, latch and direction decals
            for a0 in (1.275,1.348):
                h.rod(pt(.764,a0,.014),pt(.764,a0,.018),.0073,sill,10)
            h.rod(pt(.768,1.419,.014),pt(.768,1.419,.021),.0189,sill,16)
            h.rod(pt(.768,1.419,.021),pt(.768,1.419,.022),.011,m['grim'],10)
            # light grey safety decals on window glass, also present on the interior
            if K in ['open','arrival','platform','running','hero']:
                for i in range(3):
                    a=.278+i*.049
                    for b1 in (-1,1):h.rod(pt(a,2.303,-.005),pt(a-.027,2.303+b1*.024,-.005),.0029,m['ceiling'],5)
                rect(.245,.436,2.246,2.253,m['ceiling'],-.004)
            leaves[sd,t]=h.bake('塞拉门  │  门扇',linkall=False)
    door=g.bake('客门固定门槛',linkall=False)
    def add(j,i,q,car):
        prefix='%d车%d号门'%(j+1,i+1)
        instance(door,prefix+'  │  门框和踏板',(q,0,0),car)
        for (sd,t),leaf in leaves.items():
            l=instance(leaf,prefix+('  │  左侧'if sd==1 else '  │  右侧')+('前扇'if t==-1 else '后扇'),(q,0,0),car)
            if K=='open'and sd==(1 if j!=3 else -1):
                def track(tim):
                    pop,run=phase(tim-.005*j)
                    return dict(location=(q+t*.849*run,sd*.081*pop,0))
                anim(l,track,range(A-1,Z+2))
    return add
