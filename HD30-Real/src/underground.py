from drive import *
from trackwork import *
def build(m):
    if K=='platform' and opt('ver','hall')=='hall':
        from hlsports import build_hall
        return build_hall(m)
    dark('0e161f',.033,.38)
    tr=train(m,0.,17.95 if K!='platform' else 7.45)
    spots(m,tr)
    luxnoise(m['pave'],.34,.68,4.3,.0035)
    pit(m)
    if K=='platform':
        from mrtplatform import stationhall
        stationhall(m,tr)
        return
    from portal import surfaces,cut
    end=int(opt('ramp',4)) if K=='eyes' else 41
    shell(m,-end,32);roadlight(m,-22 if end==41 else -int(end*.584),16)
    surfaces(m)
    if K=='eyes' and end<20:cut(m,end)
    if K=='head':
        expo(.063)
        mtval(m['lit'],'Emission Strength',2.9)
        mtval(m['led'],'Emission Strength',10.6)
        mtval(m['read'],'Emission Strength',2.87)
    if K=='eyes':
        cabview(m,tr)
    else:
        # A broad glow in the forward tunnel, motivated by the gantry lamps.
        light('前车回光',(-4.3,1.431,4.382),71.29,'baddff',2.0,(.9,0,1.65),.56,parent=tr)
        light('顶灯反光',(-4.193,-2.421,2.13),32,'ffe1b3',2.1,(1.2,0,2.511),.298,parent=tr)
        camera(lambda t:((-9.614+3.52*t,1.812-.759*t,.937+.651*t),(.429,.029,1.606+.227*t),36.74-8.11*t,10.-3.41*t,1.643-2.423*t+.057*sin(24.331*t)),tr,2.79,shutter=.443)
    scene.cycles.samples=40
