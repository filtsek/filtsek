from eng import *
# ------------------------------------------------------------------ hands: wrist at (0,0), fingers towards +x, about 24 long
def finger(d,p,w0=4.4,w1=3.3,nail=False,shade=1,fill=W):
    P=resample(arr(p,10),40);w=np.linspace(w0,w1,40)
    g=taper(P,w);d.fill(g,fill,.95)
    T=P[-1]-P[-6];T/=np.hypot(*T);N=np.array([-T[1],T[0]])
    if shade:
        q=P[12:34]+np.c_[-np.gradient(P[12:34],axis=0)[:,1],np.gradient(P[12:34],axis=0)[:,0]]/np.hypot(*np.gradient(P[12:34],axis=0).T)[:,None]*w[12:34,None]*.26*shade
        d.line(q,.55,L,'both',False)
    if nail: d.stroke([P[-1]-T*1.9+N*.85*0-N*w1*.24,P[-1]+T*.2-N*w1*.2,P[-1]+T*.2+N*w1*.2,P[-1]-T*1.9+N*w1*.24],.4)
    return g
def root(d,x,y): d.fill(A.rotate(A.scale(disc(x,y,2.3),1.35,1),-35),W,0)
def palm(d,p,fill=W): return d.fill(p,fill,.95,sm=True,n=8)
def h_grip(d,rod=None,tilt=0):
    """fist around a rod that passes through (14,0); call rod() to draw the rod behind the fingers"""
    finger(d,[(3,-3.4),(9,-8.6),(12.5,-8.4)],5,4.2,shade=0)
    if rod: rod()
    palm(d,[(-3,-4.4),(3,-5),(9,-7.6),(12.4,-7),(13,0),(12.4,8),(8,8.8),(3,5.4),(-3,4.4)])
    d.hatch([(-2,4.4),(3,5.2),(8,8.4)],[(1.5,-4.5),(3,-6)],8,.75);d.hatch([(-2.4,-3),(-2.4,3)],[(5,0)],3,.5)
    for i,(y,l,w) in enumerate(((7.0,17.2,3.7),(3.2,18.6,4.2),(-1.0,19.0,4.4),(-5.3,18.2,4.4))): finger(d,[(10,y*.92),(14.5,y-.7),(l,y+.1)],w,w*.88,shade=1);
    finger(d,[(4,-5.2),(9.5,-9.6),(16.2,-9.4)],4.9,3.7,True,-1);root(d,4,-4.4)
def h_flat(d,spread=1.0):
    F=[((10,5),(16.5,8.0),(20.5,10.4)),((11,2),(18.5,3.6),(24.6,4.8)),((11,-1.2),(19,-1.0),(26,-.6)),((10,-4.2),(18,-5.4),(24.2,-6.0))]
    finger(d,[(3,-4),(8,-9.4),(14,-11.6)],5,3.5,True,-1)
    palm(d,[(-3,-4),(3,-4.6),(7,-6.6),(12,-6.6),(13,0),(11.6,6.4),(6,6.6),(2,4.4),(-3,4)])
    for i,f in enumerate(F): finger(d,[(x,y*(1 if x<12 else spread)) for x,y in f],[3.8,4.2,4.4,4.3][i],[2.6,2.9,3.0,3.0][i],True,1)
    d.fill([(3,-3),(12,-5),(12,5),(4,4)],W,0,sm=True)
    d.hatch([(-2.4,4),(3,4.4),(8,6.4)],[(2.5,-3.4),(4,-4)],7,.7);d.line([(5.5,-3.8),(9,-3.9),(12,-4.6)],.55);d.line([(6,-.6),(9,-.8),(12.4,-.9)],.55);d.line([(6,2.4),(9,2.4),(12,2.6)],.55)
def h_pinch(d,item=None):
    """delicate grip: thumb and first finger meet at about (19.5,-7)"""
    finger(d,[(8,4.4),(13,8.4),(12.6,13)],3.7,2.7,True);finger(d,[(9.5,2.6),(16.6,5.6),(17.6,10.6)],4.0,2.9,True);finger(d,[(10,0),(18.6,.8),(21.6,5.2)],4.2,3.0,True)
    palm(d,[(-3,-4),(3,-4.6),(8,-6.6),(12,-5),(12.6,0),(10.6,5.6),(6,6.4),(2,4.4),(-3,4)])
    if item: item()
    finger(d,[(9.6,-3.4),(16.6,-3.6),(20.6,-7.4)],4.3,3.0,True,1)
    d.fill([(3,-3.4),(11,-4.6),(11.4,3.8),(4,4)],W,0,sm=True)
    finger(d,[(3,-3.6),(9.4,-9.6),(18.4,-8.6)],4.9,3.2,True,-1);root(d,3,-2.8)
    d.hatch([(-2.4,4),(3,4.4),(8,6.0)],[(2.5,-3.4),(4,-4)],7,.7)
