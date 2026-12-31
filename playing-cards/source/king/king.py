"""An original king in bold-outline / grainy dot-shading style. Everything is drawn here, nothing is traced.
Draws three layers (flat tones F, soft shading S, lines L) as SVG; ink.py turns them into the printed look."""
import numpy as np, math, sys
W,H=600,958; CX,CY=300,479
# ---------- geometry ----------
def spline(P,closed=False,n=14):
    """smooth curve through points; a point written (x,y,1) is a sharp corner"""
    P=[tuple(p) for p in P]
    if closed:
        k=next((i for i,p in enumerate(P) if len(p)==3),None)
        if k is None:
            Q=np.array([p[:2] for p in P],float);m=len(Q);out=[]
            for i in range(m): out+=cr(Q[i-1],Q[i],Q[(i+1)%m],Q[(i+2)%m],n)
            return np.array(out)
        P=P[k:]+P[:k]+[P[k]]
    out=[];s=0
    for i in range(1,len(P)):
        if len(P[i])==3 or i==len(P)-1:
            Q=np.array([p[:2] for p in P[s:i+1]],float)
            Q=np.vstack([2*Q[0]-Q[1],Q,2*Q[-1]-Q[-2]])
            for j in range(1,len(Q)-2): out+=cr(Q[j-1],Q[j],Q[j+1],Q[j+2],n)
            s=i
    out.append(np.array(P[-1][:2],float));return np.array(out)
def cr(a,b,c,d,n):
    # centripetal-ish Catmull-Rom through bezier handles limited to segment length
    L=np.linalg.norm(c-b);t1=(c-a);t2=(d-b)
    t1=t1/(np.linalg.norm(t1)+1e-9)*L/3;t2=t2/(np.linalg.norm(t2)+1e-9)*L/3
    p1,p2=b+t1,c-t2;return [(1-t)**3*b+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*c for t in np.linspace(0,1,n,endpoint=False)]
def D(Q,closed=True): return 'M'+'L'.join('%.2f %.2f'%tuple(q) for q in Q)+('Z' if closed else '')
def rot(Q,deg,c):
    a=math.radians(deg);Q=np.asarray(Q,float)[:,:2]-c;return Q@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+c
def ell(x,y,rx,ry,deg=0,n=48):
    t=np.linspace(0,2*math.pi,n,endpoint=False);return rot(np.c_[x+rx*np.cos(t),y+ry*np.sin(t)],deg,(x,y))
def capsule(p,q,r0,r1):
    p,q=np.array(p,float),np.array(q,float);a=math.atan2(*(q-p)[::-1]);t=np.linspace(math.pi/2,1.5*math.pi,14)+a;u=np.linspace(-math.pi/2,math.pi/2,14)+a
    return np.vstack([np.c_[p[0]+r0*np.cos(t),p[1]+r0*np.sin(t)],np.c_[q[0]+r1*np.cos(u),q[1]+r1*np.sin(u)]])
# ---------- layers ----------
F,S,L,DEF=[],[],[],[];nid=[0]
g=lambda v:'#%02x%02x%02x'%((int(v),)*3)
XF=[lambda Q:Q]
def shape(Q,tone=255,lw=4,hard=(),soft=(),grad=(),clip=None):
    """hard: (dx,dy,tone) crisp shadow on the side away from (dx,dy); soft: (dx,dy,blur,strength); grad: (x1,y1,x2,y2,[(pos,strength)..])"""
    Q=XF[0](np.asarray(Q,float)[:,:2]);d=D(Q);nid[0]+=1;c=f'c{nid[0]}';DEF.append(f'<clipPath id="{c}"><path d="{d}"/></clipPath>')
    o=f'<g clip-path="url(#{clip})">' if clip else '<g>'
    big='M-900-900H1800V1900H-900Z';f=f'<path d="{d}" fill="{g(tone)}" stroke="{g(tone)}" stroke-width=".8"/>'
    for dx,dy,t in hard: f+=f'<g clip-path="url(#{c})"><path fill-rule="evenodd" fill="{g(t)}" d="{big}{D(Q+[dx,dy])}"/></g>'
    F.append(o+f+'</g>');s=f'<path d="{d}" fill="#fff"/>'
    for dx,dy,b,k in soft: s+=f'<g clip-path="url(#{c})"><path fill-rule="evenodd" opacity="{k}" style="filter:blur({b}px)" d="{big}{D(Q+[dx,dy])}"/></g>'
    for x1,y1,x2,y2,st in grad:
        nid[0]+=1;DEF.append(f'<linearGradient id="g{nid[0]}" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{p}" stop-color="#000" stop-opacity="{k}"/>' for p,k in st)+'</linearGradient>')
        s+=f'<path d="{d}" fill="url(#g{nid[0]})"/>'
    S.append(o+s+'</g>')
    L.append(o+f'<path d="{d}" fill="#fff" stroke="#000" stroke-width="{lw*.86:.2f}" stroke-linejoin="round"/></g>');return c
