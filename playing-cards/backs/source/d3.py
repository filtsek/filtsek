# PRAGUE MIDNIGHT: skyline of spires at both ends around an astronomical clock
from orn import *
b=Back(False);b.frame([(2.6,1.5),(5.2,.8)])
inn=rrect(HX-7.6,HY-7.6,1.2);Y0=HY-7.6
def tower(x,w,h,sp,style=0):
    y=Y0-h;g=[box(x-w/2,y,x+w/2,Y0+1)]
    if style==0: g+=[Polygon([(x-w/2-1,y),(x+w/2+1,y),(x,y-sp)]),box(x-.45,y-sp-7,x+.45,y-sp+2),disc(x,y-sp-3,1.3)]
    if style==1: # Tyn style: main spire with four small turrets
        g+=[Polygon([(x-w/2,y),(x+w/2,y),(x+1.2,y-sp),(x-1.2,y-sp)]),disc(x,y-sp-1.4,1.8),box(x-.45,y-sp-8,x+.45,y-sp)]
        for s in(-1,1):
            g+=[box(x+s*w/2-1.5,y-5,x+s*w/2+1.5,y+4),Polygon([(x+s*w/2-2,y-5),(x+s*w/2+2,y-5),(x+s*w/2,y-17)]),disc(x+s*w/2,y-17.4,.95),
                Polygon([(x+s*w*.25-1.1,y-sp*.42),(x+s*w*.25+1.1,y-sp*.42),(x+s*w*.27,y-sp*.42-9)])]
    if style==2: # onion dome
        g+=[Polygon(smooth([(x-w/2,y),(x-w*.62,y-w*.35),(x-w*.4,y-w*.8),(x-w*.1,y-w*1.15),(x,y-w*1.5),(x+w*.1,y-w*1.15),(x+w*.4,y-w*.8),(x+w*.62,y-w*.35),(x+w/2,y)])),box(x-.45,y-w*1.5-7,x+.45,y-w*1.3),disc(x,y-w*1.5-2.5,1.2)]
    return U(g)
def win(x,y,w=1.7,h=4.4): return U([box(x-w/2,y,x+w/2,y+h),disc(x,y,w/2)])
sky=U([tower(0,15,33,30,2),tower(24,14,38,31,1),tower(43,10,17,13,0),tower(58,12,30,21,0),tower(74,10,19,9,2),tower(88,9,27,19,0),box(-92,Y0-12,92,Y0+1)])
wins=[win(0,Y0-27,3,8),*[win(x,y) for x in(21.4,26.6) for y in(Y0-34,Y0-24)],win(24,Y0-45,1.8,3.4),win(43,Y0-16),*[win(x,Y0-25) for x in(55.6,60.4)],win(58,Y0-34,1.5,2.6),win(74,Y0-17),win(88,Y0-22),win(88,Y0-31,1.3,2.2)]
arch=lambda x:U([A.scale(disc(x,Y0-1.6,6.6),1,.95,origin=(x,Y0-1.6)).intersection(box(x-9,Y0-12,x+9,Y0-1.6))])
arches=U([arch(x) for x in(0,17,34,51,68,85)]);water=U([taper([(x-5,Y0-y),(x+5,Y0-y)],[.8,.8]) for x in(0,17,34,51,68,85) for y in(3.2,)])
rail=U([box(-95,Y0-12.6,95,Y0-11.7)])
hat=[]
for x,h,sp,w in((24,38,31,14),(58,30,21,12),(88,27,19,9)):
    for i in range(1,5):
        y=Y0-h-sp*.17*i;hat.append(box(x-w,y,x+w,y+.8))
roofs=U([tower(x,8.4,17+hh,6,9).union(Polygon([(x-5,Y0-17-hh),(x+5,Y0-17-hh),(x,Y0-24-hh)])) for x,hh in((11.5,0),(34,5),(50,1),(66,4),(81,1))])
rw=U([win(x+s,Y0-14.2-hh*.6,1.3,1.6) for x,hh in((11.5,0),(34,5),(50,1),(66,4),(81,1)) for s in(-1.9,1.9)])
sky=U([sky,roofs]);edge=U([outline(tower(x,w,h,sp,st).buffer(.01),.01) for x,w,h,sp,st in((24,14,38,31,1),)])
allw=U([U(wins),arches,rail,U(hat),rw,*[box(x-.4,Y0-30,x+.4,Y0-13) for x in(16.6,31.4)]])
sky=U([sky,mx(sky)]).difference(U([allw,mx(allw)])).union(U([water,mx(water)])).intersection(inn)
# dial
R=70
rim=[ring(R+16.5,1.8),ring(R+4,1.2)]
rim+=[rad(g,24) for g in[taper([(0,-(R+5.8)),(0,-(R+9))],[1.1,1.1],False)]]
sy=[];fn=[heart,lambda x,y,s,r=0:diamond(x,y,s*.72,s*.98,.1,r)]
for i in range(24):
    a=360*i/24;r0=R+10.2
    g=heart(0,-r0,3.9,0) if i%2==0 else diamond(0,-r0,2.7,4.1,.1)
    sy.append(A.rotate(g,a+7.5,origin=(0,0)))
