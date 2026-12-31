from cast import *
from joker import joker,mask,suits
from font import *
import os
HERE=os.path.dirname(os.path.abspath(__file__))
F=Font(next(p for p in (HERE+'/smythe.woff2',HERE+'/fonts/smythe/files/smythe-latin-400-normal.woff2') if os.path.exists(p)))
# ---------------------------------------------------------------- suit symbols, about 1 unit tall, centre 0,0
def sym(k):
    if k=='h': g=Polygon(np.r_[(q:=smooth([(0,-.30),(.13,-.45),(.30,-.49),(.45,-.38),(.48,-.18),(.38,.06),(.20,.28),(.07,.43),(0,.53)],False,12)),(q*[-1,1])[::-1]]).buffer(0)
    elif k=='d': g=diamond(0,0,.40,.54,.16)
    elif k=='s':
        q=smooth([(0,-.53),(.07,-.41),(.22,-.24),(.40,-.05),(.47,.13),(.40,.29),(.24,.33),(.10,.25),(.035,.17)],False,12);st=smooth([(.02,.12),(.05,.33),(.11,.45),(.20,.52)],False,12)
        g=U([Polygon(np.r_[q,(q*[-1,1])[::-1]]).buffer(0),Polygon(np.r_[st,(st*[-1,1])[::-1]]).buffer(0)])
    else:
        st=smooth([(.03,.0),(.05,.30),(.11,.44),(.20,.52)],False,12);r=.225
        g=U([disc(0,-.285,r),disc(-.245,.09,r),disc(.245,.09,r),disc(0,-.03,.13),Polygon(np.r_[st,(st*[-1,1])[::-1]]).buffer(0)])
    return g
SYM={k:sym(k) for k in 'shcd'}
def shape(k,x=0,y=0,s=1): return A.translate(A.scale(SYM[k],s,s,origin=(0,0)),x,y)
def pip(d,k,x,y,s,rot=0,detail=True):
    n=k in 'sc'
    with d.g(tf(x,y,rot)):
        g=shape(k,0,0,s);d.fill(g,NAVY if n else BEIGE,max(.55,s*.036))
        if detail:
            with d.clip(g.buffer(-s*.02)):
                x0,y0,x1,y1=g.bounds;u=np.linspace(-.42*PI,.47*PI,15)
                for i,a in enumerate(u): # engraved shade along the right side
                    p=LineString([(0,s*.02),(math.cos(a)*s,s*.02+math.sin(a)*s)]).intersection(g);e=[q for h in getattr(p,'geoms',[p]) if h.geom_type=='LineString' for q in h.coords]
                    if e: e=np.array(max(e,key=lambda q:q[0]**2+q[1]**2));d.line([e,e*.70+np.array([0,s*.02*.3])],s*.034,L,'in',False)
            cy={'s':.04,'h':-.10,'c':-.03,'d':0}[k]*s
            if n: d.fill(crescent(s*.012,cy,s*.125,-30,.44,.80),W,0)
            else:
                for i in range(8): a=PI*i/4;d.fill(taper([(math.cos(a)*s*.075,cy+math.sin(a)*s*.075),(math.cos(a)*s*(.165 if i%2==0 else .135),cy+math.sin(a)*s*(.165 if i%2==0 else .135))],[s*.036,.1],False),W,0)
                d.fill(disc(0,cy,s*.058),W,0)
def index(d,r,k):
    n=k in 'sc';f=NAVY if n else BEIGE;H=22;top=-143.5
    for t in ('rotate(0)','rotate(180)'):
        with d.g(t):
            if r=='10':
                for ch,x,w in (('1',-97.6,5.2),('O',-88.8,9.6)): d.fill(fit(F.glyph(ch).buffer(.030),x,top,H,w,1.0),f,.62 if n else .8)
            else: d.fill(fit(F.glyph(r).buffer(.030),-92,top,H,15.4,1.12),f,.62 if n else .8)
            pip(d,k,-92,-109.6,14,0,False)
def number(n,k):
    d=D(n);S=37;X=41;T=99;R={2:[(0,T)],3:[(0,T),(0,0)],4:[(X,T)],5:[(X,T),(0,0)],6:[(X,T),(X,0)],7:[(X,T),(X,0),(0,-T/2)],8:[(X,T),(X,0),(0,T/2)],9:[(X,T),(X,T/3),(0,0)],10:[(X,T),(X,T/3),(0,T*2/3)]}[n]
    P=set()
    for x,y in R:
        for sx in ((1,-1) if x else (1,)):
            for sy in ((1,-1) if y and not(n==7 and x==0) else (1,)): P.add((sx*x,sy*y))
    for x,y in sorted(P): pip(d,k,x,y,S,180 if y>0 else 0)
    index(d,str(n),k);return d.svg()