def line(P,w=(0,3.2,0),clip=None,raw=False):
    """a brush line: width at start, middle, end"""
    Q=XF[0](P if raw else spline(P));t=np.linspace(0,1,len(Q));k=np.interp(t,[0,.5,1],w)
    if w[0]<w[1]>w[2]: k=np.where(t<.5,w[0]+(w[1]-w[0])*np.sin(math.pi*np.minimum(t,.5)),w[2]+(w[1]-w[2])*np.sin(math.pi*np.minimum(1-t,.5)))
    T=np.gradient(Q,axis=0);N=np.c_[-T[:,1],T[:,0]]/(np.linalg.norm(T,axis=1)[:,None]+1e-9)
    d=D(np.vstack([Q+N*k[:,None]/2,(Q-N*k[:,None]/2)[::-1]]));L.append((f'<g clip-path="url(#{clip})">' if clip else '<g>')+f'<path d="{d}"/></g>')
def black(Q,clip=None):
    Q=XF[0](np.asarray(Q,float)[:,:2]);L.append((f'<g clip-path="url(#{clip})">' if clip else '<g>')+f'<path d="{D(Q)}"/></g>')
def tonefill(Q,tone,clip): 
    Q=XF[0](np.asarray(Q,float)[:,:2]);F.append(f'<g clip-path="url(#{clip})"><path d="{D(Q)}" fill="{g(tone)}"/></g>')
def ball(x,y,r): shape(ell(x,y,r,r),0,2); tonefill_hi(x,y,r)
def tonefill_hi(x,y,r):
    F.append(f'<path d="{D(XF[0](ell(x-r*.36,y-r*.4,r*.26,r*.17,-35)))}" fill="#fff"/>');L.append(f'<path d="{D(XF[0](ell(x-r*.36,y-r*.4,r*.24,r*.15,-35)))}" fill="#fff"/>')
WHITE,PALE,LIGHT,MID,DARK=255,222,196,150,92

def striped(Q,ribs,tones,lw=5.5,soft=(),ribw=2.4):
    """puffed sleeve: outline Q, ribs = curves from top to bottom that divide it into stripes"""
    c=shape(Q,tones[0],0);R=[spline(r,n=24) for r in ribs]
    for i in range(len(R)-1):
        q=np.vstack([R[i],R[i+1][::-1]]);
        if tones[(i)%len(tones)]!=tones[0]: tonefill(q,tones[i%len(tones)],c)
    # shading over the whole sleeve, lines on top
    q=XF[0](np.asarray(Q,float)[:,:2]);s=''
    for dx,dy,b,k in soft: s+=f'<g clip-path="url(#{c})"><path fill-rule="evenodd" opacity="{k}" style="filter:blur({b}px)" d="M-900-900H1800V1900H-900Z{D(q+[dx,dy])}"/></g>'
    S.append(s)
    for r in R[1:-1]: line(r,(ribw*.6,ribw,ribw*.6),c,raw=True)
    L.append(f'<path d="{D(q)}" fill="none" stroke="#000" stroke-width="{lw}" stroke-linejoin="round"/>');return c

