from orn import *
def field(t): return box(-(HX-t),-(HY-t),HX-t,HY-t)
def fr(t,w): return field(t).difference(field(t+w))
def corners(m,g): return s4(A.translate(g,HX-m,HY-m))
def lattice(t,a,fn,par=0):
    fx,fy=HX-t,HY-t;n,m=round(fx/a),round(fy/a);o=[]
    for i in range(-n-1,n+2):
        for j in range(-m-1,m+2):
            if (i+j)%2==par: 
                g=fn(i,j)
                if g is not None:o.append(A.translate(g,i*a,j*a))
    return U(o).intersection(field(t))
def trellis(t,a,ws,par=0):
    L=[]
    for k in range(-60,61):
        if (k%2)==par:
            for s in(1,-1): L.append(LineString([(-400,s*(-400)+k*a),(400,s*400+k*a)]))
    L=U(L);g=Polygon()
    for off,w in ws: g=g.union(L.buffer(off+w/2).difference(L.buffer(off-w/2)) if off else L.buffer(w/2))
    return g.intersection(field(t))
def band(m,step,fn): return along(HX-m,HY-m,step,fn)
def at(g,x,y,r): return A.translate(A.rotate(g,r,origin=(0,0)),x,y)
def eggs(m,step=13,h=4.6,w=5.1):
    e=A.scale(disc(0,0,1),w,h);eg=U([e.difference(A.scale(disc(0,0,1),w-1.1,h-1.1)),A.scale(disc(0,0,1),w-2.5,h-2.3)])
    dart=diamond(0,0,1.25,h-.3,.25)
    return band(m,step/2,lambda x,y,r,i:at(dart if i%2 else eg,x,y,r))
def wheels(m,step=12,R=5):
    w=U([ring(R-.55,1.1),*[A.rotate(heart(0,-2.15,1.75,180) if 0 else leaf((0,-.5),-PI/2,R-1.4,1.35,0),q*90+45,origin=(0,0)) for q in range(4)],disc(0,0,.8)])
    sp=diamond(0,0,1.2,1.7,.2)
    return band(m,step/2,lambda x,y,r,i:at(w,x,y,r) if i%2==0 else U([at(A.translate(sp,0,-3.3),x,y,r),at(A.translate(sp,0,3.3),x,y,r)]))
def ticks(m,l,step=2.4,w=1.0): return band(m,step,lambda x,y,r,i:at(box(-w/2,-l/2,w/2,l/2),x,y,r))
def beads(m,step=3.4,r0=.95): return band(m,step,lambda x,y,r,i:disc(x,y,r0))
def scallop(m,step=7.5,R=3.4):
    g=U([ring(R-.5,1.0).intersection(box(-9,-9,9,0)),disc(0,-1.1,.95)]);return band(m,step,lambda x,y,r,i:at(g,x,y,r))
def suitband(m,step,a,b): return band(m,step,lambda x,y,r,i:at(b if i%2 else a,x,y,r))
def acanthus(p,ang,L,W,bend,n=5):
    """curling leaf with rounded lobes: big ones on the outside of the curve"""
    n=max(3,min(n,5));N=70;u=np.linspace(0,1,N);sg=1 if bend>=0 else -1
    th=ang+bend*(.35*u+.65*u**2.6)*1.35;d=L/(N-1)
    P=np.c_[p[0]+np.r_[0,np.cumsum(np.cos(th[:-1]))*d],p[1]+np.r_[0,np.cumsum(np.sin(th[:-1]))*d]]
    g=[taper(P,W*.36*np.sin(PI*np.clip(u*.86+.10,0,1))**.8+.5)];cut=[]
    for s in(-1,1):
        outer=(s==-sg) or bend==0
        for i in range(n):
            t=.12+.70*i/(n-1);k=int(t*(N-1));l=W*(.74 if outer else .5)*(.72+.5*math.sin(PI*min(1,t*1.15)))*(1-.28*t)
            Q,_,_=path(P[k],th[k]+s*(1.12-.3*t),l,-s*.95,1.1,18);v=np.linspace(0,1,18)
            g.append(taper(Q,l*(.30+.34*np.sin(PI*v**1.25)**.8)))
            if W>7.5: cut.append(taper(Q[2:13],np.linspace(.95,.6,11),False))
    e=P[-1];g.append(Point(e).buffer(W*.13))
    g=U(g).buffer(.25).buffer(-.25)
    return g.difference(U([taper(P[4:56],np.linspace(1.25,.7,52),False),*cut])) if W>5 else g
def spiral(c,R,a0,turns,dir,r1=3,k=.85,n=130):
    u=np.linspace(0,1,n);a=a0+dir*2*PI*turns*u;r=r1+(R-r1)*(1-u)**k;P=np.c_[c[0]+r*np.cos(a),c[1]+r*np.sin(a)]
    d=np.gradient(P,axis=0);return P,np.unwrap(np.arctan2(d[:,1],d[:,0])),u
def foliage(reg,geoms,stems,rng,sizes=((30,120),(24,160),(18,220),(13,260),(9,260)),gap=1.1,ratio=.46):
    # geoms = other things to stay clear of; stems = (points, headings, widths)
    shapely.prepare(reg);out=[];sg=np.array([taper(P,w) for P,_,w in stems],dtype=object);S=U(list(sg));shapely.prepare(S)
    for L,T in sizes:
        for _ in range(T):
            k=rng.integers(len(stems));P,th,sw=stems[k];i=int(rng.uniform(.02,.9)*(len(P)-1));s=rng.choice([-1,1])
            l=L*rng.uniform(.88,1.12);a=th[i]+s*rng.uniform(.45,1.1);b=s*rng.uniform(-1.9,1.9)
            C,_,_=path(P[i],a,l,b*1.35,2.0,24)
            if not reg.contains(LineString(C)): continue
            ex=Point(P[i]).buffer(l*.42);h=taper(C,np.full(24,l*ratio*.75))
            if shapely.intersects(S,h.difference(ex)): continue
            if shapely.distance(np.array(geoms,dtype=object),h).min()<.3: continue
            g=acanthus(P[i],a,l,l*ratio,b,6 if l>16 else 4)
            if not reg.contains(g): continue
            if S.distance(g.difference(ex))<gap or shapely.distance(np.array(geoms,dtype=object),g).min()<gap: continue
            out.append(g);geoms.append(g)
    return out
def dotfill(reg,geoms,rng,T=1500,gap=1.1,rmax=1.3,rmin=.7):
    o=[]
    for _ in range(T):
        x0,y0,x1,y1=reg.bounds;q=Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
        if not reg.contains(q): continue
        r=min(shapely.distance(np.array(geoms,dtype=object),q).min()-gap,reg.exterior.distance(q),rmax)
        if r>rmin: g=q.buffer(r,12);o.append(g);geoms.append(g)
    return o
def rosette(n,r0,r1,w,inner=None): return rad(leaf((0,-r0),-PI/2,r1-r0,w,0),n)