# ---------------------------------------------------------------- aces
def frame_(d,g,main,trim,inner):
    d.fill(g,trim,1.6);i=g.buffer(-3.2);d.fill(i,main,1.1);j=g.buffer(-5.2);d.stroke(max(getattr(j,'geoms',[j]),key=lambda q:q.area).exterior.coords,.7,inner,False);return g.buffer(-6.4)
def sunface(d,x,y,r,n=24):
    for i in range(n):
        a=2*PI*i/n;R=r*(2.15 if i%2==0 else 1.72);q=.13;p=lambda t,rr:(x+math.cos(a+t)*rr,y+math.sin(a+t)*rr)
        d.fill(arr([p(-q,r*.9),p(-.03+.05*(i%2),r*1.45),p(0,R),p(.07,r*1.42),p(q,r*.9)],6),NAVY if i%2 else W,.8)
    d.fill(disc(x,y,r),SAND,1.2)
    with d.clip(disc(x,y,r)): d.hatch([(x-r*.8,y-r*.6),(x-r,y),(x-r*.75,y+r*.66),(x-r*.2,y+r)],[(r*.45,0),(r*.3,-r*.3)],16,1.0);d.hatch([(x+r,y-r*.2),(x+r*.75,y+r*.66)],[(-r*.25,0),(-r*.2,-r*.2)],8,.7)
    with d.g(f'translate({x} {y+r*.02}) scale({r/17:.3f})'):
        for q in(-1,1): eye(d,q*6,-2.4,7,2.8,0,1,q,0,NAVY);brow(d,[(q*2.4,-7),(q*6.2,-9),(q*10.6,-7)],1.5);d.stroke([(q*10.4+math.cos(t)*t*.24,4.4+math.sin(t)*t*.24) for t in np.linspace(0,9,20)],.55,L,False)
        d.line([(-1.4,-5),(-1.2,0),(-2.4,3.6),(0,4.8),(2,3.8)],1.0,L,'swell');d.fill([(-4.4,8.6),(-1.6,7.4),(0,7.9),(1.6,7.4),(4.4,8.6),(1.8,10.8),(-1.8,10.8)],BEIGE,.6,sm=True);d.line([(-5.4,8.2),(0,9.1),(5.4,8.2)],1.0,L)
