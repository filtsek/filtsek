from courts import *
from view import render
def bell(d,x,y,r=3.4,c=BEIGE):
    d.fill(disc(x,y,r),c,.95);d.line([(x-r*.9,y+.2),(x,y+.9),(x+r*.9,y+.2)],.8,L,'flat');d.line([(x,y+1),(x,y+r*.8)],1.1,L,'flat',False);d.line([(x-r*.55,y-r*.3),(x-r*.1,y-r*.62)],.7,W,'both',False)
def stripes(d,a,b,w0,w1,bl,br,c1,c2,n=7,wr=1.1,fold=5):
    """puffed, striped sleeve or trouser leg"""
    a=np.array(a,float);b=np.array(b,float);T=b-a;l=np.hypot(*T);T/=l;N=np.array([-T[1],T[0]]);u=np.linspace(0,1,50)[:,None];c=a+(b-a)*u;h=w0/2+(w1-w0)/2*u;e=np.sin(PI*u**.85)**.8
    P=c+N*(h+bl*e);Q=c-N*(h+br*e);g=Polygon(np.r_[P,Q[::-1]]).buffer(0);d.fill(g,c1,wr)
    with d.clip(g):
        for i in range(n):
            f0,f1=i/n,(i+1)/n
            if i%2: d.fill(np.r_[P*(1-f0)+Q*f0,(P*(1-f1)+Q*f1)[::-1]],c2,.7)
        for S,O in((a,1),(b,-1)):
            for k in range(fold*2):
                f=(k+.5)/(fold*2);j=0 if O>0 else 49;p=P[j]*(1-f)+Q[j]*f;q=(P*(1-f)+Q*f);sl=q[1:14+3*(k%2)] if O>0 else q[-2:-14-3*(k%2):-1];d.line(sl,1.1,L,'in',False)
        d.hatch(P,[T*2-N*9,-N*11,-T*2-N*8],int(l/2.2),1.0,L,.4,False)
    d.stroke(P,wr,L,False);d.stroke(Q,wr,L,False)
    return g
def garter(d,p,ang,w,c=L,t=BEIGE):
    with d.g(tf(*p,ang)):
        d.fill([(-3,-w/2-.8),(3,-w/2-.8),(3.6,0),(3,w/2+.8),(-3,w/2+.8),(-2.4,0)],c,1);
        for k in range(-1,2): d.fill(diamond(.4,k*w*.32,1.3,1.9,0),t,0)
def shoe(d,x,y,rot,c,flip=False,sole=L):
    with d.g(tf(x,y,rot,1,flip)):
        P=[(-5,-7),(4,-7.4),(8,-3),(15,1),(23,1.6),(29,-1.4),(30.6,-7),(27,-10.4),(23.6,-8.4),(25,-5.2),(27.6,-6),(27.6,-3.6),(23,-1.8)]
        g=d.fill([(-5.4,-7),(4.4,-7.6),(8.4,-3.4),(15,-.6),(22,-.8),(26,-4),(26,-8.4),(22.6,-10.4),(26,-13),(31,-9),(31,-1.6),(25,5),(14,7),(4,6.4),(-5,7.4),(-8.6,3)],c,1.1,sm=True,n=8)
        with d.clip(g): d.hatch([(-8,4),(4,6.4),(14,7),(25,5),(31,-2)],[(2,-6),(1,-7),(-1,-6),(-4,-3)],20,1.0);d.line([(-3,-6),(4,-3),(12,1),(20,2)],.7,MIST if c in(NAVY,L) else W)
        for i in range(4): d.fill([(-6+i*3,-8),(-7.6+i*3.6,-14+abs(i-1.5)),(-2.6+i*3,-8)],BEIGE if c in(NAVY,L) else NAVY,.8)
        bell(d,21.6,-9.4,2.7,SAND)
