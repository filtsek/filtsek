"""Small engraving engine: flat shapes, navy key line, tapered cut lines. Card units (225 x 314), centre 0,0."""
from orn import *
from contextlib import contextmanager
L='#1A2140'; NAVY='#3C4770'; BEIGE='#C7A577'; SAND='#E6D3B3'; MIST='#B9BFD3'; W='#FFFFFF'; TAN='#A98455'
def arr(p,n=14,closed=False): return smooth(p,closed,n)
def dd(p,close=True):
    if hasattr(p,'geom_type'):
        o=''
        for q in getattr(p,'geoms',[p]):
            if q.geom_type!='Polygon': continue
            for r in [q.exterior,*q.interiors]: o+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in np.asarray(r.simplify(.02).coords)[:-1])+'Z'
        return o
    return 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in np.asarray(p,float))+('Z' if close else '')
def resample(P,n):
    P=np.asarray(P,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,s[-1],n);return np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]
def prof(kind,n):
    u=np.linspace(0,1,n)
    return {'both':np.sin(PI*u)**.7,'in':(1-u)**.8,'out':u**.8,'flat':np.ones(n),'swell':.35+.65*np.sin(PI*u),'late':(u*(1-u**6))**.7*1.1}[kind]
_id=[0]
class D:
    def __init__(s,seed=1): s.o=[];s.r=np.random.default_rng(seed)
    def raw(s,x): s.o.append(x)
    def fill(s,p,f,w=1.0,stroke=L,sm=False,n=14):
        if sm: p=arr(p,n,True)
        s.o.append(f'<path d="{dd(p)}" fill="{f}" fill-rule="evenodd"'+(f' stroke="{stroke}" stroke-width="{w:.2f}" stroke-linejoin="round"/>' if w else '/>'));return p
    def line(s,p,w=.8,c=L,k='both',sm=True,mn=.12):
        P=arr(p,10) if sm and len(p)>2 else np.asarray(p,float)
        P=resample(P,max(12,min(60,len(P))));s.fill(taper(P,np.maximum(prof(k,len(P))*w,mn),False),c,0)
    def stroke(s,p,w=1,c=L,sm=True,close=False,cap='round'):
        P=arr(p,10,close) if sm and len(p)>2 else p;s.o.append(f'<path d="{dd(P,close)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="{cap}"/>')
    @contextmanager
    def g(s,t): s.o.append(f'<g transform="{t}">');yield;s.o.append('</g>')
    @contextmanager
    def clip(s,p):
        _id[0]+=1;i=f'c{_id[0]}';s.o.append(f'<clipPath id="{i}"><path d="{dd(p)}" clip-rule="evenodd"/></clipPath><g clip-path="url(#{i})">');yield;s.o.append('</g>')
    def ribbon(s,A_,B_,n,fill,line=L,w=.9,lw=1.0,t=(0,.25,.7,1),k='both',edge=L):
        """cloth or hair between two guide curves, with cut lines flowing along"""
        a=resample(arr(A_) if len(A_)>2 else A_,50);b=resample(arr(B_) if len(B_)>2 else B_,50)
        s.fill(np.r_[a,b[::-1]],fill,lw,edge)
        for i in range(n):
            f=(i+1)/(n+1);t0=s.r.uniform(t[0],t[1]);t1=s.r.uniform(t[2],t[3]);j=slice(int(t0*49),max(int(t1*49)+1,int(t0*49)+6));s.line((a*(1-f)+b*f)[j],w*s.r.uniform(.75,1.15),line,k,False)
        return a,b
    def hatch(s,curve,vec,n,w=.8,c=L,var=.35,sm=True,t=(0,1),bend=0):
        """wedge-shaped shading lines growing from an edge; vec is a direction or a list of directions to blend"""
        C=resample(arr(curve) if sm and len(curve)>2 else curve,200);V=np.atleast_2d(np.asarray(vec,float));x=np.linspace(0,1,len(V))
        for i in range(n):
            u=t[0]+(t[1]-t[0])*(i+.5)/n;p=C[int(u*199)];v=np.array([np.interp(u,x,V[:,0]),np.interp(u,x,V[:,1])])*(1-var*s.r.random())*(.55+.45*math.sin(PI*(i+.7)/(n+.4)))
            q=p+v*.5+np.array([-v[1],v[0]])*bend;s.line([p,q,p+v],w,c,'in')
    def dots(s,poly,n,c,r=(.22,.5),gap=2.2,stars=0,sr=(1.2,2.2)):
        poly=poly if hasattr(poly,'geom_type') else Polygon(poly).buffer(0);x0,y0,x1,y1=poly.bounds;P=[];tr=0;o=[]
        while len(P)<n and tr<n*30:
            tr+=1;q=(s.r.uniform(x0,x1),s.r.uniform(y0,y1))
            if poly.contains(Point(q)) and all(math.hypot(q[0]-a,q[1]-b)>gap for a,b in P):
                P.append(q);o.append(star4(*q,s.r.uniform(*sr)) if len(P)<=stars else disc(*q,s.r.uniform(*r)).simplify(.03))
        if o: s.fill(U(o),c,0)
    def svg(s): return ''.join(s.o)