def ace(k):
    d=D(7)
    if k=='s':  # the astronomical clock
        g=shape('s',0,-4,128);
        for i in range(48): a=2*PI*i/48;d.line([(math.cos(a)*66,-4+math.sin(a)*66),(math.cos(a)*(84 if i%4==0 else 76 if i%2==0 else 71),-4+math.sin(a)*(84 if i%4==0 else 76 if i%2==0 else 71))],1.3,BEIGE,'in',False)
        d.fill(g.buffer(5),W,0);r=frame_(d,g,L,BEIGE,NAVY);cy=2
        with d.clip(r): d.dots(r.difference(disc(0,cy,34)),90,SAND,(.3,.7),3.4,22,(1.6,3.2))
        d.fill(disc(0,cy,33),BEIGE,1.2);d.fill(disc(0,cy,26.4),NAVY,1.0);d.stroke(disc(0,cy,31.4).exterior.coords,.5,L,False)
        num=['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']
        for i,t in enumerate(num):
            with d.g(f'translate(0 {cy}) rotate({i*30})'):
                w=1.9;x=-(sum(2.6 if c in 'XV' else 1.3 for c in t))/2
                for c in t:
                    if c=='I': d.stroke([(x+.65,-30.8),(x+.65,-27.4)],.75,L,False);x+=1.3
                    elif c=='V': d.stroke([(x+.3,-30.8),(x+1.3,-27.4),(x+2.3,-30.8)],.6,L,False);x+=2.6
                    else: d.stroke([(x+.3,-30.8),(x+2.3,-27.4)],.6,L,False);d.stroke([(x+2.3,-30.8),(x+.3,-27.4)],.6,L,False);x+=2.6
        with d.clip(disc(0,cy,26.4)):
            d.fill(disc(0,cy+13,20),L,.9);d.stroke(disc(0,cy+7,14).exterior.coords,.7,BEIGE,False);d.stroke(disc(0,cy-6,21).exterior.coords,.7,BEIGE,False);d.dots(disc(0,cy+13,18),16,SAND,(.25,.5),3,5,(1.1,1.8))
        for a,l,t in ((-52,22,'sun'),(118,20,'moon')):
            with d.g(f'translate(0 {cy}) rotate({a})'):
                d.fill([(-6,-1.2),(l-4,-.7),(l-4,.7),(-6,1.2)],BEIGE,.7)
                if t=='sun': d.fill(star4(l-1,0,5.4,.55,8),SAND,.7);d.fill(disc(l-1,0,2),BEIGE,.5)
                else: d.fill(disc(l-2,0,4),SAND,.7);d.fill(crescent(l-2,0,4,0,.4,.85),L,.3)
        d.fill(ring(9,3.4,3,cy-3),SAND,.8)
        for i in range(12): a=2*PI*i/12;d.stroke([(3+math.cos(a)*7.4,cy-3+math.sin(a)*7.4),(3+math.cos(a)*10.6,cy-3+math.sin(a)*10.6)],.5,L,False)
        d.fill(disc(0,cy,2.4),BEIGE,.8);d.fill(crescent(0,-46,6,-90,.42,.8),SAND,0);d.fill(star4(0,-49,3.2,.25),W,0)
    if k=='h':  # the sun
        g=shape('h',0,0,118)
        for q in(-1,1): 
            swallow(d,q*70,-71,.70,q>0,-q*10)
        r=frame_(d,g,BEIGE,NAVY,L)
        with d.clip(r):
            for i in range(56): a=2*PI*i/56;d.line([(math.cos(a)*34,-7+math.sin(a)*34),(math.cos(a)*100,-7+math.sin(a)*100)],2.0 if i%2 else 1.1,L if i%2 else W,'out' if 0 else 'swell',False)
        sunface(d,0,-7,18)
        for q in(-1,1): fern(d,[(q*4,68),(q*24,62),(q*44,46),(q*56,26)],NAVY,15,10)
        d.fill(heart(0,68,7),BEIGE,.9)
    if k=='c':  # the moth in the forest at night
        g=shape('c',0,-4,126)
        for q in(-1,1): fern(d,[(q*33,59),(q*50,52),(q*68,34),(q*80,8)],BEIGE,16,12);fern(d,[(q*30,-62),(q*46,-58),(q*62,-44),(q*70,-26)],NAVY,13,9)
        d.fill(g.buffer(4),W,0);r=frame_(d,g,L,BEIGE,NAVY)
        with d.clip(r): d.dots(r,110,SAND,(.3,.65),3.4,24,(1.4,2.8))
        d.fill(crescent(0,-47,11,-90,.42,.80),SAND,.8);d.fill(star4(0,-50,5,.25),W,0)
        moth(d,0,3,1.52)
    if k=='d':  # the hourglass and the harvest
        g=diamond(0,0,50,72,.10)
        for q in(-1,1):
            for a,s in ((58,46),(40,40),(24,34)): ear(d,(q*2,74),-90+q*a,28,8,BEIGE if a!=40 else SAND,s)
        d.fill(g.buffer(3.5),W,0);r=frame_(d,g,BEIGE,NAVY,L)
        with d.clip(r):
            for i in range(-9,10):
                for j in range(-9,10):
                    if (i+j)%2==0: x,y=i*6.6,j*9.4;d.fill(diamond(x,y,6.6,9.4,0),SAND if (i//1)%2 else BEIGE,.6)
            for i in range(48): a=2*PI*i/48;d.line([(math.cos(a)*30,math.sin(a)*34),(math.cos(a)*46,math.sin(a)*52)],1.2,L,'in',False)
        d.fill(A.scale(disc(0,0,30),.86,1.08),NAVY,1.2);d.stroke(A.scale(disc(0,0,28),.86,1.08).exterior.coords,.6,SAND,False);hourglass(d,0,2,.92)
    index(d,'A',k);return d.svg()
def jokercard(k):
    d=D(1);d.raw(joker(k))
    for t in ('rotate(0)','rotate(180)'):
        with d.g(t):
            for i,ch in enumerate('JOKER'): d.fill(fit(F.glyph(ch).buffer(.03),-93,-143+i*14.6,12.4,10,1.1),(NAVY if t=='rotate(0)' else BEIGE),.5)
            with d.g('translate(0 0)'): d.fill(star4(-93,-64,3.2,.25),NAVY if t=='rotate(0)' else BEIGE,.4)
    return d.svg()
def courtcard(n):
    r,k=n[0],n[1].lower();d=D(1);d.raw(draw(n));index(d,r,k)
    for t in (0,180):
        with d.g(f'rotate({t})'): pip(d,k,-65,-122,25)
    return d.svg()
NAMES={'s':'spades','h':'hearts','c':'clubs','d':'diamonds'}
def jobs():
    o=[]
    for k in 'shcd':
        o.append((NAMES[k]+'-ace',('ace',k)));o+=[(f'{NAMES[k]}-{n}',('num',n,k)) for n in range(2,11)];o+=[(f'{NAMES[k]}-{w}',('court',c+k.upper())) for c,w in(('J','jack'),('Q','queen'),('K','king'))]
    return o+[('joker-two-faces',('joker',1)),('joker-no-face',('joker',2))]
def make(j): return {'ace':lambda a:ace(a),'num':lambda n,k:number(n,k),'court':lambda n:courtcard(n),'joker':lambda k:jokercard(k)}[j[1][0]](*j[1][1:])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as X
    J=jobs()
    with X(4) as e: S=list(e.map(make,J))
    M={j[0]:s for j,s in zip(J,S)};json.dump(M,open(HERE+'/deck.json','w'))
