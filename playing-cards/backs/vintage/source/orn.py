"""Small ornament library. Units: card is 225 x 315, centre (0,0). White shapes on a coloured panel."""
import numpy as np, math
import shapely
from shapely.geometry import Polygon, Point, LineString, box, MultiPolygon
from shapely.ops import unary_union as U
from shapely import affinity as A
PI=math.pi; HX,HY=99,144
def taper(P,w,cap=True):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    N=np.c_[-T[:,1],T[:,0]];w=np.asarray(w)[:,None]/2
    g=Polygon(np.r_[P+N*w,(P-N*w)[::-1]]).buffer(0)
    if cap: g=U([g]+[Point(P[i]).buffer(w[i,0],16) for i in (0,-1) if w[i,0]>.15])
    return g
def path(p,ang,L,turn,k=2.0,n=70):
    u=np.linspace(0,1,n);th=ang+turn*(np.exp(k*u)-1)/(np.exp(k)-1) if k else ang+turn*u
    d=np.c_[np.cos(th),np.sin(th)]*L/(n-1);P=np.array(p)+np.r_[[[0,0]],np.cumsum((d[1:]+d[:-1])/2,axis=0)]
    return P,th,u
def curl(p,ang,L,dir,turns=1.25,w=2.2,ball=1.0,k=2.0):
    P,th,u=path(p,ang,L,dir*2*PI*turns,k)
    g=taper(P,w*(1-.55*u))
    if ball: g=g.union(Point(P[-1]).buffer(w*.72*ball,16))
    return g,P,th
def leaf(p,ang,L,w,bend=.6):
    P,th,u=path(p,ang,L,bend,0,24);return taper(P,w*2.6*np.sqrt(u)*(1-u)+.02,False).buffer(.12)
def heart(cx=0,cy=0,s=10,rot=0):
    t=np.linspace(0,2*PI,120);x=16*np.sin(t)**3;y=-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))
    g=Polygon(np.c_[x,y+2.5]/17*s).buffer(0);return A.translate(A.rotate(g,rot,origin=(0,0)),cx,cy)
def diamond(cx=0,cy=0,a=6,b=8,c=.12,rot=0):
    q=[];pts=[(0,-b),(a,0),(0,b),(-a,0)]
    for i in range(4):
        p0,p1=np.array(pts[i],float),np.array(pts[(i+1)%4],float);m=(p0+p1)/2*(1-c)
        for t in np.linspace(0,1,12,endpoint=False): q.append((1-t)**2*p0+2*t*(1-t)*m+t*t*p1)
    return A.translate(A.rotate(Polygon(q),rot,origin=(0,0)),cx,cy)
def spade(cx=0,cy=0,s=10,rot=0):
    g=U([A.scale(heart(0,-.12*s,s*.95),1,-1,origin=(0,0)),Polygon([(0,.1*s),(.38*s,1.0*s),(-.38*s,1.0*s)])]);return A.translate(A.rotate(g,rot,origin=(0,0)),cx,cy)
def club(cx=0,cy=0,s=10,rot=0):
    r=.43*s;g=U([Point(0,-.48*s).buffer(r),Point(-.47*s,.2*s).buffer(r),Point(.47*s,.2*s).buffer(r),Point(0,0).buffer(.3*s),Polygon([(0,0),(.36*s,1.0*s),(-.36*s,1.0*s)])]);return A.translate(A.rotate(g,rot,origin=(0,0)),cx,cy)