def star4(x,y,r,inner=.2,n=4,rot=0):
    q=[]
    for i in range(2*n):
        a=PI*i/n+rot-PI/2;rr=r*inner if i%2 else r;q.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    return Polygon(q)
def crescent(x,y,r,rot=0,off=.42,ri=.82): return A.translate(A.rotate(disc(0,0,r).difference(disc(r*off,0,r*ri)),rot,origin=(0,0)),x,y)
def tf(x,y,rot=0,s=1,flip=False): return f'translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})'
# ------------------------------------------------------------------ faces (eye line y=0, chin y=20)
def eye(d,x,y,w,h=2.3,dx=0,lash=0,out=1,heavy=0,iris=NAVY):
    """out=+1 when the outer corner is on the right"""
    a,b=(x-w/2*out,y+.35),(x+w/2*out,y-.15)
    top=[a,(x-w*.18*out,y-h*.62),(x+w*.2*out,y-h*.6),b];bot=[a,(x-w*.1*out,y+h*.42),(x+w*.25*out,y+h*.36),b]
    al=np.r_[arr(top),arr(bot)[::-1]]
    d.fill(al,W,0)
    with d.clip(al):
        r=h*.60;d.fill(disc(x+dx,y-h*.12,r),iris,.35);d.fill(disc(x+dx,y-h*.12,r*.5),L,0);d.fill(disc(x+dx+r*.35,y-h*.12-r*.35,r*.24),W,0)
    d.line(top,1.0+.25*lash,L,'swell');d.line(bot,.42)
    d.line([(x-w*.42*out,y-h*.62),(x,y-h*1.12),(x+w*.45*out,y-h*.62)],.5+heavy*.3)
    if lash: d.line([b,(x+w*.62*out,y-h*.42),(x+w*.70*out,y-h*.72)],.9,L,'in');
    d.line([(x-w*.32*out,y+h*.85),(x+w*.05*out,y+h*1.02),(x+w*.4*out,y+h*.72)],.4)
