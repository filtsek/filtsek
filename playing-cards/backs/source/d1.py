# HEART KEYS: two keys with heart bows meeting at a lock, wrapped in vines
from orn import *
b=Back();b.frame([(2.6,1.5),(12.5,1.1)])
b.add(along(HX-8.3,HY-8.3,9.6,lambda x,y,r,i:heart(x,y,2.9,r) if i%2 else diamond(x,y,2.2,3.2,.1,r)),0)
b.add(s4(diamond(HX-8.3,HY-8.3,3.4,3.4,.3)),0)
key=[]
h=heart(0,-84,30,180)
bow=U([outline(h,3.2),outline(h,1.1,-5)])
inner=h.buffer(-7.4)
hole=U([disc(0,-92.5,2.8),Polygon([(-1.2,-92),(1.2,-92),(2.5,-84.6),(-2.5,-84.6)])])
hh=heart(0,-84.5,17,180)
ex=h.buffer(-7.9).exterior;beads=U([ex.interpolate((i+.5)/44,normalized=True).buffer(.95) for i in range(44)]);beads=U([beads,mx(beads)]) if False else beads
bow=U([bow,hh.difference(hole),beads.difference(hh.buffer(1.2))])
shaft=U([box(-2.6,-70,2.6,-20),*[A.translate(rrect(w,1.5,1.3),0,y) for y,w in((-63,6),(-59,8.4),(-55,6),(-25,5.4))]])
bit=U([box(2,-45,14,-31).difference(U([box(6,-39.4,14.2,-36.6),box(9.5,-45.1,11.2,-42),box(9.5,-34,11.2,-30.9)]))]);bits=U([bit,mx(bit)])
key=U([bow,shaft,bits])
lock=[ring(19,2.2),ring(15.2,.9),rad(leaf((0,-20.6),-PI/2,7.5,3,0),16,11.25)]
core=U([rad(heart(0,-8.2,4.6,0),4),diamond(0,0,3,3,.3),rad(disc(0,-10,1.1),4,45)])
occ=U([key,r180(key),*lock,h.buffer(0),my(h)])
reg=box(.9,-(HY-15.2),HX-15.2,-.9)
rng=np.random.default_rng(11)
g0,P0,t0=curl((24,-6),-.35,150,-1,1.25,3.6,k=1.4);g1,P1,t1=curl((9,-122),.15,118,1,1.3,3.4,k=1.5)
g2,P2,t2=curl((HX-16.4,-3.4),PI*.98,64,1,1.2,3.0,k=1.5);g3,P3,t3=curl((HX-16.4,-40),-PI*.60,62,-1,1.2,2.8,k=1.6)
seed=[g for g in(g0,g1,g2,g3)];oc=U([occ]+seed)
v=grow(reg,oc,[(P0,t0,3.4),(P1,t1,3.2),(P2,t2,3),(P3,t3,2.8)],rng,sizes=((58,50),(44,90),(32,150),(23,200),(16,160)),w=2.7,leaves=350)
b.add(s4(*[s.intersection(reg) for s in seed],v),0)
b.cut(U([h,my(h)]).buffer(1.6));b.add(s2(U([key,mx(key)])),1.5);b.cut(disc(0,0,20.5));b.add(U([*lock,core]),1.2)
b.save('1-heart-keys')
