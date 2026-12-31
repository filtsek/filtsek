# LUNA: two moths with heart and diamond eyespots, around a moon
from orn import *
b=Back();b.frame([(2.6,1.5),(5.4,.8)])
cy=-66
fore=smooth([(3,-78),(22,-103),(50,-122),(80,-127),(85,-121),(76,-104),(71,-84),(52,-71),(24,-64),(4,-64)])
hind=smooth([(4,-67),(26,-66),(52,-69),(66,-58),(64,-42),(52,-32),(47,-20),(52,-8),(47,-4),(39,-12),(37,-27),(27,-37),(12,-47),(4,-56)])
F,H=Polygon(fore).buffer(0),Polygon(hind).buffer(0)
def wing(G,root,n,a0,a1,cut):
    veins=[]
    for a in np.linspace(a0,a1,n):
        P,_,u=path(root,a,95,.35,0);veins.append(taper(P,1.7-.7*u))
    body=G.buffer(-5.2);cells=body.difference(U(veins))
    if cut is not None: cells=cells.difference(cut.buffer(4.6))
    return cells.buffer(-.35).buffer(.35)
hs=heart(57,-103,8.2,28);ds=diamond(50,-51,6.4,8.6,.1,-20)
def comb(G,step,off,l,w):
    e=G.buffer(off).exterior;n=int(e.length/step);o=[]
    for i in range(n):
        p=e.interpolate(i/n,normalized=True);o.append(p.buffer(w))
    return U(o)
Fw=U([outline(F,1.7),comb(F,3.2,-3.4,0,.72),wing(F,(2,-70),9,-1.02,-.04,hs),hs,outline(hs,1.0,2.9)])
Hw=U([outline(H,1.7),comb(H,3.2,-3.4,0,.72),wing(H,(2,-64),8,-.12,1.15,ds),ds.difference(diamond(50,-51,2.4,3.6,.1,-20)),outline(ds,1.0,2.9)])
# mirrored moth
ant=[];P,t,u=path((1.6,-91),-1.1,38,-.75,0,40);ant.append(taper(P,1.5-.7*u))
for i in range(5,39,3):
    for s in(-1,1): ant.append(leaf(P[i],t[i]+s*.95,7.5*math.sin(PI*(i+3)/46)+1,1.25,-s*.3))
ant=U(ant)
body=Polygon(smooth([(0,-94),(4.2,-91),(4.6,-86),(6.6,-80),(6.4,-68),(5,-58),(3.8,-46),(0,-32),(-3.8,-46),(-5,-58),(-6.4,-68),(-6.6,-80),(-4.6,-86),(-4.2,-91)]))
stripes=U([outline(A.translate(disc(0,0,9),0,y),1.3) for y in np.arange(-50,-20,4.2)]).intersection(box(-9,-62,9,-30))
body=body.difference(U([stripes,heart(0,-75,3.6,0),disc(-2,-90,.9),disc(2,-90,.9)]))
mf=lambda g:U([g,mx(g)])
moth_solid=U([mf(F),mf(H),Polygon(body.exterior if body.geom_type=='Polygon' else max(body.geoms,key=lambda p:p.area).exterior),mf(ant)])
# background: moonbeams + dots
rays=[]
for i in range(120):
    a=2*PI*(i+.5)/120;r1=[250,250][i%2];rays.append(taper([(27*math.cos(a),27*math.sin(a)),(r1*math.cos(a),r1*math.sin(a))],[.75,3.4],False))
inner=rrect(HX-8.2,HY-8.2,1.5)
b.add(U(rays).intersection(inner),0)
sol=U([moth_solid,my(moth_solid)])
b.cut(sol.buffer(2.6))
b.add(s2(mf(Fw)),0);b.cut(s2(mf(H)).buffer(1.2).difference(s2(mf(F)).buffer(.2)));b.add(s2(mf(Hw)).difference(s2(mf(F)).buffer(1.2)),0)
b.cut(s2(body).buffer(1.3));b.add(s2(body),0);b.add(s2(mf(ant)),1.2)
# moon phases across the middle
b.cut(disc(0,0,24));b.add(U([ring(21.5,1.6),ring(18.6,.8)]),0)
b.add(U([diamond(0,0,8.5,13,.18),rad(disc(0,-15.4,1.0),24,7.5)]).difference(diamond(0,0,4.6,7.6,.18)),0);b.add(diamond(0,0,2,3.6,.15),0)
ph=[]
for x,r,o in((33.5,6.2,4.4),(62,5.2,3),(78,4.2,1.6)):
    c=disc(x,0,r);b.cut(s4(c.buffer(2.2)));ph.append(c.difference(disc(x+o,0,r*.92)))
b.add(s2(mf(U(ph))),0)
b.add(s4(*[diamond(HX-12.6,HY-12.4,3.4,3.4,.45)]),1.5)
b.save('2-luna')