def h_cup(d,item=None):
    """hand held out palm up; something can rest at (15,-3)"""
    finger(d,[(6,-1),(9,-7),(12.4,-10.6)],4.8,3.4,True,1)
    if item: item()
    for f,w in (([(9,-.6),(18,-.4),(24.6,-4.6)],4.2),([(9,1.6),(18,2.4),(24.8,-.6)],4.2),([(8,3.6),(16.6,5.4),(22.8,3.2)],4.0),([(6,5),(13.6,8.0),(19.2,6.8)],3.6)): finger(d,f,w,w*.72,True,1)
    palm(d,[(-3,-4),(3,-3.6),(9,-2.4),(12,1),(10,6.4),(5,6.6),(1,4.6),(-3,4)]);d.hatch([(-2.4,4),(3,5),(9,6.6)],[(2.5,-3.4),(3.4,-3.4)],8,.7)
def h_up(d):
    """graceful raised hand"""
    finger(d,[(8,4.6),(14,8.6),(17.6,13.0)],3.6,2.4,True);finger(d,[(9.5,2.4),(18,4),(22.6,8.2)],4.0,2.6,True);finger(d,[(10,-.8),(19,-1.4),(25.6,1.2)],4.2,2.7,True);finger(d,[(9.6,-4),(18,-7.4),(25.4,-8.4)],4.2,2.7,True)
    palm(d,[(-3,-4),(3,-4.6),(7,-6.6),(12,-6),(13,0),(10.8,5.8),(6,6.4),(2,4.4),(-3,4)]);d.fill([(4,-3),(13.6,-5.2),(14.4,0),(12.6,4.4),(5,4)],W,0,sm=True)
    finger(d,[(3,-3.6),(7.4,-9.8),(12.8,-13.6)],4.8,3.1,True,-1);root(d,3.2,-2.8);d.hatch([(-2.4,4),(3,4.4),(8,6.0)],[(2.5,-3.4),(4,-4)],7,.7)
# ------------------------------------------------------------------ crowns, hair, beards (head coordinates)
def crown(d,cx,y,w,h,pts,fill,band=NAVY,tip=None,curve=2.2,flare=1.18,line=L,jewel=None):
    """pts: list of (position -1..1, height 0..1). y is the bottom edge at the centre"""
    bot=lambda u:(cx+u*w,y-curve*u*u);up=lambda u,k:(cx+u*w*(1+(flare-1)*k),y-curve*u*u-h*k)
    back=[up(u,.52+.10*math.cos(3*u)) for u in np.linspace(-1,1,30)]+[(cx+u*w*1.02,y-6.5+curve*.9*(1-u*u)-3) for u in np.linspace(1,-1,30)]
    e=[]
    for i,(u,k) in enumerate(pts):
        e.append(up(u,k))
        if i<len(pts)-1:
            v,kk=pts[i+1];m=(u+v)/2
            for a in np.linspace(-1,1,9)[1:-1]: mm=m+a*(v-u)*.38;e.append(up(mm,.44+.16*a*a))
    g=[bot(u) for u in np.linspace(1,-1,30)]
    d.fill(np.r_[np.array(e),np.array(g)],fill,1.1)
    with d.clip(np.r_[np.array(e),np.array(g)]):
        b=[bot(u) for u in np.linspace(-1.05,1.05,30)]
        band_=[(x,yy-h*.27) for x,yy in b]
        d.fill(np.r_[np.array(b),np.array(band_)[::-1]],band,.8);d.stroke([(x,yy-h*.36) for x,yy in b],.45,sm=False)
        for (u,k) in pts: d.line([up(u,.42),up(u,k*.9)],.8,L,'in',False)
        d.hatch([up(-1.0,.2),up(-1.0,.5),up(-1.0,.95)],[(4,0),(3.4,.6)],6,.7);d.hatch([up(1.0,.2),up(1.0,.5),up(1.0,.95)],[(-2.6,0),(-2.4,.6)],5,.6)
    n=7
    for i in range(n):
        u=-0.84+1.68*i/(n-1);x,yy=bot(u);yy-=h*.135
        if jewel: jewel(x,yy,i)
        else: d.fill(diamond(x,yy,1.5,1.7) if i%2 else disc(x,yy,1.0),SAND if band!=SAND else NAVY,.4)
    for (u,k) in pts:
        if tip: x,yy=up(u,k);tip(x,yy,u)
