from art import *
def halo(shape,gap,seed=0,scale=1):
    """rays that start at the outline of the suit symbol, like light behind an eclipse"""
    b=shape.buffer(gap);o=[];thin=[];N=96
    def edge(a):
        l=LineString([(0,0),(200*math.cos(a),200*math.sin(a))]).intersection(b.exterior);c=[np.hypot(*p.coords[0]) for p in getattr(l,'geoms',[l]) if p.geom_type=='Point'];return max(c)
    for i in range(N):
        a=2*PI*i/N-PI/2;j=min(i,N-i);r=edge(a)
        if i%2: thin.append(taper([(math.cos(a)*(r+2),math.sin(a)*(r+2)),(math.cos(a)*(r+13+5*(j%4==1)),math.sin(a)*(r+13+5*(j%4==1)))],[.6,.25],False));continue
        L,w=(27,4.6) if j%24==0 else (20,4.2) if j%12==0 else (13,3.6) if j%4==0 else (8,3.0)
        o.append(spike(a,r-1.5,r+L*scale,w))
    ringg=b.buffer(1.5).difference(b.buffer(-.1))
    g=U([*o,ringg]).difference(b.buffer(-.2));g=U([g.intersection(box(0,-200,200,200))]);g=U([g,mx(g)]);t=U(thin).intersection(box(0,-200,200,200));return g,U([t,mx(t)])
def ace(k,S,cy,r):
    dark=k in 'sc';main=TX('ink') if dark else TX('gold');acc=TX('gold') if dark else INK;pale='#F3DFAE' if dark else '#FFF6E2'
    h,t=halo(S,2.6);s=P(t,TX('gold'))+outlined(h,TX('gold'),.45)+P(S,main)
    line=S.buffer(-2.6).difference(S.buffer(-3.5));s+=P(line,acc)
    c=s4(corona(r,r*1.75,r*1.25,r*.62,16,r*.40).intersection(box(0,-200,200,0)));c=A.translate(c,0,cy);room=S.buffer(-4.6);c=c.intersection(room)
    fine=[]
    for i in range(56):
        a=2*PI*(i+.5)/56;f=(1,.75,.88)[min(i%6,5-i%6)];fine.append(taper([(math.cos(a)*r*1.9,cy+math.sin(a)*r*1.9),(math.cos(a)*r*(1.9+1.1*f),cy+math.sin(a)*r*(1.9+1.1*f))],[.5,.2],False))
    fine=U(fine).intersection(room);s+=P(fine.difference(c.buffer(.5)),acc if dark else INK)
    s+=P(c,acc)+P(disc(0,cy,r*1.05),main if dark else TX('gold'))+P(ring(r*1.02,.5,0,cy),pale)+P(star(0,cy,r*.62,8,.2),pale if dark else INK)
    rg=np.random.default_rng(5);pts=[];rm=room.buffer(-1.2).difference(U([c.buffer(1.4),disc(0,cy,r*2.2)]))
    x0,y0,x1,y1=S.bounds
    for _ in range(900):
        x,y=rg.uniform(1.5,x1),rg.uniform(y0,y1);q=rg.choice([2.3,1.6,.6,.45,.4])
        if rm.contains(Point(x,y).buffer(q)) and all(math.hypot(x-a,y-b)>q+z+1.5 for a,b,z in pts): pts.append((x,y,q))
        if len(pts)>26: break
    st=U([star(x,y,q,8 if q>2 else 4,.24) if q>1 else disc(x,y,q) for x,y,q in pts]);s+=P(U([st,mx(st)]),pale if dark else INK)
    json.dump(dict(art=s),open(f'ace-{k}.json','w'))