def mask(d,x,y,rot=0,kind='sun',s=1):
    with d.g(tf(x,y,rot,s)):
        if kind=='sun':
            for i in range(18):
                a=2*PI*i/18;R=27 if i%2==0 else 22;p=lambda t,r:(math.cos(a+t)*r*.90,math.sin(a+t)*r)
                d.fill(arr([p(-.17,13),p(-.03+.09*(i%2),19),p(0,R),p(.10,19),p(.17,13)],6),BEIGE if i%2==0 else SAND,.85)
        if kind=='moon':
            g=crescent(0,0,24,0 if x<0 else 180,.40,.84);d.fill(g,NAVY,1.1)
            with d.clip(g): d.hatch([(0,-24),(-17,-17),(-24,0),(-17,17),(0,24)],[(2,6),(7,3),(8,0),(7,-3),(2,-6)],30,1.0);d.dots(g.buffer(-1.6),9,SAND,(.4,.7),4,4,(1.3,2.0))
        ov=[(0,-17),(9,-14),(12.6,-4),(11,7),(5.6,15),(0,17.6),(-5.6,15),(-11,7),(-12.6,-4),(-9,-14)];c=dict(sun=SAND,moon=W,split=W)[kind];g=d.fill(ov,c,1.1,sm=True)
        with d.clip(g):
            d.hatch([(-12.6,-6),(-11,7),(-5,15.6)],[(5,.6),(5,-2),(3,-4)],14,.85);d.hatch([(12.6,-6),(11,7),(5,15.6)],[(-2.6,.6),(-3,-1.4),(-2,-3)],10,.6)
        for q in(-1,1):
            if kind=='sun': d.fill([(q*2.2,-2.4),(q*5.4,-6.4),(q*9.4,-3.0),(q*5.6,-3.9)],L,0,sm=True);d.line([(q*2.4,-7.8),(q*6,-10.8),(q*10,-7.4)],1.3)
            else: d.fill([(q*2.2,-4.4),(q*5.6,-3.0),(q*9.4,-2.2),(q*6,.4),(q*3.2,-1.2)],L,0,sm=True);d.line([(q*1.8,-9.4),(q*5.4,-8.8),(q*10,-5.4)],1.3)
        d.line([(-.8,-3),(-1.2,2.4),(-2.2,4.4),(0,5.4),(1.8,4.6)],.9,L,'swell')
        if kind=='sun':
            m=d.fill([(-7.4,6.4),(-3.4,8.6),(0,9),(3.4,8.6),(7.4,6.4),(4.4,12.2),(0,13.8),(-4.4,12.2)],L,.5,sm=True)
            with d.clip(m): d.fill([(-7,6.4),(0,9),(7,6.4),(5,10),(0,11.2),(-5,10)],W,0,sm=True)
            for q in(-1,1): d.line([(q*8.4,4.8),(q*8.4,7.4)],.8,L,'both',False);d.stroke([(q*7.6+math.cos(t)*t*.2,1.6+math.sin(t)*t*.2) for t in np.linspace(0,9,20)],.55,L,False)
        else:
            d.fill([(-5.8,12),(-3,9.4),(0,8.8),(3,9.4),(5.8,12),(2.6,10.9),(0,10.5),(-2.6,10.9)],L,.3,sm=True);d.fill([(6.2,1.6),(8,5.6),(6.4,8),(4.6,5.8)],NAVY,.7,sm=True);d.line([(6.2,3.6),(5.8,5.8)],.5,W,'both',False)
