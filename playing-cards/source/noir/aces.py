from lily import *
import json
R={}
C,V,D,S=lily(1);c,v,dd,sl=C,V,D,S
def ace(k,P,ly,sc,stemmed=True):
    f=lambda g:A.translate(A.scale(g,sc,sc,origin=(0,0)),0,ly);LC,LV,LS=f(C),f(V),f(S)
    stem=U([f(taper([(0,22),(0,34),(0,46)],[2.4,2.2,1.6])),f(petal(-90+42,20,6,.6,(0,44),1)[0]),f(petal(-90-42,20,6,-.6,(0,44),1)[0])])
    if not stemmed: stem=Polygon()
    inner=P.buffer(-3.2);line=inner.difference(P.buffer(-4.5));room=max(getattr(P.buffer(-6.4),'geoms',[P.buffer(-6.4)]),key=lambda g:g.area)
    body=P.difference(line)
    lily_=U([LC,stem.difference(LS)]);hole=U([LS.buffer(.35),stem.buffer(1)])
    rng=np.random.default_rng(4);reg=room.intersection(box(.7,-90,90,90));reg=max(getattr(reg,'geoms',[reg]),key=lambda g:g.area)
    ed=np.array(reg.exterior.coords);
    ex=LineString(max(getattr(room.buffer(-1.5),'geoms',[room.buffer(-1.5)]),key=lambda g:g.area).exterior.coords);n=300;q=np.array([ex.interpolate(i/n,normalized=True).coords[0] for i in range(n)]);q=q[q[:,0]>1.2]
    i=np.argmax(np.r_[0,np.linalg.norm(np.diff(q,axis=0),axis=1)]);q=np.r_[q[i:],q[:i]] if i else q
    th=np.unwrap(np.arctan2(np.gradient(q[:,1]),np.gradient(q[:,0])))
    fil=grow(reg,U([hole.buffer(.4)]),[(q,th,1.0)],rng,sizes=((44,500),(33,600),(24,600),(17,600),(12,500)),gap=1.0,w=2.3,leaves=500,dots=160,rmax=1.0)
    fil=U([fil,mx(fil)])
    main=clean(body.difference(hole).difference(fil),.16)
    sym(k+' mirrored',main,mx)
    other='red' if k in 'hd' else 'cream';mainc='cream' if k in 'hd' else 'red'
    R['1'+k]=[[mainc,d_(main)],[other,d_(clean(lily_,.16))],['dark',d_(clean(f(V),.12))]]
hp=heart(0,0,50,0);dp=diamond(0,0,41,58,.05)
sp=U([A.scale(heart(0,-3,49),1,-1,origin=(0,0)),Polygon(smooth([(0,20),(3.5,38),(15,54),(0,52),(-15,54),(-3.5,38)]))]);sp=A.translate(sp,0,-4)
r=23;cp=U([disc(0,-27,r),disc(-27,12,r),disc(27,12,r),disc(0,0,18),Polygon(smooth([(0,10),(4,36),(16,54),(0,52),(-16,54),(-4,36)]))])
import sys
{'h':lambda:ace('h',hp,5,.62),'d':lambda:ace('d',dp,0,.62),'s':lambda:ace('s',sp,2,.86,False),'c':lambda:ace('c',cp,-1,.80,False)}[sys.argv[1]]()
json.dump(R,open('ace-'+sys.argv[1]+'.json','w'))
