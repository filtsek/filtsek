from vin import *
# D: quatrefoil with emblem, striped ground and heart flowers in the corners
b=Back();b.add(U([fr(2.4,1.6),fr(16.6,1.6)]),0)
bx=U([box(-5.4,-3.6,5.4,3.6).difference(box(-4.4,-2.6,4.4,2.6)),diamond(0,0,3.3,1.9,.0)]);
b.add(suitband(10.3,8.2,bx,U([heart(0,0,2.9)])),0);b.add(corners(10.3,U([ring(3.9,1.0),disc(0,0,1.5)])),1.2)
F=field(20.4)
Q=U([disc(0,-23,27),disc(0,23,27),disc(-23,0,27),disc(23,0,27)])
rng=np.random.default_rng(3);reg=box(.9,-(HY-20.4),HX-20.4,-.9);stem=[]
c1=(46.5,-90.5);D=-PI/4
flower=A.translate(A.rotate(U([rad(heart(0,-7.6,5.9,0),5),ring(2.2,.9),rad(leaf((0,-4),-PI/2,8.6,1.7,0),5,36)]),45,origin=(0,0)),*c1)
lv=[]
for q,L,W,bd in((0,25,13,0),(.80,24,12,1.5),(1.55,29,13,1.6),(2.35,24,11.5,1.3)):
    for sgn in((-1,1) if q else (1,)):
        a=D+sgn*q;lv.append(acanthus((c1[0]+11.8*math.cos(a),c1[1]+11.8*math.sin(a)),a,L,W,sgn*bd,5))
P1,_,_=path((c1[0]+12*math.cos(D-1.62),c1[1]+12*math.sin(D-1.62)),D-1.62,34,-2.6,1.6,60)
org=U([flower,*lv]).intersection(reg)
lines=[]
fx=HX-20.4
for i in range(0,15):
    x=2.8+i*5.55
    lines.append(box(x-.5,-(HY-22),x+.5,-1.6))
    for y in np.arange(4.5,122,11.1): lines.append(diamond(x+2.77,-y-(5.55 if i%2 else 0),.95,1.7,.1))
gr=U(lines).intersection(reg).difference(U([org.buffer(1.6),Q.buffer(6.4)]))
b.add(s4(gr),0);b.add(s4(org),0)
b.add(U([outline(Q,1.8,4.6),outline(Q,.9,1.4)]),0)
em=U([outline(Q,.9,-3.4)]);b.add(em,0)
b.add(U([rad(U([heart(0,-27.5,8.6,0).difference(heart(0,-27.8,4.4,0)),heart(0,-27.9,2.2,0)]),4),rad(leaf((0,-9),-PI/2,22,4.2,0),4,45),rad(disc(0,-34.4,1.4),4,45),ring(8.2,1.4),diamond(0,0,4.2,5.6,.15).difference(diamond(0,0,1.6,2.3,.1)),rad(leaf((0,-9.6),-PI/2,8.2,2.4,0),4)]),.9)
b.save('D-quatrefoil')
