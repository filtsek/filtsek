from orn import *
def petal(ang,L,W,bend,p=(0,0),r0=3.0,k=1.6,peak=.55):
    a=math.radians(ang);P,th,u=path((p[0]+r0*math.cos(a),p[1]+r0*math.sin(a)),a,L,bend,k,80)
    q=math.log(.5)/math.log(peak);sn=np.sin(PI*np.clip(u,0,1)**q);w=W*np.where(u<peak,sn**.85,sn**1.4)*(1-.08*u)+.5*(1-u)+.15
    mid=taper(P[6:58],np.linspace(1.5,.5,52),False)
    return taper(P,w,False).buffer(.15),mid
def lily(s=1.0,gap=1.15,tube=True):
    """side view, opening upwards, throat at 0,0. returns cream shapes, red veins, dark details, silhouette"""
    lay=[petal(-90,39,17.5,0),petal(-124,44,16.5,-.8),petal(-56,44,16.5,.8),petal(-163,43,15.5,-1.25),petal(-17,43,15.5,1.25)]
    front=[petal(-207,31,13,-1.3,k=1.0),petal(27,31,13,1.3,k=1.0)]
    C=Polygon();V=Polygon()
    for g,m in lay+front:
        h=g.buffer(gap);C=U([C.difference(h),g]);V=U([V.difference(h),m])
    if tube:
        t=Polygon(smooth([(-5.4,-1),(0,2.6),(5.4,-1),(4.4,9),(2.4,20),(0,25),(-2.4,20),(-4.4,9)]));C=U([C.difference(t.buffer(gap)),t]);V=U([V.difference(t.buffer(gap)),taper([(0,8),(0,14),(0,21)],[.6,1.2,.5],False)])
    st=[];an=[]
    for a,L,b in((-90,25,0),(-103,23,-.35),(-77,23,.35),(-117,20,-.6),(-63,20,.6)):
        P,th,u=path((0,1),math.radians(a),L,b,1.2,40);st.append(taper(P,np.linspace(1.5,.9,40)));e=P[-1]
        an.append(A.translate(A.rotate(A.scale(disc(0,0,1),2.5,1.25),math.degrees(th[-1])+90+(28 if a<-90 else -28 if a>-90 else 0),origin=(0,0)),*e))
    D=U(st+an+[A.scale(disc(0,0,1),3.6,2.4)])
    V=V.difference(D.buffer(.7));sil=C.buffer(gap)
    f=lambda g:A.scale(g,s,s,origin=(0,0));return f(C.difference(D)),f(V),f(D),f(sil)
def clean(g,q=.22): 
    g=g.buffer(q).buffer(-2.1*q).buffer(1.1*q);return U([p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>.5])
def d_(W):
    d=''
    for p in getattr(W,'geoms',[W]):
        for r in [p.exterior,*p.interiors]: d+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in np.asarray(r.simplify(.025).coords)[:-1])+'Z'
    return d
def sym(name,g,f): print(name,'%.4f%%'%(g.symmetric_difference(f(g)).area/g.area*100),flush=True)
