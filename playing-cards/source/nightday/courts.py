from parts import *
SC=1.14; HY_=-94
def head(d,flip=False,x=0): return d.g(f'translate({x} {HY_}) scale({-SC if flip else SC} {SC})')
# ---------------------------------------------------------------- bodies
def mantle(d,fill,sh=59,mxw=71,hi=MIST,n=7,star=0,top=-66,drop=0,w=1.2):
    pts=[(-20,top-2),(-42,top+3),(-sh,-52+drop),(-mxw+3,-32),(-mxw,-8),(-mxw+1,32)];g=Polygon(arr(pts+[(-x,y) for x,y in pts[::-1]],12,True));d.fill(g,fill,w);d.sil=g
    with d.clip(g):
        if star: d.dots(g.buffer(-2),star,SAND if fill in(NAVY,L) else L,(.22,.5),2.8,star//6,(1.1,2.0))
        for q in(-1,1):
            for i in range(n):
                f=(i+.5)/n;x0=22+f*(sh-24);y0=top+3+f*f*17;x1=30+f*(mxw-32)
                d.line([(q*x0,y0+d.r.uniform(1,7)),(q*(x0*.5+x1*.5+3*f),y0*.5),(q*x1,d.r.uniform(4,22))],d.r.uniform(1.3,2.6),L,'both')
                if hi: d.line([(q*(x0+3.4),y0+10),(q*(x0*.5+x1*.5+3*f+3.6),y0*.5+2),(q*(x1+3.2),d.r.uniform(-6,6))],.75,hi,'both')
            d.hatch([(q*sh,-52),(q*(mxw-2),-32),(q*mxw,-6),(q*mxw,20)],[(-q*7,3),(-q*10,2),(-q*8,-1)],24,1.1)
    return g
def chest(d,fill,line,w0=17,w1=25,n=6,pat='lines',c2=SAND):
    g=Polygon([(-w0,-70),(-w1,-42),(-w1+2,14),(w1-2,14),(w1,-42),(w0,-70)]);d.fill(g,fill,1.1)
    with d.clip(g):
        if pat=='lines':
            for i in range(-n,n+1): d.line([(i*w0/n,-70),(i*w1/n,-40),(i*(w1-2)/n,16)],.6,line,'both')
        if pat=='check':
            for r in range(-10,4):
                for c in range(-5,6): d.fill(diamond(c*7+(r%2)*3.5,r*6,3.3,5.4,0),c2,0) if (r+c)%2 else d.fill(disc(c*7+(r%2)*3.5,r*6,.7),c2,0)
        if pat=='button':
            d.stroke([(0,-70),(0,16)],1.0,line,False)
            for i in range(9): d.fill(disc(3.4,-62+i*8,1.7),c2,.6)
            for i in range(9): d.line([(-w1,-64+i*8),(-10,-60+i*8),(0,-61+i*8)],1.0,line,'in');d.line([(w1,-60+i*8),(14,-58+i*8),(7,-59+i*8)],.8,line,'in')
        if pat=='brocade':
            for r in range(-8,3):
                for c in range(-3,4):
                    x,y=c*11+(r%2)*5.5,r*8.6
                    for a in (0,90,180,270): d.fill(leaf((x,y),math.radians(a+45),4.6,1.7,0),c2,0)
                    d.fill(disc(x,y,.9),c2,0)
        if pat=='scales':
            for r in range(-13,4):
                for c in range(-6,7): x,y=c*6+(r%2)*3,r*5; d.fill(Polygon(arr([(x-3,y),(x,y-.6),(x+3,y),(x+2.2,y+4),(x,y+6),(x-2.2,y+4)],5,True)),fill,.7);d.line([(x,y+1),(x,y+4.4)],.6,line,sm=False)
    return g
def lapel(d,fill,pat,trim,w=10,x=(14,24,28,25),step=9):
    for q in(-1,1): band(d,[(q*(x[0]+1),-69),(q*x[1],-54),(q*x[2],-30),(q*x[3],14)],w,fill,pat,trim,step=step)
def neck(d,w=8,skin=W):
    d.fill([(-w,-82),(-w-1,-70),(-w-8,-62),(w+8,-62),(w+1,-70),(w,-82)],skin,1.0)
    with d.clip([(-w,-82),(-w-1,-70),(-w-8,-62),(w+8,-62),(w+1,-70),(w,-82)]): d.hatch([(-w,-80),(-w-1,-70),(-w-8,-62)],[(11,3),(12,-1),(9,-3)],10,1.0);d.hatch([(-w,-76),(0,-73),(w,-76)],[(1,5),(0,6)],9,.9)
def ruff(d,y=-66,w=27,h=9,fill=W,n=19,acc=L):
    """pleated collar"""
    o=[];i_=[]
    for k in range(n*2+1): a=PI*k/(n*2);r=1+.07*(-1)**k;o.append((math.cos(a)*w*r,y+math.sin(a)*h*1.35*r-2))
    d.fill(np.r_[np.array(o),[(-w*.42,y-6),(w*.42,y-6)]],fill,1.1)
    for k in range(1,n*2): 
        a=PI*k/(n*2);d.line([(math.cos(a)*w*.36,y+math.sin(a)*h*.45-4),(math.cos(a)*w*.94,y+math.sin(a)*h*1.27-2)],1.1 if k%2 else .55,acc,'out' if k%2 else 'both',False)
def collar_band(d,y,w,h,fill,pat,trim,step=6): band(d,[(-w,y-6),(-w*.55,y+h*.6),(0,y+h),(w*.55,y+h*.6),(w,y-6)],8,fill,pat,trim,step=step)
def jewel_heart(d,x,y,s,f=NAVY,t=BEIGE): d.fill(heart(x,y,s*1.35),t,.9);d.fill(heart(x,y,s*.85),f,.6);d.line([(x-s*.5,y-s*.3),(x-s*.3,y-s*.55),(x-.4,y-s*.4)],.7,W)
def feather(d,p,fill,w=7,n=26,line=L):
    """plume along a curve"""
    P=resample(arr(p),60);u=np.linspace(0,1,60);T=np.gradient(P,axis=0);T/=np.hypot(*T.T)[:,None];N=np.c_[-T[:,1],T[:,0]];h=w*np.sin(PI*np.clip(u*.92+.08,0,1))**.65*(1-.25*u)
    j=(1+.10*np.sign(np.sin(u*42)));g=Polygon(np.r_[P+N*(h*j)[:,None],(P-N*(h*j*.8)[:,None])[::-1]]).buffer(0);d.fill(g,fill,1.0)
    with d.clip(g):
        for i in range(n):
            k=int(4+i*54/n)
            for q in(-1,1): d.line([P[k],P[k]+N[k]*q*h[k]*.55+T[k]*2.2,P[k]+N[k]*q*h[k]*1.1+T[k]*5],.7,line,'in')
    d.line(P,1.1,line,'in',False)
# ---------------------------------------------------------------- arms
def arm_grip(d,U1,F1,rod,ck='flare',cf=BEIGE,ct=NAVY,hi=MIST,r=9,e=(88,-9),wr=(82,-37),wu=22,sh=(54,-42)):
    """arm on the right, fist round something upright. rod(d) in hand coordinates: x=14 is the grip, up is -y"""
    limb(d,sh,(e[0]-3,e[1]-1),wu,20,U1,(2,3),hi);limb(d,e,wr,20,13,F1,(2,1),hi)
    ang=math.degrees(math.atan2(wr[1]-e[1],wr[0]-e[0]));cuff(d,(wr[0],wr[1]-1),ang,17,9,cf,ck,ct)
    with d.g(tf(wr[0],wr[1]-3,r,1.08,True)): h_grip(d,lambda:rod(d))
def arm_out(d,U1,F1,hand,item=None,ck='flare',cf=BEIGE,ct=NAVY,hi=MIST,e=(80,-5),wr=(63,-36),rot=-32,wu=22,s=1.08):
    limb(d,(54,-42),(e[0]-2,e[1]-1),wu,20,U1,(2,3),hi);limb(d,e,wr,20,13,F1,(2,1),hi)
    ang=math.degrees(math.atan2(wr[1]-e[1],wr[0]-e[0]));cuff(d,(wr[0],wr[1]-1),ang,17,9,cf,ck,ct)
    with d.g(tf(wr[0],wr[1]-2,rot,s)):
        if item is None: hand(d)
        else:
            def it():
                with d.g(f'scale({1/s:.3f})'): item(d,-rot)
            hand(d,it)
def arm_chest(d,U1,F1,hand=h_flat,ck='flare',cf=BEIGE,ct=NAVY,hi=MIST,e=(-76,-5),wr=(-44,-25),rot=-28,item=None,wu=22,flip=False):
    limb(d,(-54,-42),(e[0]+1,e[1]-2),wu,20,U1,(3,2),hi,side=-1);limb(d,e,wr,20,13,F1,(1,2),hi)
    ang=math.degrees(math.atan2(wr[1]-e[1],wr[0]-e[0]));cuff(d,(wr[0]+2,wr[1]-1),ang,17,9,cf,ck,ct)
    with d.g(tf(wr[0]+2,wr[1]-1,rot,1.05)):
        if item: hand(d,lambda:item(d,-rot))
        else: hand(d)
# ---------------------------------------------------------------- hair and beards (head coordinates)
def hair34(d,fill,l=30,w=23,curl_=True,front=True):
    d.ribbon([(-1,-17),(-10,-13),(-12.4,-3),(-12.0,8),(-12.6,20),(-11,l)],[(1,-20),(-16,-17),(-w*.92,-4),(-w,8),(-w*.98,20),(-w*1.12,l+2)],6,fill,L,.95,1.1)
    if front: d.ribbon([(5,-18),(10.6,-12),(11.6,-3),(11.2,8),(10.4,17),(12.6,l-4)],[(7,-20),(14.6,-13),(16.4,-3),(16.2,8),(16.4,18),(21,l-2)],2,fill,L,.8,1.1)
def hairprof(d,fill,l=18):
    d.ribbon([(5,-16),(-1,-9),(-1.4,0),(-3,8),(-3,l-4),(-7,l+1)],[(4,-20),(-12,-18),(-18.6,-6),(-19,6),(-21,l-2),(-15,l+5)],9,fill,L,1.1,1.1)
    d.line([(-1.4,0),(1.6,2),(.6,6)],.9,L)
def hairfront(d,fill,l=27,w=22):
    for q in(-1,1): d.ribbon([(q*7,-17),(q*12.4,-9),(q*12.2,4),(q*13,14),(q*11,l)],[(q*8,-20),(q*18,-12),(q*w*.9,4),(q*w,16),(q*w*1.08,l+3)],7,fill,L,1.0,1.1)
def beardfront(d,fill,long=45,wave=1,stache=W):
    k=long/45;g=d.fill([(-12.6,2),(-14.6,12),(-15,22*k),(-11,33*k),(-5,41*k),(0,long),(5,41*k),(11,33*k),(15,22*k),(14.6,12),(12.6,2),(9.6,9.6),(5.6,11.4),(0,10.4),(-5.6,11.4),(-9.6,9.6)],fill,1.1,sm=True)
    with d.clip(g):
        for i in range(17): f=-1+2*i/16;x=f*11.8;d.line([(x,8+4*(1-f*f)),(x*1.22+1.2*wave*math.sin(i*2),17*k+3),(x*.95+1.6*wave*math.sin(i*1.7+1),29*k),(x*.42+1.2*math.sin(i),(43-9*abs(f))*k)],1.05,L,'swell')
    d.fill([(-3,13.4),(0,13.0),(3,13.4),(2,15.4),(-2,15.4)],W,.8,sm=True)
    for q in(-1,1):
        g=d.fill([(0,10.6),(q*4,10.4),(q*9,13.2),(q*13.6,19.6),(q*16.4,18.0),(q*13,23.2),(q*7.4,19.6),(q*3,14.8)],stache,.95,sm=True)
        with d.clip(g):
            for j in range(4): d.line([(q*1.4,11.6+j*.8),(q*7,13.0+j*1.5),(q*12,18.6+j),(q*15.4,18.6)],.6)
def beard34(d,fill,long=36,stache=None):
    g=d.fill([(-12.8,2),(-13.8,12),(-12,22),(-6,30),(0,long-2),(5,long),(9,long-7),(12.4,24),(12.6,15),(10.4,9.6),(8.4,11.2),(5.4,10.4),(1.4,11.0),(-3.4,13.4),(-8.6,9)],fill,1.1,sm=True)
    with d.clip(g):
        for i in range(15): f=i/14;x=-12+f*22.4;d.line([(x,6+7*math.sin(PI*f)),(x*1.02+.6,17),(x*.72+3.4+math.sin(i*2),25),(x*.3+4.6,long-3-5*abs(f-.7))],1.05,L,'swell')
    d.fill([(2.4,13.6),(5.4,13.2),(8.2,13.5),(7,15.5),(3.6,15.5)],W,.7,sm=True)
    for p in ([(5.4,10.4),(1.6,10.4),(-3.4,13.0),(-7.4,18.4),(-10.4,17.6),(-7,22.4),(-1,19),(3.6,14.6)],[(5.4,10.4),(8.4,10.6),(11,13.0),(13.4,17.6),(15.4,16.8),(13.6,20.8),(10,18.4),(7,14.4)]):
        g=d.fill(p,stache or fill,.95,sm=True)
        with d.clip(g):
            c=np.array(p[4]);
            for j in range(3): d.line([(5.2,11.2+j*.8),(np.array(p[2])+np.array(p[6]))/2+[0,j*1.3-1.2],c+[0,j*.9]],.6)
def beardprof(d,fill,long=34,pointy=True):
    g=d.fill([(-6,-3),(-8.6,8),(-6,18),(0,26),(7,long-3),(13,long+2),(13.6,27),(12.4,20.4),(10.6,17.4),(9,15.4),(7,15.6),(5.4,14),(3,12.6),(0,9),(-2.4,3),(-3,-3)],fill,1.1,sm=True)
    with d.clip(g):
        for i in range(9): f=i/8;d.line([(-5.6+f*15.4,2+14*f),(-6+f*17,13+f*7),(0+f*12,23+3*f),(10+f*2.4,long-2)],.95,L,'swell')
    g=d.fill([(10.4,9.8),(7,10),(3,12.6),(-1.4,17),(-4,16),(-1.6,20.4),(4,17.4),(8.2,13.4),(10.8,11.8)],fill,.95,sm=True)
    with d.clip(g):
        for j in range(3): d.line([(9.6,10.8+j*.4),(4,13.4+j*1.2),(-1.6,18+j*.7)],.6)
def veil(d,fill,inner,flip=1,l=34,hi=None):
    g=d.fill([(-2,-24),(-15,-19),(-22,-6),(-23.5,10),(-28,24),(-33,l),(30,l),(23,22),(19,8),(18.4,-7),(12,-19)],fill,1.15,sm=True)
    with d.clip(g):
        for i in range(8): 
            f=i/7;d.line([(-13-f*4,-14+8*f),(-16-f*5,6),(-14-f*15,l-2)],1.4,L,'both')
        for i in range(5): f=i/4;d.line([(13+f*2,-12+6*f),(15.5+f*2.4,4),(14+f*13,l-2)],1.3,L,'both')
        if hi:
            for i in range(4): f=i/3;d.line([(-15-f*4,-10+8*f),(-18-f*4,6),(-17-f*12,l-4)],.8,hi,'both')
# ---------------------------------------------------------------- hats
def beret(d,fill,badge=None,plume=None,tilt=0):
    if plume: plume()
    with d.g(f'rotate({tilt} 0 -14)'):
        g=d.fill([(-15,-13),(-21,-18),(-20,-26),(-10,-32),(4,-33),(17,-29),(20.6,-21),(14,-14),(0,-16)],fill,1.2,sm=True)
        with d.clip(g):
            for i in range(12): f=i/11;d.line([(-14+f*28,-15),(-18+f*36,-22),(-9+f*20,-31)],1.1,L,'in')
        band(d,[(-14.6,-9.6),(-8,-13.6),(0,-15),(7,-14.4),(12.4,-11)],5.4,NAVY if fill!=NAVY else BEIGE,'dots',SAND if fill!=NAVY else NAVY,step=4)
        if badge: badge()
def widehat(d,fill,under,plume=None,bandc=NAVY):
    if plume: plume()
    g=d.fill([(-10,-15),(-11.5,-27),(-7,-33),(1,-31.5),(8,-34),(12,-28),(11.4,-15)],fill,1.2,sm=True)
    with d.clip(g):
        for i in range(9): f=i/8;d.line([(-9+f*18,-14),(-9.6+f*20,-24),(-6+f*13,-32)],1.1,L,'in')
    d.fill([(-11,-20),(0,-17.6),(11.6,-20),(11.8,-14),(0,-12),(-11.4,-14)],bandc,1.0,sm=False)
    g=d.fill([(-27,-12),(-14,-14.6),(0,-15),(14,-15.4),(27,-17),(20,-9.6),(8,-9.8),(-4,-9),(-17,-6.6)],under,1.2,sm=True)
    with d.clip(g):
        for i in range(17): f=i/16;d.line([(-24+f*48,-15.6),(-20+f*40,-7)],.9,L,'in',False)
# ---------------------------------------------------------------- things they carry
def rayburst(d,x,y,r0,r1,n,c=BEIGE,w=.9):
    for i in range(n): a=2*PI*i/n;rr=r1*(1 if i%2 else .78);d.line([(x+math.cos(a)*r0,y+math.sin(a)*r0),(x+math.cos(a)*rr,y+math.sin(a)*rr)],w,c,'in',False)
def rod_sword(d):
    x=14
    d.fill([(x-3.1,-13),(x-2.5,-82),(x,-91),(x+2.5,-82),(x+3.1,-13)],W,1.1);d.stroke([(x,-14),(x,-82)],.6,sm=False);d.hatch([(x-3,-15),(x-2.5,-82)],[(2.3,-4)],24,.75)
    d.fill([(x-13,-17),(x-11,-12.6),(x-4,-13),(x,-11),(x+4,-13),(x+11,-12.6),(x+13,-17),(x+11,-18),(x+4,-17),(x-4,-17),(x-11,-18)],BEIGE,1.0);d.fill(box(x-2.2,-12,x+2.2,14),NAVY,1);d.fill(disc(x,16,4.2),BEIGE,1);d.fill(star4(x,16,3,.3),L,0)
def staff(d,top,bot=62,w=3.6,fill=BEIGE,deco=True,x=14):
    d.fill(box(x-w/2,top,x+w/2,bot),fill,1.05);d.hatch([(x-w/2,top),(x-w/2,bot)],[(w*.7,-2.4)],int((bot-top)/3),.65,sm=False)
    d.fill(diamond(x,bot+3,3.2,5,0),fill,1)
    if deco:
        for y in (top+3,-14,14): d.fill(rrect(3.2,1.5,1) if 0 else box(x-3.4,y-1.5,x+3.4,y+1.5),SAND if fill!=SAND else BEIGE,.9)
def rod_moon(d):
    staff(d,-58);x=14
    d.fill(crescent(x,-75,16.5,-90,.42,.80),BEIGE,1.1)
    with d.clip(crescent(x,-75,16.5,-90,.42,.80)): d.hatch([(x-16.5,-75),(x-12,-64),(x,-58.5),(x+12,-64),(x+16.5,-75)],[(4,-1),(2,-4),(0,-5),(-2,-4),(-4,-1)],26,.9)
    rayburst(d,x,-80,6,11,12,L,.8);d.fill(star4(x,-80,8.4,.26),SAND,.9);d.fill(disc(x,-80,1.2),NAVY,.4)
def rod_sun(d):
    staff(d,-60);x=14;y=-78
    for i in range(16): 
        a=2*PI*i/16;r=19 if i%2==0 else 15;t=arr([(math.cos(a+q)*rr+x,math.sin(a+q)*rr+y) for q,rr in ((-.17,9),(-.02+.1*(i%2),13),(0,r),(.10,13),(.17,9))],6);d.fill(t,BEIGE if i%2==0 else SAND,.85)
    d.fill(disc(x,y,10.2),BEIGE,1.1)
    with d.g(f'translate({x} {y}) scale(-.43 .43)'):  # small calm face
        for q in(-1,1): d.line([(q*3,-3),(q*8,-7),(q*14,-4)],2.4);d.line([(q*4,2),(q*8,5),(q*13,2)],2.4)
        d.line([(-1,-4),(-1.6,5),(-3,8),(1,9)],1.8);d.line([(-6,14),(0,17),(6,14)],2.4)
        d.hatch([(-22,-6),(-21,8),(-12,19)],[(7,1),(6,-3)],8,1.6)
def rod_key(d):
    x=14;d.fill(box(x-2.2,-62,x+2.2,58),BEIGE,1.05);d.hatch([(x-2.2,-60),(x-2.2,56)],[(2.8,-2)],36,.65,sm=False)
    for y in (-58,-52,-15,15): d.fill(box(x-4,y-1.5,x+4,y+1.5),SAND,.9)
    g=U([disc(x,-82,8),disc(x-9.4,-71,8),disc(x+9.4,-71,8)]).difference(U([disc(x,-82,4.1),disc(x-9.6,-71,4.1),disc(x+9.6,-71,4.1)]));d.fill(g,BEIGE,1.1)
    with d.clip(g): d.hatch([(x-17,-71),(x-9,-85),(x-5,-90)],[(6,1),(6,2)],14,.8);d.hatch([(x,-90),(x+8,-82),(x+17,-68)],[(-3,2)],10,.6)
    d.fill(diamond(x,-74.6,3,4,0),NAVY,.7)
    k=Polygon([(x+2,38),(x+17,38),(x+17,44),(x+12,44),(x+12,47),(x+17,47),(x+17,54),(x+9,54),(x+9,50),(x+6,50),(x+6,54),(x+2,54)]);d.fill(k,BEIGE,1.1);d.fill(star4(x+9.4,43.4,0.1),L,0);d.hatch([(x+2,39),(x+2,53)],[(4,0)],6,.7,sm=False)
def rod_lantern(d):
    x=14;d.fill(box(x-1.9,-84,x+1.9,60),NAVY,1.05);d.line([(x-.6,-80),(x-.6,-16)],.7,MIST,sm=False)
    hk=[(x,-84),(x+1,-93),(x+9,-96),(x+17,-91),(x+17,-80)];d.stroke(hk,3.4,L);d.stroke(hk,1.6,BEIGE)
    X=x+17;Y=-58
    rayburst(d,X,Y+1,15,24,28,BEIGE,1.2)
    d.fill([(X-9,Y-10),(X-4,Y-18),(X+4,Y-18),(X+9,Y-10)],NAVY,1.1);d.fill(disc(X,Y-20,2.6),BEIGE,.9)
    d.fill([(X-8,Y-10),(X+8,Y-10),(X+6,Y+12),(X-6,Y+12)],SAND,1.1);d.fill([(X-8,Y+12),(X+8,Y+12),(X+5,Y+17),(X-5,Y+17)],NAVY,1.1)
    d.fill([(X,Y-7),(X+3.6,Y+1),(X+3.4,Y+6),(X,Y+9),(X-3.4,Y+6),(X-3.2,Y+1)],BEIGE,.9,sm=True);d.fill([(X,Y),(X+1.6,Y+4),(X,Y+7.4),(X-1.6,Y+4)],W,.5,sm=True)
    d.stroke([(X-2.8,Y-10),(X-2.2,Y+12)],.7,sm=False) if 0 else None;d.stroke([(X-8.4,Y-10),(X+8.4,Y-10)],1.4,L,False);d.fill(crescent(X,Y-13.6,2.4,20),SAND,0)
def owl(d,x,y,s=1):
    with d.g(f'translate({x} {y}) scale({s})'):
        d.fill([(-5,16),(-7,30),(0,35),(7,30),(5,16)],NAVY,1)
        for k in(-3,0,3): d.line([(k*.6,20),(k,32)],.9,L,'both',False)
        b=d.fill([(0,-17),(9,-15),(13.6,-4),(13.6,8),(9,18),(0,22),(-9,18),(-13.6,8),(-13.6,-4),(-9,-15)],SAND,1.1,sm=True)
        with d.clip(b):
            for r in range(8):
                for c in range(-3,4): X=c*4.6+(r%2)*2.3;Y=-2+r*3.1;d.line([(X-1.9,Y),(X,Y+2.4),(X+1.9,Y)],.95,L,'swell')
        for q in(-1,1):
            g=d.fill([(q*9,-8),(q*15.4,-2),(q*16.4,10),(q*11,24),(q*8.6,14),(q*7.6,2)],NAVY,1.1,sm=True)
            with d.clip(g):
                for r in range(5): d.line([(q*8,-3+r*5.4),(q*12,1+r*5.4),(q*17,-1+r*5.4)],1.1,L,'both');d.line([(q*9,-1+r*5.4),(q*12,2.6+r*5.4),(q*15,1.4+r*5.4)],.6,MIST)
        f=d.fill([(0,-20),(6,-22),(13,-29),(13,-19),(12,-10),(6,-5),(0,-3),(-6,-5),(-12,-10),(-13,-19),(-13,-29),(-6,-22)],BEIGE,1.1,sm=True,n=8)
        with d.clip(f):
            for q in(-1,1): d.hatch([(q*13,-27),(q*13,-14),(q*5,-4)],[(-q*5,3),(-q*4,0)],10,.8)
        for q in(-1,1):
            c=(q*5.4,-14);d.fill(disc(*c,5.4),W,1)
            for i in range(16): a=2*PI*i/16;d.line([(c[0]+math.cos(a)*5.2,c[1]+math.sin(a)*5.2),(c[0]+math.cos(a)*3.4,c[1]+math.sin(a)*3.4)],.5,L,'in',False)
            d.fill(disc(*c,3.1),BEIGE,.7);d.fill(disc(*c,1.9),L,0);d.fill(disc(c[0]+.8,c[1]-.8,.6),W,0)
        d.fill([(0,-13),(2,-10),(0,-6),(-2,-10)],NAVY,.8,sm=True)
        for q in(-1,1): 
            for k in(-1.8,0,1.8): finger(d,[(q*4+k,19),(q*4+k*1.4,22),(q*4+k*1.5,25)],2.2,1.5,shade=0,fill=BEIGE)
def moth(d,x,y,s=1,rot=0):
    with d.g(f'translate({x} {y}) rotate({rot}) scale({s})'):
        for q in(-1,1):
            h=d.fill([(q*2,1),(q*12,4),(q*19,12),(q*15,21),(q*8,20),(q*3,11)],SAND,1.1,sm=True)
            with d.clip(h):
                d.hatch([(q*19,9),(q*16,20),(q*7,21)],[(-q*5,-2),(-q*2,-6)],16,.9);d.fill(disc(q*11,12,3.2),NAVY,.8);d.fill(disc(q*11,12,1.3),W,0)
            f=d.fill([(q*2,-4),(q*10,-14),(q*24,-19),(q*28,-14),(q*24,-3),(q*20,5),(q*10,5),(q*2,3)],BEIGE,1.1,sm=True)
            with d.clip(f):
                for i in range(8): d.line([(q*3,-1),(q*(12+i*.4),-8+i*1.9),(q*(29-i*1.0),-18+i*3.6)],.9,L,'in')
                d.stroke([(q*26,-19),(q*22,-6),(q*18,6)],2.6,NAVY);d.stroke([(q*23,-19),(q*19,-6),(q*15,6)],.7,L)
                d.fill(disc(q*16,-7.4,3.8),W,.9);d.fill(disc(q*16,-7.4,2.5),NAVY,.6);d.fill(crescent(q*16,-7.4,1.5,0 if q>0 else 180),SAND,0)
        for q in(-1,1):
            d.stroke([(q*1,-8),(q*4,-15),(q*9,-19)],.9)
            for k in range(6): X=1.6+k*1.3;Y=-10-k*1.55;d.line([(q*X,Y),(q*(X+2.4),Y+.8)],.6,L,'in',False);d.line([(q*X,Y),(q*(X-.6),Y-2.6)],.6,L,'in',False)
        d.fill([(0,-10),(3.2,-7),(3.4,2),(2.4,12),(0,17),(-2.4,12),(-3.4,2),(-3.2,-7)],NAVY,1,sm=True)
        for k in range(5): d.line([(-2.8,1+k*2.8),(0,2.4+k*2.8),(2.8,1+k*2.8)],.8,SAND)
        for q in(-1,1): d.fill(disc(q*1.6,-8,1.1),SAND,.4)
def swallow(d,x,y,s=1,flip=False,rot=0):
    with d.g(tf(x,y,rot,s,flip)):
        for p in ([(-10,6),(-24,16),(-36,26),(-22,21),(-9,11)],[(-10,8),(-20,22),(-28,36),(-14,24),(-6,12)]): d.fill(arr(p,8),NAVY,1)
        g=d.fill([(17,-9),(12,-14),(5,-12),(-2,-5),(-11,4),(-13,10),(-4,12),(6,8),(13,1),(16,-5)],W,1.1,sm=True)
        with d.clip(g):
            d.fill([(20,-9),(12,-16),(4,-14),(-4,-7),(-14,2),(-15,8),(-6,3),(4,-4),(11,-7),(14,-8)],NAVY,.9,sm=True);d.fill([(17,-9),(13,-9),(9,-5),(12,-1),(17,-4)],BEIGE,.8,sm=True)
            d.hatch([(-12,11),(-3,12),(7,8),(13,1)],[(1,-4),(-1,-5)],14,.7)
        d.fill([(16.4,-10.4),(21.6,-8.6),(16.6,-7.4)],BEIGE,.8);d.fill(disc(13,-10.2,1.3),W,.4);d.fill(disc(13.2,-10.2,.75),L,0)
        g=d.fill([(6,-6),(-3,-6),(-15,1),(-32,12),(-14,11),(-2,6),(5,0)],NAVY,1.1,sm=True)
        with d.clip(g):
            for i in range(7): d.line([(4-i*1.2,-4+i*1.0),(-8-i*1.2,2+i*1.2),(-26+i*3,11+i*.2)],.9,MIST if i%2 else L,'both')
        for k in(0,3): d.stroke([(1+k,10),(1.6+k,14)],1.2)
def letter(d,x,y,rot=0):
    with d.g(tf(x,y,rot)):
        d.fill(box(-17,-12,17,12),W,1.2);d.fill([(-17,-12),(0,4),(17,-12)],SAND,1.1);d.stroke([(-17,12),(-5,-.6)],.9,sm=False);d.stroke([(17,12),(5,-.6)],.9,sm=False)
        d.hatch([(-17,-12),(0,4),(17,-12)],[(1,-5),(0,-6),(-1,-5)],20,.7,sm=False);d.hatch([(-17,12),(17,12)],[(0,-4)],16,.7,sm=False)
        g=disc(0,3,6.2).union(U([disc(math.cos(a)*5.4,3+math.sin(a)*5.4,1.6) for a in (0.3,1.5,2.6,3.9,5.2)]));d.fill(g,NAVY,1);d.fill(heart(0,3.2,3.7),SAND,.5)
def hourglass(d,x,y,s=1):
    with d.g(tf(x,y,0,s)):
        for q in(-1,1): d.fill(box(q*11-1.4,-20,q*11+1.4,20),NAVY,.9)
        g=d.fill([(-8.6,-19),(-9,-11),(-5,-4),(-1.3,0),(-5,4),(-9,11),(-8.6,19),(8.6,19),(9,11),(5,4),(1.3,0),(5,-4),(9,-11),(8.6,-19)],W,1.1)
        with d.clip(g):
            d.fill([(-10,-9),(0,-7.4),(10,-9),(2,0),(-2,0)],BEIGE,.8);d.fill([(-10,20),(-9,14),(0,7),(9,14),(10,20)],BEIGE,.8);d.stroke([(0,-1),(0,8)],.9,TAN,False)
            d.dots(Polygon([(-8,18),(0,9),(8,18)]),16,L,(.2,.4),1.4);d.dots(Polygon([(-7,-7.6),(7,-7.6),(0,-1.6)]),9,L,(.2,.4),1.3);d.hatch([(-9,-19),(-9,-11),(-5,-4)],[(4,0),(3,1)],9,.7);d.hatch([(-5,4),(-9,11),(-9,18)],[(3,1),(4,0)],8,.7)
        for y0 in(-22,22):
            d.fill(box(-14.4,y0-3,14.4,y0+3),BEIGE,1.1);d.hatch([(-14,y0+3),(14,y0+3)],[(0,-3)],15,.7,sm=False)
        d.fill(diamond(0,-28,3.4,4.4,0),SAND,.9)
def ear(d,p,ang,L_=26,n=8,fill=BEIGE,stem=30):
    """one ear of wheat growing from p in direction ang"""
    a=math.radians(ang);T=np.array([math.cos(a),math.sin(a)]);N=np.array([-T[1],T[0]]);p=np.array(p,float);q=p+T*stem;d.stroke([p,q],1.9,L,False);d.stroke([p,q],.8,fill,False)
    for i in range(n):
        c=q+T*(i*L_/n)
        for s in(-1,1): d.line([c+N*s*1.6,c+N*s*5+T*9,c+N*s*6.6+T*17],.5,L,'in')
    for i in range(n):
        c=q+T*(i*L_/n);k=1-.35*i/n
        for s in(-1,1): d.fill(taper(resample([c,c+(N*s*2.6+T*3.4)*k,c+(N*s*2.4+T*8)*k],14),np.array([1.2,2.4,3.3,3.8,4.0,4.0,3.8,3.5,3.1,2.6,2.1,1.6,1,.4])*k,False),fill if (i+s)%3 else SAND,.7)
    c=q+T*L_;d.fill(taper([c,c+T*3,c+T*7],[2.4,3,.3],False),fill,.7)
def fern(d,p,fill=NAVY,n=15,w=13,rib=L,lw=.8):
    P=resample(arr(p),80);T=np.gradient(P,axis=0);T/=np.hypot(*T.T)[:,None]
    for i in range(n):
        k=int(8+i*68/n);l=w*math.sin(PI*min(1,(i+1.6)/(n+.8)))**.7*(1-.45*i/n);a=math.atan2(T[k][1],T[k][0])
        for s in(-1,1): d.fill(leaf(P[k],a+s*1.05,l,l*.19,-s*.7).buffer(.25),fill,lw)
    d.line(P,1.8,rib,'in',False)
def starflower(d,x,y,r,c=SAND,core=BEIGE):
    rayburst(d,x,y,r*1.05,r*1.7,24,BEIGE,1.1)
    for k,rr,f in ((0,r,c),(PI/6,r*.68,core)):
        for i in range(6): a=2*PI*i/6+k-PI/2;d.fill(leaf((x,y),a,rr,rr*.24,0).buffer(.3),f,.9);d.line([(x,y),(x+math.cos(a)*rr*.6,y+math.sin(a)*rr*.6)],.7,L,'in',False)
    d.fill(disc(x,y,r*.17),NAVY,.7)