def face_jester(d):
    """half night, half day: the left half is the same face with the colours reversed"""
    e=D(4);f=facefront(e,False,0,.2)
    e.fill([(-6.6,11.6),(-3,14.2),(0,14.8),(3,14.2),(6.6,11.6),(3.6,16.6),(0,17.8),(-3.6,16.6)],W,.9,sm=True);e.line([(-7.4,11.2),(-3,14.4),(0,15),(3,14.4),(7.4,11.2)],1.3,L,'swell')
    for q in(-1,1): e.line([(q*7.0,10.6),(q*8.2,11.6)],1.0,L,'both',False)
    s=e.svg()
    # clear the ordinary mouth away first
    s=s.replace('</svg>','')
    day=D(5);day.raw(s);day.fill(diamond(5.4,-7.4,1.7,3.6,.1),BEIGE,.6);day.fill(diamond(5.4,6.6,1.5,4.2,.1),BEIGE,.6)
    n=s.replace(W,'@w').replace(L,'@l').replace(NAVY,'@n').replace(BEIGE,'@b').replace('@w',NAVY).replace('@l',SAND).replace('@n',W).replace('@b',SAND)
    d.raw(day.svg())
    with d.clip(Polygon([(-30,-30),(0,-30),(0,-4),(-1.2,2),(-.6,6),(0,9.6),(0,40),(-30,40)])): d.raw(n);d.fill(crescent(-9.4,6.4,2.4,200),SAND,0)
    d.line([(0,-19),(0,-4),(-1.2,2),(-.4,7),(0,9.6),(0,21.6)],.9,L,'flat');d.stroke(np.r_[f,f[:1]],1.1,L,False)
def horn(d,P,w0,w1,c,c2,line=L):
    Q=resample(arr(P),70);u=np.linspace(0,1,70);w=(w0+(w1-w0)*u**.9);g=taper(Q,w,False);d.fill(g,c,1.15)
    with d.clip(g):
        T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None];N=np.c_[-T[:,1],T[:,0]]
        for i in range(12,68,14): d.fill(np.r_[Q[i:i+7]+N[i:i+7]*30,(Q[i:i+7]-N[i:i+7]*30)[::-1]],c2,.8) 
        E=Q+N*(w/2)[:,None];sgn=-1
        for k in range(24): i=int(2+k*66/24);d.line([E[i],E[i]-N[i]*w[i]*.30+T[i]*1.5,E[i]-N[i]*w[i]*.55+T[i]*4],1.15,line,'in')
    return Q[-1]
def tabs(d,y=14):
    """pointed peplum with bells"""
    n=7
    for lay in(0,1):
        for i in range(n-lay):
            f=(i+.5*lay+.5)/n;x=-19+38*f;s=(f-.5)*2;tip=(x*1.95,y+25-10*abs(s)-lay*5);c=(NAVY if s<0 else BEIGE) if lay==0 else (SAND if s<0 else W);a=(x*.86-4.2,y-1);b=(x*.86+4.2,y-1)
            g=d.fill(np.r_[arr([a,((a[0]+tip[0])/2-3.2,(a[1]+tip[1])/2+1),tip]),arr([tip,((b[0]+tip[0])/2+3.2,(b[1]+tip[1])/2+1),b])],c,1.05)
            d.line([(x*.86,y),((x*.86+tip[0])/2,(y+tip[1])/2),(tip[0]*.97,tip[1]-3)],1.0,L if c!=L else MIST,'in');bell(d,tip[0],tip[1]+2,2.3,BEIGE if s<0 else NAVY if lay==0 else BEIGE)
def globe(d,x,y,r):
    g=disc(x,y,r);d.fill(g,BEIGE,1.2)
    with d.clip(g):
        for i in range(24): a=PI*(i/23)-PI/2;d.line([(x+4,y),(x+math.cos(a)*r*1.05,y+math.sin(a)*r*1.05)],1.5,L,'out',False)
        d.fill(disc(x,y,r*.46),SAND,.9)
        d.fill([(x-r-3,y-r-3),(x+1,y-r-3),(x-3.4,y-r*.5),(x+3.4,y+r*.45),(x-1,y+r+3),(x-r-3,y+r+3)],L,1,sm=False);d.dots(disc(x-r*.55,y,r*.52),20,SAND,(.3,.6),2.6,7,(1.2,2.4));d.fill(crescent(x-r*.40,y-r*.02,r*.33,20),SAND,.6)
    d.stroke(g.exterior.coords,1.2,L,False)