def brow(d,pts,w=1.7): d.line(pts,w,L,'late')
def face34(d,fem=False,age=0,mood=0,skin=W):
    """three-quarter view looking to the right"""
    c=[(-10.5,-15),(0,-18),(8.4,-14),(10.2,-6.5),(9.2,-1.6),(10.3,3.2),(9.4,9),(7.6,14.6),(4.6,19.2),(1.2,20.2),(-3.5,18),(-9.6,11.5),(-12,3),(-12.4,-6)] if fem else \
      [(-11,-15),(0,-18),(8.8,-14),(10.9,-6.2),(9.5,-1.6),(10.9,3.4),(10,9.6),(9.0,15),(6.4,20.2),(1.4,21.4),(-4.5,19),(-11,12.6),(-12.8,3),(-13,-6)]
    f=arr(c,14,True);d.fill(f,skin,1.0)
    with d.clip(f):
        d.hatch([(-13,-9),(-12.6,3),(-10.4,12),(-3.8,18.6)],[(6,2.2),(8.5,1.0),(7.5,-2.8),(4.2,-4.2)],15 if fem else 19,.95)
        d.hatch([(9.6,-1),(10.5,3.4),(9.6,9.6)],[(-2.2,.8),(-2.6,.6)],6,.6)
        if not fem: d.hatch([(-7,7.5),(-3.2,10),(-1.2,14)],[(3.6,-2.2),(3.2,-1)],5,.6)
        if age: 
            for y in (-10,-12.4): d.line([(-3,y+.4),(2.5,y-.5),(7,y+.3)],.5)
    eye(d,-2.6,0,6.6,2.7 if fem else 2.4,.9,fem,-1,age);eye(d,6.8,-.1,4.1,2.6 if fem else 2.3,.5,fem,1,age)
    m=mood*1.3
    if fem: brow(d,[(.3,-3.9),(-3.2,-5.6),(-7.4,-4.0)],1.25);brow(d,[(5.2,-4.0),(7.6,-5.4),(9.8,-4.1)],1.1)
    else: brow(d,[(.8,-3.2+m),(-3,-5.0),(-7.8,-3.6)],2.2);brow(d,[(5,-3.4+m),(7.8,-5.0),(10.2,-3.6)],1.9)
    # nose
    d.line([(4.0,-3.6),(3.7,-.4),(5.0,3.2),(7.2,6.6),(7.7,8.2),(6.4,9.3),(4.8,9.2)],.95 if not fem else .8,L,'swell')
    d.line([(2.2,9.0),(1.4,7.6),(2.6,6.4)],.75);d.line([(2.6,9.1),(3.8,8.6),(4.8,9.3)],.9)
    d.hatch([(3.7,-1.5),(4.6,3),(5.4,6)],[(-1.7,1.1),(-2.2,1.4)],6,.55)
    # mouth
    if fem:
        with d.g('translate(-.9 0)'):
            d.fill([(1.6,13.3),(3.2,12.2),(4.7,11.9),(5.5,12.3),(6.3,11.9),(7.6,12.4),(8.3,13.2),(6.8,14.9),(5.2,15.5),(3.6,15.1)],BEIGE,.45,sm=True,n=6);d.line([(1.4,13.3),(4,13.1),(5.5,13.5),(7,13.1),(8.5,13.1)],.85)
            d.line([(3.7,16.9),(5.2,17.2),(6.5,16.8)],.5)
    else: d.line([(1.0,13.5+m*.3),(3.6,13.0),(5.5,13.5),(7.2,13.1),(8.8,13.3+m*.3)],1.1);d.line([(3.2,15.6),(5.3,16.1),(7.2,15.5)],.7);d.line([(3.8,11.9),(5.4,12.4),(7,11.8)],.4)
    d.line([(4.9,10.2),(4.9,11.5)],.45,sm=False)
    return f
def facefront(d,fem=False,age=0,mood=0,skin=W):
    h=[(0,-18),(8.5,-15),(12,-6),(11.8,3),(10,11),(5.4,18.4),(0,20.8)] if fem else [(0,-18),(9,-15),(12.8,-6),(12.6,3),(11.2,12),(6.6,19.4),(0,21.6)]
    f=arr(h+[(-x,y) for x,y in h[-2:0:-1]],14,True);d.fill(f,skin,1.0)
    with d.clip(f):
        d.hatch([(-12.5,-8),(-12.4,3),(-10.6,11.5),(-5,19)],[(5,1.6),(6.5,1.0),(6,-2),(3.4,-3.4)],16,.9)
        d.hatch([(12.5,-4),(12.4,4),(10.8,11.5),(5.4,18.8)],[(-2.6,.9),(-3.4,.4),(-3,-1.6)],11,.65)
        if age:
            for y in (-9.5,-12): d.line([(-5,y+.4),(0,y-.4),(5,y+.4)],.5)
            d.line([(-1.1,-4.6),(-.8,-6.8)],.6,sm=False);d.line([(1.1,-4.6),(.8,-6.8)],.6,sm=False)
    for q in(-1,1):
        eye(d,q*5.4,0,6.2,2.7 if fem else 2.35,0,fem,q,age)
        if fem: brow(d,[(q*2.5,-3.8),(q*5.6,-5.6),(q*9.6,-4.0)],1.25)
        else: brow(d,[(q*2.0,-3.0+mood*1.2),(q*5.4,-5.0),(q*10,-3.4)],2.2)
        d.line([(q*1.0,8.9),(q*2.7,8.8),(q*2.6,7.0)],.8);
        if age: d.line([(q*3.6,8.5),(q*5.4,10.6),(q*5.8,12.6)],.5)
    d.line([(-1.6,-3.2),(-1.2,1),(-1.7,5.2),(-2.7,7.2)],.9,L,'swell');d.hatch([(-1.5,-1.5),(-1.3,2),(-1.8,5.6)],[(-1.6,.9),(-2.2,1.3)],6,.55)
    d.line([(-1.0,8.9),(0,9.6),(1.0,8.9)],.9);d.line([(1.2,1),(1.5,5)],.35,sm=False)
    if fem:
        d.fill([(-3.9,13.2),(-1.6,12.0),(0,12.4),(1.6,12.0),(3.9,13.2),(1.9,15.2),(0,15.6),(-1.9,15.2)],BEIGE,.45,sm=True,n=6);d.line([(-4.2,13.1),(-1.6,13.3),(0,13.7),(1.6,13.3),(4.2,13.1)],.85);d.line([(-1.4,17.1),(0,17.4),(1.4,17.1)],.5)
    else: d.line([(-4.6,13.5),(-1.6,13.2),(0,13.7),(1.6,13.2),(4.6,13.5)],1.1);d.line([(-2,15.9),(0,16.4),(2,15.9)],.7)
    return f