def king():
    # --- cape behind everything ---
    c=shape(spline([(196,292),(150,306),(96,340),(52,402),(22,470),(6,560,1),(300,640,1),(594,520,1),(590,470),(566,408),(520,352),(452,304),(400,290,1)],True),MID,6,soft=[(16,-10,26,.95)],grad=[(300,300,300,520,[(0,.75),(1,.2)])])
    for p in ([(92,352),(58,410),(38,480),(30,540)],[(128,330),(84,400),(70,470),(66,540)]): line(p,(0,4,1),c)
    # --- body: doublet ---
    c=shape(spline([(214,330,1),(222,400),(214,470),(206,560,1),(420,560,1),(412,470),(408,400),(420,330,1)],True),LIGHT,5,soft=[(-16,0,16,.8),(10,0,10,.35)],grad=[(0,345,0,440,[(0,.95),(.45,.45),(1,0)])])
    for i,x in enumerate((236,266,360,390)):
        b=(x-314)*.10;q=spline([(x-9,330),(x-9-b,410),(x-9,560)]);r=spline([(x+9,330),(x+9-b,410),(x+9,560)]);tonefill(np.vstack([q,r[::-1]]),DARK,c)
        line(q,(2.2,2.2,2.2),c,raw=True);line(r,(2.2,2.2,2.2),c,raw=True)
    c=shape(spline([(290,330,1),(288,420),(290,560,1),(338,560,1),(340,420),(338,330,1)],True),PALE,3,soft=[(-7,0,7,.5)],grad=[(0,345,0,425,[(0,.9),(.6,.25),(1,0)])])
    for y in (404,): ball(314,y,6)
    # --- sword (behind the right hand) ---
    x=512
    shape([(x-13,64),(x,34),(x+13,64),(x+13,292),(x-13,292)],WHITE,4.5,hard=[(-13,0,LIGHT)],grad=[(0,215,0,292,[(0,0),(1,.6)])])
    line([(x,52),(x,170),(x,290)],(1,3,3.4))
    shape(spline([(x-50,284),(x-30,277),(x,284),(x+30,277),(x+50,284),(x+50,296),(x+28,293),(x,302),(x-28,293),(x-50,296)],True),LIGHT,4,soft=[(-3,-6,4,.7)])
    ball(x-52,289,9.5);ball(x+52,289,9.5)
    # --- sleeves ---
    ly=[(168,318),(110,330),(62,372),(48,430),(66,486),(120,520),(180,500),(214,450),(222,392),(212,340)]
    striped(spline(ly,True),[[(180,300),(60,330),(20,430),(60,540)],[(180,312),(96,346),(66,430),(92,530)],[(184,314),(126,356),(100,432),(118,535)],[(188,316),(150,366),(134,436),(146,535)],[(194,316),(176,370),(168,440),(172,535)],[(202,316),(202,372),(200,440),(196,520)],[(215,316),(260,372),(250,440),(230,520)]],[PALE,DARK],soft=[(-20,-14,22,.75),(0,16,14,.5)])
    ry=[(420,338),(450,322),(500,340),(556,362),(580,404),(566,452),(510,476),(450,462),(414,416),(410,370)]
    striped(spline(ry,True),[[(520,330),(620,380),(600,440),(560,500)],[(514,330),(566,384),(558,440),(530,490)],[(508,330),(534,386),(526,442),(504,490)],[(502,330),(502,388),(492,442),(476,490)],[(496,330),(470,384),(458,436),(450,480)],[(490,330),(438,372),(424,420),(424,470)],[(480,320),(390,340),(390,420),(400,470)]],[DARK,PALE],soft=[(-16,-10,18,.75),(0,14,10,.35)])
    # --- right cuff: a gathered frill, a dark band, then a gloved fist round the grip ---
    c=shape(spline([(488,346,1),(478,364),(462,384,1),(474,391),(485,383,1),(496,396),(508,386,1),(521,397),(533,385,1),(546,391),(562,381,1),(548,362),(540,346,1)],True),WHITE,4.6,hard=[(-9,-3,PALE)],soft=[(-6,-4,5,.45)],grad=[(0,346,0,370,[(0,.95),(1,0)])])
    for P in ([(499,348),(492,366),(485,383)],[(511,348),(511,368),(508,386)],[(524,348),(529,366),(533,385)],[(505,350),(501,372)],[(518,350),(521,374)],[(532,350),(541,368)]): line(P,(2.6,2.4,.8),c)
    shape(spline([(484,342,1),(512,349),(544,342,1),(544,353,1),(512,360),(484,353,1)],True),0,2)
    c=shape(spline([(486,303,1),(481,318),(484,334),(489,346,1),(512,352),(539,346,1),(546,330),(547,312),(541,302,1),(514,297)],True),WHITE,5,hard=[(-8,0,LIGHT)],soft=[(-6,-3,5,.6)])
    for k,(y,x1) in enumerate(((306.5,529),(317,531),(327.5,530),(337.5,526))):
        shape(capsule((490+(k==3)*3,y),(x1,y+1),6.6,6.2),WHITE,3.6,hard=[(-5,-2.4,LIGHT)],soft=[(-2,-2.5,2.5,.45)])
    shape(spline([(546,334,1),(533,330),(520,320),(510,312),(508,305),(515,302),(526,307),(538,312),(547,316,1)],True),WHITE,4,hard=[(-1,-5,LIGHT)])
    line([(511,305),(515,307),(516,311)],(0,1.8,0))
    # --- ermine mantle ---
    c=shape(spline([(222,282,1),(178,302),(150,326),(142,352),(166,356),(178,372),(204,364),(222,384),(248,374),(272,394),(296,380),(314,396),(334,380),(358,394),(382,374),(406,384),(424,362),(450,366),(462,350),(484,344),(474,320),(450,300),(412,282,1)],True),WHITE,5.5,soft=[(-4,-7,6,.42)],grad=[(0,304,0,356,[(0,.98),(.4,.62),(.9,0)])])
    for x,y,a in ((172,334,18),(206,346,12),(240,360,8),(280,373,3),(346,373,-3),(386,360,-8),(422,346,-14),(454,331,-20)):
        q=spline([(x,y-13,1),(x-4,y),(x-5,y+7),(x,y+13,1),(x+5,y+7),(x+4,y)],True);black(rot(q,a,(x,y)),c)
    # --- hair behind the ruff edge / sides of the head ---
    # --- big ruff ---
    rx,ryy=134,82;cx,cy=317,250;N=25;pl=[]
    for i in range(N):
        t=math.radians(-24+ (228)*i/(N-1));pl.append((abs(math.degrees(t)-90),t))
    for _,t in sorted(pl,reverse=True):
        h=math.radians(228/(N-1))*.56;p=lambda r,a:(cx+rx*r*math.cos(a),cy+ryy*r*math.sin(a));bot=max(0,math.sin(t))
        q=spline([(*p(.30,t-h*.9),1),p(.93,t-h),p(1.02,t-h*.7),p(1.045,t),p(1.02,t+h*.7),p(.93,t+h),(*p(.30,t+h*.9),1)],True)
        a,b=p(.3,t),p(1.06,t)
        shape(q,WHITE,3.4,hard=[(-6*abs(math.sin(t))-1,-5*abs(math.cos(t)),PALE)],soft=[(-4*abs(math.sin(t))-1,-3*abs(math.cos(t)),3,.35)],grad=[(a[0],a[1],b[0],b[1],[(0,1),(.36,.72),(.68,.1),(.8,0)])])
    # --- head, tilted a little ---
    XF[0]=lambda Q:rot(Q,-5,(318,190))
    # hair: rolled curls each side
    for s in (-1,1):
        X=lambda P:[(318+s*p[0],*p[1:]) for p in P]
        c=shape(spline(X([(50,128,1),(72,142),(82,168),(80,200),(90,222),(88,246),(70,254),(54,246),(48,226),(46,180)]),True),DARK,5,soft=[(-7,-4,9,.8)],grad=[(0,130,0,190,[(0,.95),(1,.1)])])
        for P in ([(58,138),(70,166),(66,200),(74,226),(66,242)],[(52,150),(58,180),(56,208),(60,230)],[(66,142),(77,172),(74,204),(83,226),(76,246)]): line(X(P),(0,2.6,0),c)
        q=spline(X([(72,246),(82,240),(82,228),(72,226),(66,234),(71,239)]));line(q,(3.4,3,1.5),raw=True)
    # beard: big forked, combed
    B=[(272,196,1),(268,226),(276,256),(290,282),(304,306,1),(312,294),(319,284,1),(326,294),(336,307,1),(348,282),(362,256),(369,226),(365,196,1)]
    c=shape(spline(B,True),DARK,5.5,soft=[(-8,-6,10,.7)],grad=[(0,196,0,268,[(0,1),(.4,.8),(1,.05)])])
    for P in ([(280,214),(282,246),(300,294)],[(290,226),(292,254),(306,296)],[(301,238),(302,262),(310,288)],[(318,244),(317,262),(319,280)],[(334,238),(333,264),(328,288)],[(346,226),(345,256),(334,296)],[(357,214),(355,248),(340,294)]): line(P,(0,2.8,0),c)
    for P in ([(286,216),(287,248),(303,292)],[(296,230),(297,256),(308,288)],[(340,230),(340,258),(332,288)],[(351,218),(350,250),(338,290)]):
        Q=XF[0](spline(P));t=np.linspace(0,1,len(Q));k=2.0*np.sin(math.pi*t);T=np.gradient(Q,axis=0);n=np.c_[-T[:,1],T[:,0]]/(np.linalg.norm(T,axis=1)[:,None]);DD=D(np.vstack([Q+n*k[:,None]/2,(Q-n*k[:,None]/2)[::-1]]))
        S.append(f'<path d="{DD}" fill="#fff"/>');F.append(f'<path d="{DD}" fill="{g(PALE)}"/>')
    # mask face
    M=[(266,132,1),(263,160),(267,188),(279,212),(298,230),(318,236),(338,230),(357,212),(369,188),(373,160),(370,132,1)]
    c=shape(spline(M,True),WHITE,5,hard=[(-17,-4,PALE),(-9,-2,LIGHT)],soft=[(-7,-2,5,.6)],grad=[(0,130,0,146,[(0,.7),(1,0)])])
    for s in (-1,1):
        X=lambda P:[(318+s*p[0],*p[1:]) for p in P]
        # eye hollow, lid crease, heavy brow
        shade=spline(X([(6,156),(24,151),(42,156),(44,170),(26,180),(9,172)]),True);S.append(f'<path d="{D(XF[0](shade))}" opacity=".30" style="filter:blur(4px)"/>')
        black(spline(X([(8,173,1),(16,164),(28,161),(42,165,1),(35,174),(22,177)]),True))
        black(spline(X([(4,156,1),(14,147),(32,141),(49,149,1),(33,149.5),(17,156)]),True))
        # painted marks: small spike above the brow, heart-drop below
        black(spline(X([(26,183,1),(23.2,192),(26,207,1),(28.8,192)]),True))
        line(X([(12,180),(24,184),(38,178)]),(0,1.8,0))
    # nose
    sh=spline([(318,166),(325,184),(330,197),(322,203),(317,200)],True);F.append(f'<path d="{D(XF[0](sh))}" fill="{g(LIGHT)}"/>')
    line([(314,160),(311,178),(307,194),(310,201)],(0,2.6,2));line([(309,201),(318,206),(328,201)],(1,3,1));line([(329,201),(332,195),(329,190)],(2,2,0))
    # moustache: two sweeping curls, light so it reads against the beard
    for s in (-1,1):
        X=lambda P:[(318+s*p[0],*p[1:]) for p in P]
        c=shape(spline(X([(0,208,1),(12,205),(28,212),(44,214),(58,204),(60,193),(68,203),(64,220),(48,231),(28,231),(10,224),(0,217,1)]),True),PALE,4,soft=[(-2,-6,5,.7)])
        for P in ([(5,212),(24,220),(46,222),(60,210)],[(5,216),(22,226),(44,227)]): line(X(P),(0,2,0),c)
    black(spline([(306,231,1),(318,227),(330,231,1),(318,237)],True))
    # --- crown ---
    XF[0]=lambda Q:rot(np.c_[318+(Q[:,0]-318)*1.02,15+(Q[:,1]-16)*.885],-5,(318,190))
    c=shape(spline([(262,120,1),(236,84),(232,56),(262,44),(292,40),(318,46),(344,40),(374,44),(404,56),(400,84),(374,120,1)],True),MID,5,soft=[(-10,8,14,.9)],grad=[(0,52,0,120,[(0,.35),(1,1)])])
    line([(318,46),(317,80),(318,118)],(1,3.4,1),c);line([(286,44),(276,80),(284,118)],(0,2.6,0),c);line([(350,44),(360,80),(352,118)],(0,2.6,0),c)
    top=[(226,40),(270,24),(318,16),(366,24),(410,40)];bx=[(252,120),(284,126),(318,128),(352,126),(384,120)]
    cr=[(258,122,1),(243,84),(226,44,1),(247,60),(262,86,1),(268,56),(270,28,1),(283,54),(293,84,1),(307,54),(318,20,1),(329,54),(343,84,1),(353,54),(366,28,1),(368,56),(374,86,1),(389,60),(410,44,1),(393,84),(378,122,1),(318,132)]
    c=shape(spline(cr,True),LIGHT,5.5,hard=[(9,3,WHITE)],soft=[(-6,-5,8,.75)],grad=[(0,78,0,126,[(0,0),(1,.75)])])
    for x,y in top: shape(ell(x,y,9.3,10.5),0,2); tonefill_hi(x,y,9.5)
    for x,y,r in ((246,72,3),(277,68,3.4),(318,66,4.2),(359,68,3.4),(390,72,3)): shape(ell(x,y,r,r*1.9),WHITE,2.4)
    c=shape(spline([(254,116,1),(286,124),(318,126),(350,124),(382,116,1),(378,142,1),(350,149),(318,151),(286,149),(258,142,1)],True),PALE,5,soft=[(-7,-4,6,.7)])
    for i,x in enumerate((272,295,318,341,364)):
        y=137-abs(x-318)*.075;r=8.5 if i%2==0 else 5
        if i%2==0: shape([(x,y-r),(x+r*.8,y),(x,y+r),(x-r*.8,y)],DARK,2.6,hard=[(3,3,WHITE)])
        else: ball(x,y,4)
    XF[0]=lambda Q:Q