def ruffle(d,p,ang,w,c=W):
    with d.g(tf(*p,ang)):
        o=[(-3,-w*.36)]+[(5+1.8*(i%2)-abs(i-6)*.25,-w*.72+w*1.44*i/12) for i in range(13)]+[(-3,w*.36)];d.fill(o,c,1.0)
        for i in range(1,12): d.line([(-2.6,-w*.33+w*.66*i/12),(4.4,-w*.68+w*1.36*i/12)],.85,L,'swell',False)
        d.fill(box(-4.4,-w*.42,-1.6,w*.42),L,.8)
def body(d,k,raise_=True):
    """k=1 or 2: which joker"""
    N1,N2=(NAVY,L);D1,D2=(BEIGE,W)
    globe(d,2,117,24)
    # legs: colours cross over, like a harlequin
    if k==1:
        stripes(d,(-7,20),(-37,42),19,14,7,5,D1,D2,7);limb(d,(-36,42),(-8,63),11,7,W,(2,1),None,crease=0,side=-1)
        for i in range(4): p=np.array((-32+i*6.4,44.8+i*4.8));d.line([p+[-4,4.6],p+[4.4,-4.4]],1.0,L,'flat',False);d.line([p+[-1.4,-4.6],p+[3,6]],1.0,L,'flat',False)
        garter(d,(-36,43),40,16);shoe(d,-4,66,42,NAVY)
        stripes(d,(7,20),(15,52),20,14,7,8,N1,SAND,7);limb(d,(15,53),(5,78),11,7,W,(2,2),None,crease=0)
        for i in range(4): p=np.array((14-i*2.2,58+i*5.4));d.line([p+[-6,-2],p+[5,3.4]],1.0,L,'flat',False);d.line([p+[5.4,-3],p+[-5.6,3.6]],1.0,L,'flat',False)
        garter(d,(15,53),100,16);shoe(d,4,81,58,BEIGE)
    else:
        stripes(d,(7,20),(40,34),19,14,5,7,N1,SAND,7);limb(d,(40,35),(33,62),11,7,W,(2,1),None,crease=0)
        for i in range(4): p=np.array((39.4-i*1.6,40+i*5.6));d.line([p+[-6,-2],p+[5,3.4]],1.0,L,'flat',False);d.line([p+[5.4,-3],p+[-5.6,3.6]],1.0,L,'flat',False)
        garter(d,(40,35),104,16);shoe(d,33,66,38,BEIGE)
        stripes(d,(-7,20),(-10,52),20,14,8,7,D1,D2,7);limb(d,(-10,53),(0,78),11,7,W,(2,2),None,crease=0,side=-1)
        for i in range(4): p=np.array((-9+i*2.2,58+i*5.4));d.line([p+[-6,2.4],p+[5,-3]],1.0,L,'flat',False);d.line([p+[5.4,3.4],p+[-5.6,-3]],1.0,L,'flat',False)
        garter(d,(-10,53),80,16);shoe(d,0,81,56,NAVY)
    # torso
    t=Polygon(arr([(-19,-40),(-20,-24),(-14.5,-4),(-15.5,16),(15.5,16),(14.5,-4),(20,-24),(19,-40)],10,True));d.fill(t,L,1.15)
    with d.clip(t):
        d.fill(box(0,-60,40,40),BEIGE,0)
        for r in range(-6,4):
            for c in range(-3,4):
                x=c*8+(r%2)*4;y=r*7.4;d.fill(diamond(x,y,3.9,7.2,0),(NAVY if x<0 else W if r%2 else SAND),.5)
        d.fill(box(-1.7,-60,1.7,40),W,.8);d.hatch([(-20,-36),(-19,-20),(-14,0),(-15,16)],[(8,1),(7,-1)],22,1.1);d.hatch([(20,-36),(19,-20),(14,0),(15,16)],[(-5,1),(-5,-1)],18,.9)
    for y in(-20,-11,-2): d.fill(disc(0,y,2.2),NAVY if y!=-11 else BEIGE,.8)
    tabs(d);band(d,[(-16.4,9.6),(0,12.6),(16.4,9.6)],7.4,L,'dia',BEIGE,step=5.4)