def faceprof(d,fem=False,age=0,mood=0,skin=W):
    """profile looking right"""
    c=[(-8,-15),(0,-18),(6.8,-14.5),(9.0,-7.5),(8.6,-4.6),(8.0,-2.4),(9.4,1.2),(12.2,5.6),(12.6,7.0),(9.6,8.8),(9.4,10.2),(10.9,11.8),(9.6,13.2),(10.5,14.6),(8.8,16.4),(9.2,18.6),(7.2,20.8),(3.6,20.6),(-3.6,15.6),(-7,9),(-8.6,0)] if fem else \
      [(-8.5,-15),(0,-18),(7,-14.5),(9.4,-7.8),(10,-5),(8.4,-2.4),(10.8,1.6),(14.0,5.4),(14.0,7.6),(10.2,9.0),(10.0,10.6),(11.2,12.0),(9.8,13.2),(10.8,14.8),(9.0,16.4),(10.4,18.8),(8.4,21.6),(4,21.8),(-4,17),(-8,9.6),(-9,0)]
    f=arr(c,10,True);d.fill(f,skin,1.0)
    with d.clip(f):
        d.hatch([(-9,-6),(-8,8),(-4,16.4),(4,21.6)],[(6,2),(8,.4),(6.4,-3.4),(3,-4.4)],18,.95)
        d.hatch([(1,6),(3,9),(4.4,13)],[(2.8,-1.8),(2.6,-.8)],5,.6)
        if age:
            for y in (-9.5,-11.8): d.line([(1,y),(5,y-.6),(8.6,y+.2)],.5)
    x=5.2
    al=np.r_[arr([(2.2,.5),(4.4,-1.8),(7.4,-1.5)]),arr([(7.1,.9),(4.6,1.3),(2.2,.5)])];d.fill(al,W,0)
    with d.clip(al): d.fill(A.scale(disc(6.3,-.3,1.5),.7,1),NAVY,.35);d.fill(A.scale(disc(6.5,-.3,.8),.7,1),L,0)
    d.line([(1.6,.6),(4.2,-1.9),(7.8,-1.8)],1.1+.2*fem,L,'swell');d.line([(2.2,.6),(4.6,1.4),(7.0,1.0)],.42);d.line([(2.4,-1.9),(4.6,-3.2),(7.2,-2.9)],.5)
    if fem: d.line([(2.2,.3),(.8,-.4),(.2,-1.4)],.9,L,'in')
    brow(d,[(8.6,-4.0+mood),(5.4,-5.6),(.6,-4.0)],1.3 if fem else 2.2);d.line([(3,2.6),(5,3.0),(7,2.4)],.4)
    d.line([(9.0,8.6),(7.6,8.2),(7.5,6.6),(8.8,5.9)],.8);d.line([(9.4,8.4),(10.6,7.9),(11.4,8.2)],.8)
    if fem: d.fill([(6.3,13.1),(8.6,11.9),(10.8,11.8),(9.6,13.2),(10.4,14.6),(8.4,15.0)],BEIGE,.45,sm=True,n=6)
    d.line([(5.6,13.4),(8,13.0),(9.8,13.2)],1.0);d.line([(7.6,16.6),(8.6,16.2)],.5,sm=False)
    return f