hp=A.translate(heart(0,0,44,0),0,-1);dp=diamond(0,0,36,52,.05)
sp=A.translate(U([A.scale(heart(0,-3,45),1,-1,origin=(0,0)),Polygon(smooth([(0,18),(3.2,35),(14,50),(0,48),(-14,50),(-3.2,35)]))]),0,-3)
r=20.5;cp=A.translate(U([disc(0,-25,r),disc(-24.5,10.5,r),disc(24.5,10.5,r),disc(0,0,16),Polygon(smooth([(0,10),(3.6,33),(14.5,49),(0,47),(-14.5,49),(-3.6,33)]))]),0,-1)
ace('h',hp,2,9.5);ace('d',dp,0,9.5);ace('s',sp,1,9.5);ace('c',cp,0,9)
def joker(name,dark):
    s='';R=17;cy=-66;T=lambda g:A.translate(g,0,cy)
    rays=[]
    for i in range(144):
        a=2*PI*(i+.5)/144;f=(1,.7,.85,.6)[min(i%8,7-i%8)];r0=33;rays.append(taper([(math.cos(a)*r0,math.sin(a)*r0),(math.cos(a)*(r0+30*f),math.sin(a)*(r0+30*f))],[.6,.22],False))
    s+=P(T(s4(U(rays).intersection(box(0,-200,200,0)))),'#D2A655')
    C=s4(corona(R,40,27,12,16,6).intersection(box(0,-200,200,0)))
    s+=outlined(T(C),TX('gold'),.5)+P(T(sun_detail(R)),INK)
    if dark: s+=outlined(T(disc(0,0,R)),INK,.7)+P(T(U([star(0,0,6,8,.16),s4(U([star(8,-7.4,1.4,4,.25),star(0,-12,1.2,4,.25),star(12,0,1.2,4,.25),disc(5,-9.6,.4),disc(10.4,-3.6,.4)]))])),'#E9C983')
    else: s+=outlined(T(disc(0,0,R)),TX('gold'),.7)+P(T(U([ring(R-2.6,.6),star(0,0,10,8,.3),s4(U([disc(8.4,-8.4,.7),disc(4.2,-11.4,.5),disc(11.4,-4.2,.5)]))])),INK)
    st=[(62,-40,5),(70,-78,3.2),(52,-104,3.8),(74,-18,2.6),(48,-10,3.6),(66,14,4.4),(80,42,2.6),(54,40,2.4),(70,74,3.0),(22,-122,2.6)]
    s+=P(U([U([star(x,y,r,8,.22),star(-x,y,r,8,.22)]) for x,y,r in st]),TX('gold'))
    rg=np.random.default_rng(8);d=U([disc(rg.uniform(26,86),rg.uniform(-110,105),rg.uniform(.35,.85)) for _ in range(60)]);s+=P(U([d,mx(d)]),TX('gold'))
    tone='ink' if dark else 'robe';ln='#6d6257' if dark else INK
    def fig(R,**k): return figure(R,tone=tone,**k)
    kn=''   # distant pilgrims
    for x,top,h,sh in((62,72,54,.0),(50,64,61,.0),(37,57,69,.0)): kn+=figure(Robe(x,top,h,0,.95,-1,int(x)),tone='robe',shade=.5 if dark else .2,folds=6,w=.55)
    s+=f'<g>{kn}</g><g transform="scale(-1,1)">{kn}</g>'
    B=Robe(0,-22,146,0,1.02,0,31)
    a=figure(Robe(0,-22,146),tone=tone) if 0 else ''
    ar=[dict(s=q*.80,t=.245,to=(q*29,-43),k=2.0,out=q,flip=1 if q>0 else -1,sleeve=.56,drop=.62,wd=.92) for q in(1,-1)]
    # arms are drawn once and mirrored so both sides match exactly
    one=figure(B,tone=tone,arms=[ar[0]],lines=ln,sym=True,folds=15,w=.75);n=one.index('<path',0)
    body=figure(B,tone=tone,lines=ln,sym=True,folds=15,w=.75);armonly=one[:len(one)-len(figure(Robe(0,-22,146,0,1.02,0,31),tone=tone,lines=ln,sym=True,folds=15,w=.75))]
    s+=f'<g>{armonly}</g><g transform="scale(-1,1)">{armonly}</g>{figure(Robe(0,-22,146,0,1.02,0,31),tone=tone,lines=ln,sym=True,folds=15,w=.75)}'
    # gold trim: belt cord and hem stars
    s+='<rect x="-125" y="70" width="250" height="100" fill="url(#jm)"/>'
    defs='<linearGradient id="jm" gradientUnits="userSpaceOnUse" x1="0" y1="78" x2="0" y2="124"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>'
    dust=U([disc(rg.normal(0,34),rg.uniform(96,128),rg.uniform(.35,1.0)) for _ in range(70)]);s+=P(U([dust,mx(dust)]),TX('gold'))+P(U([star(0,112,5,8,.22),star(20,108,3,8,.22),star(-20,108,3,8,.22),star(38,114,2.2,8,.22),star(-38,114,2.2,8,.22)]),TX('gold'))
    json.dump(dict(defs=defs,art=s),open(name+'.json','w'))
joker('joker-colour',False);joker('joker-black',True)