def arm(d,sh,el,wr,c1,c2,f,side):
    limb(d,el,wr,12,9.5,f,(1.5,1),MIST if f in(NAVY,L) else None,n=5,side=side);stripes(d,sh,el,17,11,5,6,c1,c2,7);garter(d,el,math.degrees(math.atan2(el[1]-sh[1],el[0]-sh[0])),12)
    a=math.degrees(math.atan2(wr[1]-el[1],wr[0]-el[0]));ruffle(d,wr,a,15);return a
def suits(d,P):
    for k,x,y,s,r in P:
        g={'s':spade,'c':club,'h':heart,'d':lambda x,y,s,r:diamond(x,y,s*.68,s*1.05,.05,r)}[k](x,y,s,r);d.fill(g,NAVY if k in 'sc' else BEIGE,1.0)
        with d.clip(g): x0,y0,x1,y1=g.bounds;d.hatch([(x0,y0+2),(x0,y1)],[(s*.55,-1)],6,.8,L if k in 'dh' else MIST,sm=False)
def head(d,k):
    HS=1.02
    with d.g(f'translate(0 -68) scale({HS})'):
        # hood horns behind the face
        a=horn(d,[(-4,-13),(-17,-25),(-33,-22),(-41,-6),(-36,9)],23,5,NAVY,L);b=horn(d,[(4,-13),(17,-25),(33,-22),(41,-6),(36,9)],23,5,BEIGE,W)
        c=horn(d,[(0,-10),(-2,-30),(5,-43),(17,-46)],19,4.4,SAND,NAVY)
        for p,m in((a,'m'),(b,'s'),(c,'')): bell(d,p[0],p[1]+3,3.9,SAND if m=='m' else BEIGE)
        g=d.fill([(0,-23),(11,-19.6),(17,-9),(17,4),(12.6,17),(5,25),(-5,25),(-12.6,17),(-17,4),(-17,-9),(-11,-19.6)],NAVY,1.15,sm=True)
        with d.clip(g):
            d.fill(box(0,-40,40,40),BEIGE,.9)
            for q in(-1,1): d.hatch([(q*17,-12),(q*17,4),(q*11,19)],[(-q*7,2),(-q*8,0),(-q*4,-4)],15,1.1)
        with d.g('scale(.94)'):
            if k==1: face_jester(d)
            else:
                f=arr([(0,-18),(9,-15),(12.8,-6),(12.6,3),(11.2,12),(6.6,19.4),(0,21.6),(-6.6,19.4),(-11.2,12),(-12.6,3),(-12.8,-6),(-9,-15)],14,True);d.fill(f,'#121832',1.1);g=Polygon(f)
                d.dots(g.buffer(-1.6),34,W,(.22,.5),1.9,9,(1.0,2.2));d.fill(crescent(0,2.5,8.6,-90,.34,.90),SAND,0);d.fill(star4(-5,-5.2,3.5,.24),W,0);d.fill(star4(5,-5.2,3.5,.24),W,0)
        # dagged edge of the hood
        for i in range(9):
            t=math.radians(200+i*17.5);x,y=math.cos(t)*13.6,-3+math.sin(t)*16;u=(math.cos(t),math.sin(t));n=(-u[1],u[0]);d.fill([(x+n[0]*3+u[0]*3.4,y+n[1]*3+u[1]*3.4),(x-n[0]*3+u[0]*3.4,y-n[1]*3+u[1]*3.4),(x-u[0]*3.2,y-u[1]*3.2)],SAND if x<-.5 else NAVY if x>.5 else W,.85)
