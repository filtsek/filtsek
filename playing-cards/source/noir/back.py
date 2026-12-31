from lily import *
import json
T=lambda g,y=-69:A.translate(g,0,y)
C,V,D,S=[T(g) for g in lily(1.06)]
X,Y=94,139            # inner black panel
pan=rrect(X,Y,4);cream=[outline(rrect(X,Y,4),1.7),outline(rrect(X-4,Y-4,2),.8)]
# pointed arch with deep red field behind each lily
half=smooth([(0,-128),(3,-121),(12,-113),(27,-104),(38,-92),(42.5,-76),(39,-58),(29,-41),(15,-25),(5,-16),(0,-9)],False,16)
arch=Polygon(np.r_[half,(half*[-1,1])[::-1]]).buffer(0)
arches=U([arch,my(arch)])
gem=U([diamond(0,0,11,17,.08)]);gemi=U([diamond(0,0,7.8,12.4,.08).difference(diamond(0,0,5.4,9,.08)),heart(0,-.2,.01)])
field=arch.buffer(-2.6).difference(gem.buffer(2))
# leaves + stem on the red field: black
lv=[]
for s in(-1,1):
    for a,L,W,b,y in((-90+s*27,29,7,s*.75,-17),):
        lv.append(petal(a,L,W,b,(0,y),1)[0])
stem=taper([(0,-40),(0,-30),(0,-12)],[2.6,2.6,3.2]);green=U([*lv,stem])
dots=[disc(x,y,r) for x,y,r in((0,-113.5,1.5),(5.6,-109.5,1.1),(-5.6,-109.5,1.1),(12,-105,.9),(-12,-105,.9))]
# cream scroll line work
def line(P,w): 
    P=np.array(P);return taper(P,np.full(len(P),w) if np.isscalar(w) else w)
top=[]
g1,P1,t1=curl((.6,-127.4),-.40,50,1,1.22,2.0,k=1.1);top.append(g1)
side=smooth([(X-4,-72),(X-7,-58),(X-17,-44),(X-22,-30),(X-17,-14),(X-9,-6),(X-4.4,0)],False,16);sl=line(side,1.5)
g3,P3,t3=curl(tuple(side[40]),PI*.60,36,-1,1.2,1.6,k=1.4)
g4,P4,t4=curl((X-4,-96),-PI*.62,40,1,1.15,1.7,k=1.5);g5,P5,t5=curl((X-45,-(Y-4)),PI*.12,40,1,1.15,1.7,k=1.5)
sideh=heart(X-12.3,-24.5,5.2,0);cor=U([heart(X-13.2,-(Y-13.2),6.4,45)])
crq=U([*top,sl,g3,g5,sideh,cor]).intersection(box(0,-Y+3.2,X-3.2,0))
cr=s4(crq)
al=outline(arches,1.7,.85).difference(gem.buffer(1.8))
creamA=U([*cream,cr,al.difference(cr.buffer(.0)),gem.difference(diamond(0,0,9.2,14.6,.08)),diamond(0,0,3.4,5.8,.08)])
# red filigree
reg=box(.8,-(Y-6),X-6,0);rng=np.random.default_rng(12)
occ=U([arches.buffer(2.2),cr.buffer(.5),gem.buffer(2),U([S,mx(S)])])
ar=half[(half[:,1]<-20)&(half[:,1]>-108)];off=np.array(LineString(half).parallel_offset(4.6,'left' ).coords)
if off[:,0].mean()<LineString(half).centroid.x: off=np.array(LineString(half).parallel_offset(4.6,'right').coords)
off=off[(off[:,1]<-16)&(off[:,1]>-107)];off=off[np.argsort(-off[:,1])]
s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(off,axis=0),axis=1))];tt=np.linspace(0,s[-1],90);off=np.c_[np.interp(tt,s,off[:,0]),np.interp(tt,s,off[:,1])]
th=np.unwrap(np.arctan2(np.gradient(off[:,1]),np.gradient(off[:,0])));vine=line(off,np.linspace(2.6,1.5,90))
midl=np.c_[np.linspace(15,X-20,60),np.full(60,-1.3)]
c2,Q2,h2=curl((37,-101),-PI*.36,92,1,1.25,2.6,k=1.2);c3,Q3,h3=curl((X-27,-52),-PI*.42,60,-1,1.1,2.4,k=1.2);
stems=[(off,th,2.4),(off,th,2.4),(midl,np.zeros(60),2.4),(Q2,h2,2.3),(Q2,h2,2.3),(Q3,h3,2.1),(Q3,h3,2.1)]
vine=U([vine,line(midl*[1,0],np.linspace(3,1.2,60)),c2.intersection(reg),c3]).difference(occ.buffer(-.4)).difference(cr.buffer(1.3))
fil=grow(reg,U([occ,vine]),stems,rng,sizes=((70,200),(54,260),(40,320),(29,380),(20,420),(13,380)),gap=1.25,w=2.7,leaves=900,dots=260)
red=s4(U([vine,fil]).intersection(reg)).difference(creamA.buffer(1.15)).difference(arches.buffer(2.0))
Sx=U([S,my(S)]);both=lambda g:U([g,my(g)])
creamA=U([creamA.difference(both(S.buffer(.4))),both(C)])
fieldA=both(field).difference(both(U([S,green.difference(S),*dots]))).difference(cr.buffer(1.1))
red=red.difference(both(S.buffer(.6)))
creamA,red,fieldA,V2=[clean(g) for g in(creamA,red,fieldA,both(V))]
inner=U([diamond(0,0,9.2,14.6,.08)]).difference(diamond(0,0,4.8,8,.08))
for n,g in(('cream',creamA),('red',red),('field',fieldA)): sym(n+' turned upside down',g,r180);sym(n+' mirrored',g,mx)
L=[['deep',d_(box(-140,-190,140,190))],['dark',d_(pan)],['deep',d_(fieldA)],['mid',d_(red)],['red',d_(inner)],['cream',d_(creamA)],['red',d_(V2)]]
json.dump(L,open('art-back.json','w'));print('back',sum(len(x[1]) for x in L)//1000,'kB')