def lock(d,A_,B_,n,fill,line=L,w=.85,lw=1.0,**k): return d.ribbon(A_,B_,n,fill,line,w,lw,**k)

# ------------------------------------------------------------------ clothing
def limb(d,a,b,wa,wb,fill,bulge=(2,2),hi=None,n=9,line=L,crease=1,side=1,w=1.1):
    """one sleeve section from a to b; shaded on one side"""
    a=np.array(a,float);b=np.array(b,float);T=b-a;l=np.hypot(*T);T/=l;N=np.array([-T[1],T[0]]);u=np.linspace(0,1,40)[:,None];c=a+(b-a)*u
    h=(wa+(wb-wa)*u)/2;e=np.sin(PI*u);A1=c+N*(h+bulge[0]*e);B1=c-N*(h+bulge[1]*e)
    cap=lambda P,Q,k:np.array([(P+Q)/2+(P-Q)/2*math.cos(t)+T*k*np.hypot(*(P-Q))/2*math.sin(t) for t in np.linspace(0,PI,14)])
    g=Polygon(np.r_[A1,cap(A1[-1],B1[-1],.45)[1:-1],B1[::-1],cap(B1[0],A1[0],-.75)[1:-1]]).buffer(0);d.fill(g,fill,w)
    with d.clip(g):
        S,O=(A1,B1) if side>0 else (B1,A1);v=(O-S)
        d.hatch(S,[v[2]*.62+T*3,v[20]*.5+T*3,v[-3]*.62+T*3],max(6,int(l/2.0)),1.15,line,.45,False)
        if crease:
            for k in range(3): p=S[1]+T*(k*2.6);d.line([p,p+(O[1]-S[1])*.42+T*(2.4+k),p+(O[1]-S[1])*.8+T*(6+2*k)],1.3,line,'in')
            for k in range(3): p=S[-1]-T*(1.5+k*2.8);d.line([p,p+(O[-1]-S[-1])*.4-T*1.6,p+(O[-1]-S[-1])*.75-T*(3.4+k)],1.1,line,'in')
        if hi:
            for k in range(3): f=.70+.09*k;d.line((S+(O-S)*f)[6+4*k:34-3*k],.7,hi,'both',False)
    return g
def cuff(d,p,ang,w,l,fill,kind='band',trim=BEIGE):
    with d.g(f'translate({p[0]} {p[1]}) rotate({ang})'):
        if kind=='band':
            d.fill([(-l,-w*.52),(0,-w*.60),(1.2,0),(0,w*.60),(-l,w*.52),(-l+1.2,0)],fill,1.0,sm=False);d.stroke([(-l*.30,-w*.58),(-l*.30+1.2,0),(-l*.30,w*.58)],.55);d.stroke([(-l*.75,-w*.53),(-l*.75+1.2,0),(-l*.75,w*.53)],.55)
            for y in (-.34,0,.34): d.fill(disc(-l*.52+1.0,y*w,.95),trim,.35)
        elif kind=='flare':
            pts=[(-l,-w*.40)]+[(1.5*(i%2)+1.0-abs(i-5)*.18,-w*.72+w*1.44*i/10) for i in range(11)]+[(-l,w*.40)]
            d.fill(pts,fill,1.0)
            for i in range(1,10): d.line([(-l+.6,-w*.38+w*.76*i/10),(.2,-w*.68+w*1.36*i/10)],.75,L,'swell',False)
            d.fill(rrect(1.7,w*.46,1).__class__([(x-l,y) for x,y in rrect(1.7,w*.46,1).exterior.coords]),trim,.9)
        elif kind=='fur':
            pts=[]
            for i in range(26):
                a=2*PI*i/26;r=1+.13*(i%2);pts.append((-l/2+math.cos(a)*l*.62*r,math.sin(a)*w*.62*r))
            d.fill(pts,fill,1.0,sm=True,n=4)
            for i in range(14): x,y=d.r.uniform(-l*.85,-.5),d.r.uniform(-w*.45,w*.45);d.line([(x,y),(x+1.2,y+.5),(x+2.3,y+.2)],.6)