def neckruff(d,y=-40):
    for r,(w,h,n) in enumerate(((33,12,17),(24,8.5,13))):
        o=[]
        for i in range(n*4+1): t=2*PI*i/(n*4);k=1+.075*math.cos(t*n);o.append((math.cos(t)*w*k,y-r*2.4+math.sin(t)*h*k))
        d.fill(o,W,1.1)
        for i in range(n*2): t=2*PI*(i+.5)/(n*2);d.line([(math.cos(t)*w*.4,y-r*2.4+math.sin(t)*h*.4),(math.cos(t)*w*.96,y-r*2.4+math.sin(t)*h*.96)],1.5 if i%2 else .7,L,'out' if i%2 else 'both',False)
def joker(k):
    d=D(k*5)
    rg=D(9)
    if k==1:
        a=arm(d,(-17,-31),(-47,-22),(-61,4),NAVY,SAND,L,-1) if 0 else None
        body(d,1)
        a=arm(d,(-16,-31),(-46,-27),(-58,-4),NAVY,SAND,L,-1)
        mask(d,-74,41,-14,'moon',.98)
        with d.g(tf(-59,0,96,.86,False)): h_pinch(d)
        b=arm(d,(16,-31),(45,-36),(57,-61),BEIGE,W,SAND,1)
        mask(d,72,-102,12,'sun',.98)
        with d.g(tf(58,-64,-50,.86)): h_pinch(d)
        neckruff(d);head(d,1);suits(d,[('s',-57,-52,8,-18),('c',-76,-30,7.8,-22),('h',84,-44,7.5,16),('d',68,-26,8,16)])
        st=[(-50,-120,3.4),(48,-128,3),(-30,-134,2),(84,-8,2.8),(66,8,2),(-88,-8,2.4),(-52,78,2.6),(-70,96,3.6),(-38,108,2.2),(56,80,2.6),(48,104,2),(58,46,2.4)]
    else:
        body(d,2)
        a=arm(d,(-16,-31),(-46,-30),(-58,-4),NAVY,SAND,L,-1)
        with d.g(tf(-58,1,-12,.90,True)): h_cup(d)
        b=arm(d,(16,-31),(45,-36),(57,-61),BEIGE,W,SAND,1)
        with d.g(tf(72,-104,12,1.12)):
            for q,c in((-1,NAVY),(1,BEIGE)): d.stroke([(q*11,-2),(q*18,6),(q*15,17),(q*21,27)],2.6,L);d.stroke([(q*11,-2),(q*18,6),(q*15,17),(q*21,27)],1.3,c)
            with d.g('scale(.98)'): face_jester(d)
        with d.g(tf(58,-64,-50,.86)): h_pinch(d)
        neckruff(d);head(d,2);suits(d,[('s',-76,-17,8.2,-14),('h',-85,-38,7.8,-12),('c',-79,-60,7.8,6),('d',-62,-78,8,18)])
        st=[(-50,-120,3.4),(48,-134,2.4),(-30,-134,2),(84,-38,2.8),(66,-20,2),(-74,40,2.4),(-52,62,2.6),(-68,92,3.6),(-38,108,2.2),(84,84,2.4),(52,112,2),(-36,30,2)]
    for x,y,r in st: d.fill(star4(x,y,r,.2),BEIGE if x>0 else NAVY,0)
    for _ in range(46):
        x,y=rg.r.uniform(-96,96),rg.r.uniform(-60,134)
        if abs(x)>(76 if 20<y<104 else 58 if y<=20 else 40): d.fill(disc(x,y,rg.r.uniform(.4,.8)),BEIGE if x>0 else NAVY,0)
    return d.svg()
if __name__=='__main__': render('v.png',[(joker(1),'-112.5 -157 225 314'),(joker(2),'-112.5 -157 225 314')],860)
