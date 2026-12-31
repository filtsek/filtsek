from orn import *
import json
rng=np.random.default_rng(21)
def d_(g,tol=.03):
    d=''
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<.05: continue
        for r in [p.exterior,*p.interiors]: d+='M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in np.asarray(r.simplify(tol).coords)[:-1])+'Z'
    return d
P=lambda g,fill,extra='':f'<path fill="{fill}" fill-rule="evenodd" {extra}d="{d_(g)}"/>'
TX=lambda n:f'url(#{n})'
INK='#14110F'
def star(x,y,r,n=8,inner=.24,rot=0,alt=.55):
    q=[]
    for i in range(2*n):
        a=PI*i/n+rot-PI/2;rr=r*inner if i%2 else r*(1 if (i//2)%2==0 else alt);q.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    return Polygon(q)
def spike(a,r0,r1,w,kink=.18):
    """engraved ray: narrow at the ring, swelling, then a long needle"""
    u=np.linspace(0,1,40);r=r0+(r1-r0)*u;ww=w*((1-u)**1.5)*(1+.9*np.exp(-((u-kink)/.09)**2))+.12;p=np.c_[np.cos(a)*r,np.sin(a)*r];return taper(p,ww,False)
def corona(R,L1,L2,L3,n=16,w=6,rnd=None):
    """gold body of an eclipse: long, middle and short rays; symmetric both ways"""
    g=[disc(0,0,R*1.30)]
    m=n*4
    for i in range(m):
        a=2*PI*i/m
        k=i%16
        q=i%(m//4);q=min(q,m//4-q)          # mirror-symmetric index inside a quarter
        if q==0: L,ww=(L1 if i%(m//2)==0 else L1),w
        elif q==m//8: L,ww=L2,w*.85
        elif q%4==0: L,ww=L2*.8,w*.7
        elif q%2==0: L,ww=L3*1.25,w*.75
        else: L,ww=L3*(.78+.12*(q%3)),w*.8
        g.append(spike(a,R*1.15,R*1.15+L,ww))
    return U(g)
def sun_detail(R):
    """engraving on the corona ring"""
    o=[]
    for i in range(48):
        a=2*PI*(i+.5)/48;o.append(taper([(math.cos(a)*r,math.sin(a)*r) for r in np.linspace(R*1.12,R*(1.20 if i%2 else 1.27),8)],np.linspace(.75,.2,8),False))
    o.append(ring(R*1.07,.45));return U(o)
# ---------------------------------------------------------------- people
HT=[0,.008,.03,.06,.10,.135,.165,.19,.225,.28,.40,.55,.7,.86,1.0,1.1]
HW=[0,.013,.036,.057,.066,.062,.055,.070,.098,.118,.132,.148,.172,.212,.27,.31]
def smoothstep(x): return x*x*(3-2*x)
class Robe:
    def __init__(s,x,top,H,lean=0,wide=1.0,look=0,seed=1):
        s.x,s.top,s.H,s.lean,s.wide,s.look=x,top,H,lean,wide,look;s.r=np.random.default_rng(seed)
    def half(s,t): h=np.interp(t,HT,HW)*s.H;return h*np.where(np.asarray(t)>.2,s.wide,1)
    def cx(s,t): t=np.asarray(t);return s.x+s.lean*s.H*t+s.look*s.H*.02*np.exp(-((t-.05)/.07)**2)
    def pt(s,t,k): return np.c_[s.cx(t)+s.half(t)*k,s.top+s.H*np.asarray(t)]
    def body(s):
        t=np.r_[np.linspace(0,.2,26),np.linspace(.21,1.1,40)];R=s.pt(t,1);L=s.pt(t,-1);return Polygon(np.r_[R,L[::-1]]).buffer(1.1).buffer(-1.1).buffer(-.5).buffer(.5)
    def folds(s,n=9,sym=False):
        o=[];K=np.linspace(-.86,.86,n)
        for i,k in enumerate(K):
            if sym and (k>1e-6 or abs(k)<.1): continue
            t0=s.r.uniform(.25,.40)+.06*abs(k);t1=s.r.uniform(.72,1.08);t=np.linspace(t0,t1,40);u=np.linspace(0,1,40)
            kk=k*(.80+.20*u)+.03*np.sin(u*4+i);w=.2+.95*np.sin(PI*u**.65)**1.3
            g=taper(s.pt(t,kk),w*s.H/95,False);o.append(g)
            if i%2==0:
                t2=np.linspace(t0+.12,min(t1,.95),24);o.append(taper(s.pt(t2,kk[:24]+.07),np.linspace(.6,.15,24)*s.H/95,False))
        H=s.H;c=lambda a,b:(float(s.cx(b))+a*H,s.top+b*H)
        # hood: rim, neck folds, shoulder wrap
        o+=[taper(smooth([c(-.064,.150),c(-.03,.176),c(0,.184),c(.03,.176),c(.064,.150)],False),np.r_[np.linspace(.3,1.1,28),np.linspace(1.1,.3,29)]*H/95,False),
            taper(smooth([c(-.095,.226),c(-.05,.232),c(0,.236),c(.05,.232),c(.095,.226)],False),np.r_[np.linspace(.15,.8,28),np.linspace(.8,.15,29)]*H/95,False),
            *([] if sym else [taper(smooth([c(.004*s.look,.006),c(.034*s.look,.05),c(.040*s.look,.10),c(.026*s.look,.155)],False),np.linspace(.2,.8,43)*H/95,False)]),
            *([taper([c(0,.012),c(0,.07),c(0,.15)],np.array([.15,.8,.4])*H/95,False)] if sym else [taper(smooth([c(-.045,.142),c(-.012,.158),c(.02,.150)],False),np.linspace(.6,.12,29)*H/95,False)]),
            taper(smooth([c(-.03,.192),c(-.045,.26),c(-.075,.34)],False),np.linspace(.7,.12,29)*H/95,False),taper(smooth([c(.03,.192),c(.04,.25),c(.07,.32)],False),np.linspace(.7,.12,29)*H/95,False)]
        g=U(o)
        if sym: g=U([g,A.scale(g,-1,1,origin=(s.x,0))])
        return g.intersection(s.body())
def hand(p,a,k,flip=1,spread=1.0):
    """open hand reaching along angle a; k = size"""
    g=[Polygon(smooth([(-.6,-1.35),(1.6,-1.75),(3.9,-1.95),(4.3,0),(3.9,1.8),(1.6,1.6),(-.6,1.3)],True,8))]
    for off,ln,an,b in((-1.45,3.7,-.50,.22),(-.5,4.6,-.17,.10),(.5,4.5,.13,-.10),(1.42,3.7,.46,-.20)):
        Q,_,u=path((3.3,off),an*spread,ln*1.12,b,0,20);g.append(taper(Q,1.12-.42*u))
    Q,_,u=path((.8,-1.0),-1.15*spread,4.4,.70,0,20);g.append(taper(Q,1.35-.6*u))
    h=U(g).buffer(-.16).buffer(.16)
    cr=U([taper([(2.0,-1.2),(3.0,-.1),(3.2,1.2)],[.1,.32,.1],False)])
    f=lambda q:A.translate(A.rotate(A.scale(q,k,k*flip,origin=(0,0)),math.degrees(a),origin=(0,0)),*p);return f(h),f(cr)
def arm(S,Tg,k,out,sleeve=.60,flip=1,wd=1.0,drop=1.0):
    """S shoulder, Tg wrist, out=+1/-1 side on which the sleeve hangs. returns sleeve, forearm, hand, lines"""
    S,Tg=np.array(S,float),np.array(Tg,float);v=Tg-S;L=np.hypot(*v);u=v/L;n=np.array([-u[1],u[0]])*out;a=math.atan2(u[1],u[0])
    E=S+u*L*sleeve;q=lambda t,m:tuple(S+u*L*t+n*m*wd*k)
    sl=Polygon(smooth([q(-.12,-3.2),q(.18,-3.1),q(.42,-2.9),q(sleeve,-3.1),q(sleeve+.045,-.2),q(sleeve-.02,3.4),q(sleeve-.13,6.6*drop),q(sleeve-.28,9.6*drop),q(.05,11.5*drop),q(-.2,11*drop),q(-.34,5)],True,12)).buffer(0)
    fa=taper([tuple(S+u*L*t) for t in np.linspace(sleeve-.12,1.0,20)],np.linspace(4.0,2.75,20)*k,False)
    h,cr=hand(tuple(Tg-u*.4*k),a,k,flip)
    fl=[]
    for m0,m1,t1 in((-1.2,-1.4,.44),(2.2,1.0,.50),(5.6,3.2,.40)):
        t=np.linspace(-.08,t1,24);fl.append(taper([q(x,m0+(m1-m0)*(x+.08)/(t1+.08)+.5*math.sin(x*7)) for x in t],(.15+.75*np.sin(PI*np.linspace(0,1,24)))*k**.5,False))
    return sl,fa,h,U([*fl,cr]).intersection(U([sl,h]))
def outlined(g,fill,w=.6,line=INK): return P(g.buffer(w),line)+P(g,fill)
def figure(R,tone='robe',shade=0,folds=9,sym=False,arms=(),lines=INK,skin='#EFE6D6',w=.6):
    """arms: (shoulder k,t),(wrist),k,out,flip,darkarm"""
    s=''
    B=R.body()
    for a in arms:
        S=R.pt([a['t']],a['s'])[0];sl,fa,h,fl=arm(S,a['to'],a['k'],a['out'],flip=a.get('flip',1),sleeve=a.get('sleeve',.6),wd=a.get('wd',1),drop=a.get('drop',1))
        dark=a.get('dark');sk='#1A1614' if dark else skin
        s+=outlined(U([fa,h]),sk,w*.85,lines if not dark else INK)+(P(fl.intersection(h),lines) if not dark else '')
        s+=outlined(sl,TX(tone),w)+(P(sl,'#000',f'opacity="{.72 if dark else shade}" ') if (dark or shade) else '')+P(fl.intersection(sl),lines if not dark else '#5c5249')
    s+=outlined(B,TX(tone),w)+(P(B,'#000',f'opacity="{shade}" ') if shade else '')+P(R.folds(folds,sym),lines)
    return s