def sash():
    a=-math.degrees(math.atan2(70,600));R=lambda Q:rot(Q,a,(CX,CY));B=30
    c=shape(R([(-60,CY-B),(660,CY-B),(660,CY+B),(-60,CY+B)]),PALE,6)
    for i in range(-8,9):
        x=CX+i*46;shape(R([(x,CY-22),(x+19,CY),(x,CY+22),(x-19,CY)]),DARK if i%2 else MID,2.6,soft=[(-5,-5,6,.5)],clip=c)
        for s in (-1,1): 
            q=R([(x+23,CY+s*17)]);shape(ell(*q[0],3.6,3.6),0,1)
    for s in (-1,1): L.append(f'<path d="{D(R([(-60,CY+s*23),(660,CY+s*23)]),False)}" fill="none" stroke="#000" stroke-width="2.6"/>')
    # rosette in the middle, same upside down
    for i in range(20):
        t=2*math.pi*i/20;h=math.pi/20*1.12;p=lambda r,u:(CX+r*math.cos(u),CY+r*math.sin(u));a0,b0=p(14,t),p(56,t)
        shape(spline([(*p(12,t-h),1),p(44,t-h),p(55,t),p(44,t+h),(*p(12,t+h),1)],True),WHITE,3.2,grad=[(*a0,*b0,[(0,1),(.45,.75),(.9,.05),(1,0)])])
    shape(ell(CX,CY,24,24),PALE,4.5);shape(ell(CX,CY,16,16),DARK,3.4,grad=[(CX,CY-16,CX,CY+16,[(0,.8),(.5,0),(1,.8)])])
    shape([(CX,CY-11),(CX+7,CY),(CX,CY+11),(CX-7,CY)],WHITE,2.6)
a=math.atan2(70,600);ex=70/600
half=f'<clipPath id="half"><path d="M-10-10H{W+10}V{CY-(W+10-CX)*ex}L-10 {CY+(CX+10)*ex}Z"/></clipPath>'
king();k=[len(F),len(S),len(L)];sash()
def layer(X,n): return f'<g clip-path="url(#half)" id="u">{"".join(X[:n])}</g><use href="#u" transform="rotate(180 {CX} {CY})"/>'+''.join(X[n:])
for nm,X,n in (('F',F,k[0]),('S',S,k[1]),('L',L,k[2])):
    open(f'{nm}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{half}{"".join(DEF)}</defs><rect width="{W}" height="{H}" fill="#fff"/>{layer(X,n)}</svg>')