def disc(x,y,r): return Point(x,y).buffer(r,48)
def ring(r,w,x=0,y=0): return disc(x,y,r+w/2).difference(disc(x,y,r-w/2))
def outline(g,w,off=0): return g.buffer(off,join_style=1).difference(g.buffer(off-w,join_style=1))
def rrect(x,y,r): return box(-x+r,-y+r,x-r,y-r).buffer(r,24)
def smooth(pts,closed=True,n=14):
    P=np.array(pts,float);m=len(P);o=[]
    for i in range(m if closed else m-1):
        g=lambda j:P[j%m] if closed else P[min(max(j,0),m-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(P[-1])
    return np.array(o)
mx=lambda g:A.scale(g,-1,1,origin=(0,0)); my=lambda g:A.scale(g,1,-1,origin=(0,0)); r180=lambda g:A.scale(g,-1,-1,origin=(0,0))
def s4(*g): g=U(g);return U([g,mx(g),my(g),r180(g)])
def s2(*g): g=U(g);return U([g,r180(g)])
def rad(g,n,off=0): return U([A.rotate(g,off+360*i/n,origin=(0,0)) for i in range(n)])
class Back:
    def __init__(s,mirror=True): s.W=Polygon(); s.mirror=mirror
    def add(s,g,halo=1.1): s.W=(s.W.difference(g.buffer(halo)) if halo else s.W).union(g).buffer(0)
    def cut(s,g): s.W=s.W.difference(g).buffer(0)
    def clear(s,g): s.cut(g)
    def frame(s,insets): # list of (inset, width) white lines
        for i,w in insets: s.add(outline(rrect(HX-i,HY-i,max(5-i*.4,.6)),w),0)
    def save(s,name):
        W=s.W.intersection(rrect(HX,HY,5)); W=U([p for p in (W.geoms if hasattr(W,'geoms') else [W]) if p.geom_type=='Polygon' and p.area>.35])
        # remove hair-thin gaps and slivers that would not print
        W=W.buffer(.2).buffer(-.5).buffer(.3); W=U([p for p in (W.geoms if hasattr(W,'geoms') else [W]) if p.area>.6]); W=(U([W,r180(W)]) if not s.mirror else s4(W))
        s.raw=0;err=W.symmetric_difference(r180(W)).area/W.area; errm=W.symmetric_difference(mx(W)).area/W.area
        d=''
        for p in (W.geoms if hasattr(W,'geoms') else [W]):
            for r in [p.exterior,*p.interiors]:
                c=np.asarray(r.simplify(.025).coords)[:-1];d+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in c)+'Z'
        open(name+'.path','w').write(d);print(name,f'180deg error {err:.5%}  mirror error {errm:.3%}  white {W.area/(4*HX*HY):.0%}  {len(d)//1000}kB',flush=True)
def along(hx,hy,step,fn):
    """fn(x,y,rot) placed evenly on a rectangle, symmetric"""
    o=[];n=2*round(hx/step);m=2*round(hy/step)
    for i in range(1,n): x=-hx+2*hx*i/n;o+=[fn(x,-hy,0,i),fn(x,hy,180,i)]
    for i in range(1,m): y=-hy+2*hy*i/m;o+=[fn(-hx,y,270,i),fn(hx,y,90,i)]
    return U(o)
def grow(region,occ,stems,rng,sizes=((60,40),(44,60),(32,120),(22,200),(15,260)),gap=1.5,w=2.0,leaves=500,dots=700,leafy=True,rmax=1.25):
    """Grow scrolling vines inside region. stems: list of (P,theta,width)."""
    geoms=[occ] if occ is not None and not occ.is_empty else [];out=[];shapely.prepare(region)
    def ok(g,p,ex):
        if not region.contains(g): return False
        h=g.difference(Point(p).buffer(ex)) if ex else g
        return not h.is_empty and (not geoms or shapely.distance(np.array(geoms,dtype=object),h).min()>gap)
    for L,tries in sizes:
        for _ in range(tries):
            P,th,sw=stems[rng.integers(len(stems))];i=int(rng.uniform(.04,.8)*(len(P)-1));side=rng.choice([-1,1])
            ww=max(1.05,min(w*(L/50)**.45,sw*.95));l=L*rng.uniform(.85,1.15)
            g,Q,t=curl(P[i],th[i]+side*rng.uniform(.25,.8),l,side*(1 if rng.random()<.75 else -1),rng.uniform(1.05,1.35),ww)
            g=g.simplify(.04)
            if not region.contains(g): continue
            if ok(g,P[i],sw/2+gap+1.6):
                full=[g]
                if leafy and L>18:
                    for f in (.12,.24,.36,.48):
                        j=int(f*(len(Q)-1));s0=-np.sign(t[-1]-t[0]);lf=leaf(Q[j],t[j]+s0*.75,l*.2*(1.15-f),l*.072,-s0*.9)
                        if ok(lf,Q[j],ww/2+gap+.9): full.append(lf)
                g=U(full);out.append(g);geoms.append(g);stems.append((Q,t,ww))
    for _ in range(leaves):
        P,th,sw=stems[rng.integers(len(stems))];i=int(rng.uniform(0,.9)*(len(P)-1));side=rng.choice([-1,1]);l=rng.uniform(5,12)
        g=leaf(P[i],th[i]+side*rng.uniform(.5,1.0),l,l*.32,-side*.8)
        if ok(g,P[i],sw/2+gap+.9): out.append(g);geoms.append(g)
    x0,y0,x1,y1=region.bounds;arr=np.array(geoms,dtype=object)
    for _ in range(dots):
        q=Point(rng.uniform(x0,x1),rng.uniform(y0,y1))
        if not region.contains(q): continue
        r=min(shapely.distance(np.array(geoms,dtype=object),q).min()-gap,region.exterior.distance(q),rmax)
        if r>.75: g=q.buffer(r,12);out.append(g);geoms.append(g)
    return U(out)
