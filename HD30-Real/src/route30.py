from pathlib import Path
folder=Path(__file__).resolve().parent
work=folder.parent
dest=work.parent/'杭德市域铁路_写实版37秒'
sets=dest/'01_三维场景'
tex=work/'tex'
for x in [dest,sets,work/'look',work/'raw']:x.mkdir(exist_ok=True)
data=[
('lake','西湖晨光',55,'west','杭州 · 湖心石塔与雷峰塔'),
('platform','杭州发车',55,'underground','杭州 · 黄龙体育中心站'),
('interior','客室光影',55,'coachwork','杭州 · 琥珀色吊环与客室'),
('head','隧道追光',50,'underground','杭州 · 列车与管片'),
('eyes','穿越隧道',38,'underground','杭州 · 前窗视角'),
('running','车窗倒影',35,'rural','杭州 · 出隧道'),
('hero','银黄四节车',69,'bend','杭德 · 车头与沿线接触网'),
('viaduct','掠过田野',54,'rural','杭州北 · 四节编组与水田'),
('windshield','桥塔在前',36,'river','杭德 · 司机室视角'),
('tiaoxi','飞跨东苕溪',54,'river','杭德 · 东苕溪大桥'),
('wetland','下渚湖',54,'marsh','德清 · 湖畔荷塘与高架'),
('city','凤栖湖畔',54,'town','德清 · 地信小镇会议中心'),
('station','浙工大莫干山校区站',43,'zjut','德清 · 地下站名墙'),
('campus','浙江工业大学',92,'college','德清 · 莫干山校区校门与教学楼'),
('arrival','终点进站',61,'terminus','德清 · 银黄列车在地下二层进站制动'),
('open','列车到站',43,'terminus','德清 · 车门与站台门开启'),
('plaza','德清站',77,'deqing','德清 · 站前广场与国铁站房')]
shots=[]
for i,(k,n,l,mod,d)in enumerate(data,1):
 a=shots[-1]['z']+1 if shots else 1
 shots.append(dict(num=i,id=k,title=n,a=a,z=a+l-1,module=mod,note=d,fn='%02d_%s.blend'%(i,n)))
byid={r['id']:r for r in shots}
assert len(shots)==17 and shots[-1]['z']==925,shots[-1]
if __name__=='__main__':
 for d in shots:print(d['id'],d['a'],d['z'],(d['a']-1)/25,'-',d['z']/25)
