# ROSE WINDOW: gothic stained glass built from hearts, diamonds, spades and clubs
from orn import *
b=Back();b.frame([(2.6,1.5)])
inn=rrect(HX-5.6,HY-5.6,1)
glass=lambda g:g.buffer(-.55).buffer(.0)
R=86;out=[ring(R,2.4),ring(R-20.5,1.4),ring(R-45,1.4),ring(16.5,1.6)]
# centre
out+=[rad(heart(0,-7.6,4.7,0),6),disc(0,0,1.5),rad(diamond(0,-13.2,1.1,1.8,0),6,30)]
# 12 lancet petals
pet=Polygon(smooth([(0,-18.6),(3.2,-22),(5.6,-30),(5.1,-35),(0,-39.6),(-5.1,-35),(-5.6,-30),(-3.2,-22)]))
out.append(rad(U([pet.difference(pet.buffer(-1.5)),heart(0,-32.2,3.0,0),leaf((0,-28.3),PI/2,7,2.4,0)]),12))
out.append(rad(diamond(0,-37.6,1.5,2.6,.1),12,15))
# 12 roundels with suits + arches between
su=[heart(0,-53.2,5.3,0),diamond(0,-53.2,4,6,.1)]
for i in range(12):
    out.append(A.rotate(U([ring(10.1,1.5,0,-53.2),su[i%2],*[A.translate(A.rotate(disc(0,-7.7,.62),360*j/16,origin=(0,0)),0,-53.2) for j in range(16)]]),30*i,origin=(0,0)))
out.append(rad(U([diamond(0,-60.6,2.1,3.2,.35)]),12,15));out.append(rad(disc(0,-46.6,1.0),12,15))
# 24 outer trefoil arches
def arch(w,h,y): # pointed arch, base at y going up
    r=w*1.05;p=disc(-w/2+r,y-h,r).intersection(disc(w/2-r,y-h,r)).intersection(box(-w,y-h-3*w,w,y-h));return U([p,box(-w/2,y-h-.01,w/2,y)])
ar=arch(16.4,5.4,-R+20.0+0)
ar=ar.intersection(disc(0,0,R-2.2))
a1=U([ar.difference(ar.buffer(-1.4)),spade(0,-71.8,3.5,0),disc(0,-77.4,.9)]);a2=U([ar.difference(ar.buffer(-1.4)),club(0,-71.8,3.5,0),disc(0,-77.4,.9)])
out.append(U([A.rotate(a1 if i%2 else a2,360*(i+.5)/24,origin=(0,0)) for i in range(24)]) if 0 else U([A.rotate(a1 if i%2==0 else a2,360*i/24,origin=(0,0)) for i in range(24)]))
rose=U(out).intersection(disc(0,0,R+1.2))
b.add(rose,0)
# lancet arcades above and below
Y=HY-5.6;arc=[]
def lancet(x,w,y0,h,inner=True):
    g=arch(w,h,0);G=A.translate(g,x,y0);o=[G.difference(G.buffer(-1.5))]
    if inner: I=G.buffer(-2.7);o.append(I)
    return G,o
reg=inn.difference(disc(0,0,R+3.4));q=[]
panes=[]
for x,w in((0,22),(24.5,22),(49,22),(73.5,22)):
    y0=-62.0;top=arch(w,31+(abs(x)<1)*0,0)
    # arches springing from top edge pointing to the rose: draw pointing outward
    G=A.translate(arch(w,20,0),x,-Y+43+(0))
    panes.append(G)
P=U(panes)
def tracery(G,x,i):
    o=[G.difference(G.buffer(-1.6))];I=G.buffer(-2.8)
    # diamond quarries (leaded glass)
    lead=[]
    for c in np.arange(-34,35)*7.6:
        lead+=[LineString([(x+c-300,-300),(x+c+300,300)]).buffer(.42),LineString([(x+c+300,-300),(x+c-300,300)]).buffer(.42)]
    med=disc(x,G.bounds[1]+17.5,6.6);fn=[heart,diamond][i%2]
    m=heart(x,G.bounds[1]+17.7,4.6,0) if i%2==0 else diamond(x,G.bounds[1]+17.5,3.4,5,.1)
    o.append(I.difference(U(lead)).difference(med));o.append(m);o.append(med.buffer(-.0).difference(med.buffer(-1.0)))
    return U(o)
T=U([tracery(G,x,i) for i,(G,x) in enumerate(zip(panes,(0,24.5,49,73.5)))]).intersection(reg)
b.add(s4(T).intersection(reg),0)
# spandrel corners: leftovers get trefoils and beads
occ=b.W
rng=np.random.default_rng(2);q=reg.intersection(box(.0,-Y,HX,-.8))
pts=[];area=q.difference(occ.buffer(1.3))
gr=[]
for _ in range(5000):
    x,y=rng.uniform(0,HX),rng.uniform(-Y,0);p=Point(x,y)
    if not area.contains(p): continue
    r=min(area.boundary.distance(p),x+99 if x<.01 else x-.6,4.2)
    if r>1 and all(math.hypot(x-a,y-c)>r+s+.9 for a,c,s in pts): pts.append((x,y,r))
    if len(pts)>90: break
g=U([(diamond(x,y,r*.72,r,.5) if r>2 else Point(x,y).buffer(min(r,1.1))) for x,y,r in pts]) if pts else Polygon()
b.add(s4(g),0)
b.save('6-rose-window')
