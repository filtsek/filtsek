from vin import *
# C: acanthus scrolls around a rosette of hearts
b=Back();b.add(U([fr(2.4,1.6),fr(5.2,.9)]),0)
reg=box(.9,-(HY-7.6),HX-7.6,-.9);rng=np.random.default_rng(8)
M=36;stem=[]
def st(c,R,a0,tu,d,w0,w1,r1=5.5):
    P,th,u=spiral(c,R,a0,tu,d,r1);w=w0+(w1-w0)*u;stem.append((P,th,w));return taper(P,w)
C1,C2,C3=(55,-93),(66,-30),(15,-119)
g=[st(C1,33,PI*.85,1.5,1,3.6,1.8,8.5),st(C2,22,-PI*.75,1.35,1,3.2,1.7,7),st(C3,12.5,PI*.1,1.05,-1,2.6,1.4,5)]
def con(pts,w0,w1):
    P=smooth(pts,False,16);d=np.gradient(P,axis=0);th=np.unwrap(np.arctan2(d[:,1],d[:,0]));w=np.linspace(w0,w1,len(P));stem.append((P,th,w));return taper(P,w)
A0,B0,D0=[tuple(stem[q][0][0]) for q in range(3)]
g+=[con([(12,-38),(22,-50),(28,-64),A0],2.4,3.6),con([(22,-50),(31,-44.5),(42,-42),B0],2.0,3.2),con([(23,-88),(20.5,-100),(23,-109),D0],1.6,2.6)]
cen=acanthus((0,-40),-PI/2,38,17,0,5);cen=U([cen,heart(0,-88,6.4,0)])
fl=[]
for (c,s) in((C1,7.4),(C2,6.0),(C3,4.2)):
    f=U([rad(heart(0,-s*.62,s*.46,0),5),disc(0,0,s*.14)]);fl.append(A.translate(f,*c))
med=disc(0,0,M+1.6)
for i in(0,1,2):
    pass
base=U(g);cen=cen.intersection(box(0,-200,200,0));base=base.difference(U([disc(*c,s+1.3) for c,s in((C1,7.4),(C2,6.0),(C3,4.2))]))
geoms=[med,cen,*fl]
lv=foliage(reg,geoms,stem,rng,sizes=((30,350),(24,450),(18,600),(13,700),(9,700)))
geoms.append(base);dt=dotfill(reg,geoms,rng,900,1.2,1.25,.8)
b.add(s4(U([U([base,*fl,*lv,*dt]).intersection(reg),cen])),0)
b.cut(disc(0,0,M+.4))
b.add(U([ring(M-1.2,1.8),rad(disc(0,-(M-4.4),1.0),44),ring(M-7.3,.9),rad(U([leaf((0,-15),-PI/2,13.6,4.6,0).difference(leaf((0,-17),-PI/2,9,1.1,0))]),12),rad(diamond(0,-25.2,1.3,2.6,.2),12,15),ring(13,1.2),rad(heart(0,-6.6,4.0,0),4),rad(diamond(0,-7.6,1.1,1.9,.1),4,45),disc(0,0,1.3)]),0)
b.save('C-acanthus')
