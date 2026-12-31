# TWO SERPENTS woven around hearts and a diamond (exact 180 degree turn symmetry)
from orn import *
b=Back(False);b.frame([(2.6,1.5),(5.2,.8)])
k=PI/44;amp=51;W=13
y=np.linspace(-108.5,97,900);P=np.c_[amp*np.cos(k*y),y]
# head end flows on to the left, tail end curls
def resample(P,n):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=np.linspace(0,s[-1],n);return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])],s[-1]
t0=math.atan2(P[-1,1]-P[-2,1],P[-1,0]-P[-2,0]);tail,_,_=path(P[-1],t0,62,2*PI*1.05,1.6,120)
P=np.r_[P,tail[1:]];P,Ls=resample(P,1400);u=np.linspace(0,1,1400)
w=W*np.clip((1-u)/.30,0,1)**.8;w=np.minimum(w,W)+1.0;w[:40]=np.linspace(8.2,W+1,40)
body=taper(P,w)
T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.c_[-T[:,1],T[:,0]]
cut=[];s=np.linspace(0,Ls,1400)
i=0;pos=9
while pos<Ls*.965:
    i=int(np.searchsorted(s,pos));ww=w[i];a=math.degrees(math.atan2(T[i,1],T[i,0]))
    if ww>4:
        cut.append(diamond(*P[i],ww*.25,ww*.21,-.02,a+90) if 0 else diamond(*P[i],ww*.23,ww*.24,0,a))
        for sg in(-1,1):
            q=P[min(i+int(ww*.34/Ls*1400),1399)]+N[i]*sg*ww*.33;cut.append(diamond(*q,ww*.13,ww*.12,0,a))
    pos+=max(ww*.68,2.2)
cut=U(cut)
snake=body.difference(cut)
ang=math.degrees(math.atan2(-T[0,1],-T[0,0]))
hd=Polygon(smooth([(-6,-4.3),(0,-5.4),(6,-8),(12,-7.6),(18,-3.6),(20.5,0),(18,3.6),(12,7.6),(6,8),(0,5.4),(-6,4.3)]))
hd=hd.difference(U([disc(12,-4.2,1.5),disc(12,4.2,1.5),diamond(4.6,0,2,3.2,0,90),box(17,-1.6,18.4,-.8),box(17,.8,18.4,1.6)]))
tong=U([box(20,-.55,25,.55),taper([(24.6,0),(27,-1.2),(29.5,-3.4)],[1.1,.9,.5]),taper([(24.6,0),(27,1.2),(29.5,3.4)],[1.1,.9,.5])])
place=lambda g:A.translate(A.rotate(g,ang,origin=(0,0)),*P[0])
head=place(hd);tongue=place(tong)
S1=U([snake,head]);S1f=U([body,place(Polygon(hd.exterior))]);S2,S2f=r180(S1),r180(S1f)
# weave: crossings at y=-66,-22,22,66
over1=U([box(-28,-66-22,28,-66+22),box(-28,22-22,28,22+22)]);over2=r180(over1)
lay=U([S1.difference(S2f.buffer(1.7).intersection(over2)),S2.difference(S1f.buffer(1.7).intersection(over1))])
full=U([S1f,S2f])
sym=U([full,mx(full)])
# gems
gem=[]
for a in range(48): gem.append(A.rotate(taper([(0,-20.5),(0,-20.5-[13,7,10,7][a%4])],[.7,1.7],True),a*7.5,origin=(0,0)))
g0=U([diamond(0,0,11.5,17,.08).difference(diamond(0,0,8.8,13.4,.08)),diamond(0,0,6.6,10.2,.08).difference(U([box(-.4,-12,.4,12),box(-12,-.4,12,.4)])),*[diamond(sx*15.5,0,1.6,2.4,.2) for sx in(-1,1)]])
fan0=A.scale(U(gem),1.32,.62,origin=(0,0)).difference(diamond(0,0,14.5,20,.08))
hh=heart(0,-44,12.5,0);hrt=U([outline(hh,1.6),heart(0,-44.2,8.2,0).difference(heart(0,-44.6,3.6,0))])
hr=[]
for i in range(40):
    a=2*PI*(i+.5)/40;hr.append(taper([(math.cos(a)*19,-44+math.sin(a)*15.5),(math.cos(a)*(27+3*(i%2)),-44+math.sin(a)*(20+1.5*(i%2)))],[.7,1.5]))
hr=U(hr)
top=heart(0,-85,7,0);crown=U([top,*[A.rotate(taper([(0,-95),(0,-99-1.5*(j%2))],[.8,1.5]),a,origin=(0,-85)) for j,a in enumerate(range(-120,121,20))]])
gems=U([g0,fan0,s2(hrt),s2(hr),s2(crown)])
reg=box(.9,-(HY-8.2),HX-8.2,-.9);rng=np.random.default_rng(5)
occ=U([sym,U([gems,mx(gems)]).buffer(1),place(tong),mx(place(tong)),box(-34,-131,34,-118).intersection(box(0,0,0,0))])
g1,P1,t1=curl((89,-3),-PI/2-.1,95,-1,1.2,3.0,k=1.6);g2,P2,t2=curl((88,-132),PI*.93,88,-1,1.15,3.0,k=1.6)
sd=[(g,p,t) for g,p,t in((g1,P1,t1),(g2,P2,t2))]
base=[(np.c_[np.full(60,89.6),np.linspace(-3,-134,60)],np.full(60,-PI/2),2.4),(np.c_[np.linspace(89,3,60),np.full(60,-134.4)],np.full(60,PI),2.4)]
bl=U([taper(base[0][0],np.full(60,1.5)),taper(base[1][0],np.full(60,1.5))]).intersection(reg)
v=grow(reg,U([occ,bl]),base,rng,sizes=((66,120),(48,160),(34,160),(23,200),(15,150)),w=2.8,leaves=350)
b.add(s4(v,bl),0);b.add(outline(rrect(90.35,135.15,.5),1.5),0)
b.cut(gems.buffer(.8).intersection(sym.buffer(0)) if 0 else Polygon());b.add(gems.difference(full.buffer(1.8)),0)
b.cut(full.buffer(1.7));b.add(lay,0);b.add(s2(tongue),1.0)
b.save('4-two-serpents')