def cloth(d,P,fill,folds=(),line=L,hi=None,w=1.15,sm=True,star=0,starc=SAND,stars=6):
    """garment piece with fold lines: each fold is a list of points, thick to thin"""
    g=Polygon(arr(P,12,True) if sm else P).buffer(0);d.fill(g,fill,w)
    with d.clip(g):
        if star: d.dots(g.buffer(-1.5),star,starc,(.22,.48),2.6,stars,(1.2,2.0))
        for f in folds: d.line(f,2.0,line,'both')
        if hi:
            for f in hi: d.line(f,.8,MIST if fill in(NAVY,L) else W,'both')
    return g
def band(d,C,w,fill,pat='dots',trim=SAND,edge=None,step=6,line=L):
    """decorated strip along a curve"""
    P=resample(arr(C) if len(C)>2 else C,120);g=taper(P,np.full(120,w),False);d.fill(g,fill,1.1);
    for k in (.36,-.36): 
        T=np.gradient(P,axis=0);T/=np.hypot(*T.T)[:,None];d.stroke(P+np.c_[-T[:,1],T[:,0]]*w*k,.5,line if fill not in (L,) else trim,False)
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(1,int(s[-1]/step))
    with d.clip(g):
        for i in range(n+1):
            q=s[-1]/2+(i-n/2)*s[-1]/n;x=np.interp(q,s,P[:,0]);y=np.interp(q,s,P[:,1]);j=min(118,int(np.searchsorted(s,q)));t=P[min(j+1,119)]-P[max(j-1,0)];a=math.degrees(math.atan2(t[1],t[0]))
            with d.g(f'translate({x:.2f} {y:.2f}) rotate({a:.1f})'):
                r=w*.2
                if pat=='dots': d.fill(disc(0,0,r),trim,.4)
                elif pat=='stars': d.fill(star4(0,0,w*.32,.28) if i%2 else disc(0,0,w*.07),trim,0)
                elif pat=='moons': d.fill(crescent(0,0,w*.24,90 if i%2 else -90),trim,.3)
                elif pat=='dia': d.fill(diamond(0,0,step*.40,w*.27,0),trim,.45);d.fill(disc(0,0,w*.07),line,0)
                elif pat=='chev': d.stroke([(-step*.35,-w*.3),(step*.12,0),(-step*.35,w*.3)],w*.12,trim,False)
                elif pat=='rope': d.line([(-step*.7,w*.5),(-step*.1,.08*w),(step*.1,-.08*w),(step*.7,-w*.5)],1.1,line,'flat')
                elif pat=='leaf':
                    for q2 in(-1,1): d.fill(leaf((-step*.3,q2*.2),q2*.75,w*.42,w*.12,-q2*.5),trim,.3)
                elif pat=='sun':
                    d.fill(star4(0,0,w*.32,.62,8),trim,.3);d.fill(disc(0,0,w*.12),line,0)
                elif pat=='heart': d.fill(heart(0,0,w*.24,-90),trim,.35)
                elif pat=='wave': d.stroke([(-step*.5,0),(-step*.25,-w*.2),(0,0),(step*.25,w*.2),(step*.5,0)],w*.1,trim)
    return g
def seam(theta): 
    a=math.radians(theta);c,s=math.cos(a),math.sin(a);R=260;return [(-R*c,-R*s),(R*c,R*s),(R*c+R*s,R*s-R*c),(-R*c+R*s,-R*s-R*c)]
def court(theta,base,sash,over,seed=1):
    """draw the upper half, then the same half turned round"""
    b=D(seed);base(b);o=D(seed+7);over(o);s=D(seed+3);half=Polygon(seam(theta));u=b.sil.intersection(half);u=U([u,r180(u)]).buffer(.6)
    with s.clip(u): sash(s)
    f=D();h=b.svg();v=o.svg()
    for t in ('','rotate(180)'):
        with f.g(t or 'rotate(0)'):
            with f.clip(Polygon(seam(theta))): f.raw(h)
    for t in (0,180):
        with f.g(f'rotate({t})'):
            with f.clip(box(0,-160,120,160)): f.raw(s.svg())
    f.fill(disc(0,0,6.6),BEIGE,1.1);f.fill(disc(0,0,4.9),L,.6);f.fill(star4(0,0,4.6,.36,8),SAND,0)   # boss where the two halves meet
    for t in ('','rotate(180)'):
        with f.g(t or 'rotate(0)'): f.raw(v)
    with f.clip(Polygon(seam(theta))): f.raw(v)   # each half lies on top on its own side
    return f.svg()