rim+=sy
dial_out=disc(0,0,R+17.4)
# hidden clock face lines: two eccentric rings that cross and form an eye
e=26;r1=43
def ecc(sg):
    o=[ring(r1,1.6,0,sg*e),ring(r1-9,1.0,0,sg*e)]
    for i in range(36):
        a=2*PI*(i+.5)/36;p0=(math.sin(a)*(r1-7.4),sg*e-math.cos(a)*(r1-7.4));p1=(math.sin(a)*(r1-(2.2 if i%3 else 1)),sg*e-math.cos(a)*(r1-(2.2 if i%3 else 1)));o.append(taper([p0,p1],[1.0,1.0] if i%3 else [2.6,.9],False))
    return U(o)
zone=lambda sg:disc(0,sg*e,r1+.8).difference(disc(0,sg*e,r1-9.5))
ringA,ringB=ecc(-1),ecc(1)
# interlace: A over on right, B over on left  (180deg symmetric)
right=box(0,-200,200,200);left=box(-200,-200,0,200)
A_=ringA.difference(zone(1).buffer(1.2).intersection(left));B_=ringB.difference(zone(-1).buffer(1.2).intersection(right))
fan=[]
for i in range(96):
    a=2*PI*(i+.5)/96;fan.append(taper([(math.cos(a)*22,math.sin(a)*22),(math.cos(a)*(R+3),math.sin(a)*(R+3))],[.6,2.0],False))
fan=U(fan)
bandz=U([disc(0,-e,r1+.8),disc(0,e,r1+.8)])
sun=U([rad(leaf((0,-9.6),-PI/2,13,4.4,0),12),rad(leaf((0,-9.6),-PI/2,8.5,2.4,0),12,15),ring(8.6,1.3),diamond(0,0,4,6.2,.15)])
lens=disc(0,-e,r1-9.5).intersection(disc(0,e,r1-9.5))
cres=disc(0,-46,11.5).difference(disc(0,-50.2,10.2)).difference(disc(0,-46,0));cres=disc(0,-45,14).difference(disc(0,-50,12.2));stars=[rad(disc(0,-27.5,.75),36,5).intersection(box(-60,-60,60,60))][:0]+[A.translate(rad(disc(0,-30.4,.8),40,4.5),0,-e).difference(disc(0,e,r1+1.8)).difference(disc(0,0,24))]+[diamond(-22,-31,1.5,2.5,.55),diamond(22,-31,1.5,2.5,.55),diamond(-9,-31,1,1.7,.55),diamond(9,-31,1,1.7,.55)]+[diamond(0,-49,3.4,5.6,.55),diamond(-19,-44,1.9,3.2,.55),diamond(19,-44,1.9,3.2,.55)]
# night sky
rng=np.random.default_rng(4);pts=[]
sk2=U([sky,my(sky)]);occ=U([sk2,dial_out])
q=box(1.5,-Y0+2,HX-9.5,-1.5);cand=[]
for _ in range(9000):
    p=Point(rng.uniform(2,HX-9),rng.uniform(-Y0+2,-2));big=rng.random()<.18;r=(rng.uniform(3,4.4) if big else rng.uniform(.6,1.0))
    if occ.distance(p)>r+1.3 and all(p.distance(c)>r+s+1.5 for c,s in pts) and p.x>r+1 and p.x<HX-9-r: pts.append((p,r))
st=U([diamond(p.x,p.y,r*.75,r*1.15,.62) if r>2 else p.buffer(r) for p,r in pts])
b.add(s4(st),0)
b.cut(dial_out.buffer(2));b.add(U(rim),0);b.add(fan.difference(bandz.buffer(1.5)),0)
b.add(U([A_,B_]),0);b.add(sun.intersection(disc(0,0,30)),1.2);b.add(s2(cres,*stars),1)
b.add(sk2,2.0);b.frame([(2.6,1.5),(5.2,.8)])
b.save('3-prague-midnight')
