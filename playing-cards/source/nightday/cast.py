from courts import *
from view import render
CAST={}
def who(n,th,seed=1):
    def w(c): CAST[n]=(th,c,seed);return c
    return w
@who('KS',20)
class KS: # the Astronomer King: star crown, moon dial, sword
    def base(d):
        with head(d): hairfront(d,NAVY,36,22)
        mantle(d,NAVY,star=50);chest(d,L,MIST);lapel(d,BEIGE,'moons',SAND)
        with d.g('translate(0 -21)'):
            d.fill(disc(0,0,12),BEIGE,1.1);d.fill(disc(0,0,8.6),NAVY,.7)
            for i in range(24): a=2*PI*i/24;d.stroke([(math.cos(a)*9.4,math.sin(a)*9.4),(math.cos(a)*(11.2 if i%2 else 10.4),math.sin(a)*(11.2 if i%2 else 10.4))],.5,L,False)
            d.fill(crescent(-1,0,5,20),SAND,.4);d.fill(star4(3.6,-2.6,2.4),SAND,0)
        with head(d):
            facefront(d,False,1);beardfront(d,SAND,46)
            crown(d,0,-11.5,17,26,[(-1,.86),(-.52,.92),(0,1),(.52,.92),(1,.86)],BEIGE,NAVY,lambda x,y,u:d.fill(star4(x,y-1,4.2 if u==0 else 3.2,.3),SAND,.7),jewel=lambda x,y,i:d.fill(star4(x,y,2.1,.3) if i%2 else disc(x,y,.8),SAND,0))
    def sash(d): band(d,[(-100,-36.4),(0,0),(100,36.4)],15,BEIGE,'stars',NAVY,step=9)
    def over(d): arm_grip(d,NAVY,L,rod_sword);arm_chest(d,NAVY,L)
@who('QS',-24)
class QS: # the Moon Queen: crescent tiara, sceptre, a star on a thread
    def base(d):
        with head(d,True): veil(d,NAVY,L,hi=MIST);hair34(d,BEIGE,34,18)
        mantle(d,L,57,69,MIST,6,star=70);neck(d);chest(d,NAVY,L,20,24,pat='brocade',c2=BEIGE);
        lapel(d,SAND,'wave',NAVY,8,(20,27,29,26),7);collar_band(d,-62,19,8,BEIGE,'dots',NAVY)
        with head(d,True):
            face34(d,True)
            d.fill([(-13,-10),(0,-14.6),(13,-11.4),(13.4,-16),(0,-19.8),(-13.4,-15)],BEIGE,1.0,sm=False)
            for i in range(5): d.fill(disc(-9+i*4.6,-13.6-1.9*math.sin(PI*(i+.6)/5),1),NAVY,.3)
            d.fill(crescent(1,-28.5,10.5,-90,.42,.80),SAND,1.1);d.fill(star4(1,-31,5.2,.27),BEIGE,.8)
    def sash(d): band(d,[(-100,44.5),(0,0),(100,-44.5)],13,NAVY,'moons',SAND,step=9)
    def over(d):
        arm_grip(d,L,NAVY,rod_moon,'band',BEIGE)
        def it(d,r):
            with d.g(f'translate(19.5 -7.5) rotate({r})'): d.stroke([(0,0),(0,25)],.7,L,False);rayburst(d,0,32,5,10,16,BEIGE,.9);d.fill(star4(0,32,7.4,.32),SAND,.9)
        arm_chest(d,L,NAVY,h_pinch,'band',BEIGE,item=it,rot=-22,wr=(-47,-24))
@who('JS',24)
class JS: # the Lamplighter of the night streets
    def base(d):
        mantle(d,NAVY,58,69,MIST,6,star=26);neck(d);chest(d,BEIGE,L,16,22,pat='button',c2=NAVY);lapel(d,L,'chev',BEIGE,11,(17,27,29,25),6)
        for q in(-1,1): d.fill([(q*6,-74),(q*20,-70),(q*30,-52),(q*16,-54),(q*5,-64)],SAND,1.1);d.hatch([(q*20,-70),(q*30,-52)],[(-q*7,3),(-q*8,-1)],9,.9)
        with head(d):
            d.g('');faceprof(d,False);hairprof(d,BEIGE,17)
            g=d.fill([(-19,-12),(-21,-24),(-17,-33),(-5,-36),(8,-34),(14,-27),(13,-14.6),(0,-16.4)],NAVY,1.2,sm=True)
            with d.clip(g):
                for i in range(12): f=i/11;d.line([(-18+f*30,-13),(-19+f*32,-25),(-11+f*19,-35)],1.2,L,'in')
                d.line([(-14,-17),(-15,-26),(-9,-33)],.8,MIST);d.line([(-10,-17),(-11,-26),(-6,-33)],.7,MIST)
            band(d,[(-19.4,-10),(-10,-13),(0,-14.4),(10,-13.4),(15,-11.6)],6,BEIGE,'dots',NAVY,step=5);d.fill(crescent(6,-23,5,25),SAND,.9)
            d.fill([(9,-13.8),(16,-14),(23,-9.6),(15,-9.4),(9.6,-10.8)],L,1.0,sm=True)
    def sash(d): band(d,[(-100,-44.5),(0,0),(100,44.5)],13,SAND,'rope',L,step=5)
    def over(d): arm_grip(d,NAVY,NAVY,rod_lantern,'fur',SAND,r=6);arm_chest(d,NAVY,NAVY,h_flat,'fur',SAND)
@who('KC',-20)
class KC: # the Forest King: antlers and oak, an owl on his fist
    def base(d):
        with head(d): hair34(d,NAVY,36,21)
        mantle(d,L,61,72,MIST,7);chest(d,NAVY,L,pat='scales')
        for q in(-1,1): fern(d,[(q*20,-70),(q*31,-46),(q*36,-14),(q*30,14)],BEIGE,17,11,L)
        g=d.fill([(-26,-72),(-41,-62),(-40,-50),(-24,-46),(0,-34),(24,-46),(40,-50),(41,-62),(26,-72)],SAND,1.2,sm=True)
        with d.clip(g):
            for i in range(70): x,y=d.r.uniform(-40,40),d.r.uniform(-72,-34);d.line([(x,y),(x*1.02+1,y+3),(x*1.03,y+6.4)],1.0,L,'in')
        with head(d):
            for q in(-1,1): # antlers
                o=[taper(arr(p),np.linspace(a,b,len(arr(p)))) for p,a,b in (([(q*9,-15),(q*17,-22),(q*22,-31),(q*19,-41)],4.4,1.6),([(q*15,-20),(q*24,-22),(q*30,-28)],3.4,1.2),([(q*20.6,-29),(q*26,-32),(q*29,-38)],2.8,1.1),([(q*13,-19),(q*12.4,-26),(q*14,-31)],3.0,1.1))]
                g=U(o);d.fill(g,SAND,1.1)
                with d.clip(g): d.line([(q*10,-15),(q*18,-22),(q*22.6,-31),(q*20,-41)],.9);d.line([(q*17,-20),(q*24,-21.4),(q*30,-27)],.6)
            face34(d,False,1,.4);beard34(d,BEIGE,40,SAND)
            d.fill([(-13.6,-9),(0,-14),(13.8,-10.6),(14,-15),(0,-19),(-14,-14)],BEIGE,1.0,sm=False)
            for i in range(7): # oak leaves
                x=-12+i*4;y=-15.6-2.8*math.sin(PI*(i+.5)/7);l=arr([(0,2),(-2.6,0),(-1.8,-1.6),(-3.6,-3.4),(-1.8,-4.8),(-2.4,-7),(0,-9.4),(2.4,-7),(1.8,-4.8),(3.6,-3.4),(1.8,-1.6),(2.6,0)],5,True)
                with d.g(f'translate({x} {y}) rotate({(i-3)*13})'): d.fill(l,NAVY if i%2 else BEIGE,.8);d.line([(0,1),(0,-7)],.6,SAND if i%2 else L,'in',False)
    def sash(d): band(d,[(-100,36.3),(0,0),(100,-36.3)],14,BEIGE,'leaf',NAVY,step=7)
    def over(d):
        arm_chest(d,L,NAVY,h_flat,'fur',SAND)
        limb(d,(56,-46),(82,-8),22,20,L,(2,3),MIST);limb(d,(83,-6),(66,-34),20,14,NAVY,(2,1),MIST);cuff(d,(66,-34),-122,18,10,BEIGE,'flare',NAVY)
        with d.g(tf(66,-37,-28,1.08)): h_grip(d,None)
        owl(d,79,-79,1.12)
@who('QC',0)
class QC: # the Moth Queen: a cloak like moth wings
    def base(d):
        with head(d): 
            for q in(-1,1): d.ribbon([(q*4,-19),(q*11,-10),(q*11,6),(q*15,22),(q*13,44)],[(q*6,-22),(q*19,-14),(q*22,4),(q*24,22),(q*28,44)],6,SAND,L,.95,1.1)
        g=mantle(d,NAVY,60,72,MIST,8)
        with d.clip(g):
            for q in(-1,1):
                d.stroke([(q*66,-60),(q*60,-30),(q*66,20)],5,SAND);d.stroke([(q*66,-60),(q*60,-30),(q*66,20)],3.2,L)
        neck(d,7);chest(d,L,BEIGE,17,22,pat='brocade',c2=NAVY)
        for q in(-1,1): # feathered collar
            for r,(x0,y0,n,l) in enumerate(((20,-68,8,20),(17,-66,7,14))):
                for i in range(n):
                    a=math.radians(-18+i*15);p=(q*(x0+3*math.cos(a)),y0+5*math.sin(a)+i*1.2);d.fill(leaf(p,a if q>0 else PI-a,l,l*.17,0).buffer(.5),BEIGE if r==0 else SAND,.9);d.line([p,(p[0]+q*math.cos(a)*l*.7,p[1]+math.sin(a)*l*.7)],.6,L,'in',False)
        collar_band(d,-63,16,7,NAVY,'dots',SAND,5)
        with head(d):
            facefront(d,True)
            for q in(-1,1): d.ribbon([(0,-18.6),(q*6,-14),(q*10.6,-6),(q*11,4)],[(0,-20.6),(q*11,-17),(q*15,-6),(q*13.4,8)],4,SAND,L,.8,1.0)
            crown(d,0,-13.5,14.6,17,[(-1,.62),(-.5,.7),(0,1),(.5,.7),(1,.62)],BEIGE,NAVY,None,curve=1.6,jewel=lambda x,y,i:d.fill(crescent(x,y,1.5,-90) if i%2 else disc(x,y,.9),SAND,0))
            for q in(-1,1):
                P=resample(arr([(q*1.4,-28),(q*5,-36),(q*13,-40),(q*20,-37)]),40);d.stroke(P,1.5,L,False)
                for k in range(3,39,3): t=P[k]-P[k-2];t/=np.hypot(*t);n=np.array([-t[1],t[0]]);l=4*math.sin(PI*k/42);d.line([P[k],P[k]+n*l+t*1.4],1.0,L,'in',False);d.line([P[k],P[k]-n*l+t*1.4],1.0,L,'in',False)
            d.fill(crescent(0,-30,4.2,-90,.42,.78),SAND,.8)
    def sash(d): band(d,[(-100,0),(100,0)],15,BEIGE,'moons',NAVY,step=9)
    def over(d):
        arm_chest(d,NAVY,L,h_flat,'band',BEIGE,rot=-34,wr=(-44,-28))
        arm_out(d,NAVY,L,h_up,None,'band',BEIGE,rot=-48,wr=(61,-37));moth(d,69,-96,1.0,12)
@who('JC',-24)
class JC: # the Fern Seeker: the fern flower blooms for one midsummer midnight
    def base(d):
        with head(d,True): hair34(d,SAND,32,20)
        mantle(d,NAVY,57,69,MIST,6);neck(d);chest(d,SAND,L,16,22,pat='lines',c2=NAVY)
        for q in(-1,1): 
            c=[(q*8,-74),(q*24,-70),(q*50,-58),(q*46,-44),(q*24,-40),(q*8,-60)];g=d.fill(c,L,1.2,sm=True)
            with d.clip(g):
                for i in range(6): d.line([(q*(9+i*2),-72+i*2),(q*(24+i*3),-62+i*2.6),(q*(48-i*3),-50+i*2)],.8,MIST,'both')
        d.fill(disc(0,-60,4.6),BEIGE,1);club_=club(0,-60,3.2);d.fill(club_,L,0)
        with head(d,True):
            face34(d,False)
            widehat(d,NAVY,NAVY,lambda:feather(d,[(-9,-20),(-19,-31),(-31,-34),(-42,-28)],BEIGE,6.5),BEIGE);d.fill(club(6,-16.4,3.2),NAVY,.4)
    def sash(d): band(d,[(-100,44.5),(0,0),(100,-44.5)],12,L,'leaf',BEIGE,step=6)
    def over(d):
        arm_chest(d,NAVY,SAND,h_flat,'flare',BEIGE,hi=None)
        def it(d,r):
            with d.g(f'translate(19.5 -7.5) rotate({r})'):
                fern(d,[(-6,22),(2,2),(8,-22),(24,-44)],NAVY,15,15);fern(d,[(-6,22),(-4,0),(-9,-20),(-20,-32)],NAVY,12,11)
                d.line([(-5,24),(0,0),(0,-34)],2.2,L,'flat');starflower(d,1,-46,13)
        arm_out(d,NAVY,SAND,h_pinch,it,'flare',BEIGE,hi=None,rot=-30,wr=(60,-34))
@who('KH',-20)
class KH: # the Sun King
    def base(d):
        mantle(d,BEIGE,61,72,W,7)
        g=d.fill([(-24,-74),(-42,-66),(-58,-52),(-50,-39),(-28,-42),(0,-32),(28,-42),(50,-39),(58,-52),(42,-66),(24,-74)],W,1.2,sm=True)   # ermine
        with d.clip(g):
            for x,y in ((-49,-51),(-39,-58),(-37,-47),(-26,-53),(-15,-43),(49,-51),(39,-58),(37,-47),(26,-53),(15,-43),(-5,-50),(5,-39)): d.fill([(x,y-4),(x+2,y+1),(x+1.1,y+5),(x,y+3),(x-1.1,y+5),(x-2,y+1)],L,0);[d.fill(disc(x+a,y+b,.75),L,0) for a,b in ((0,-5.6),(-1.8,-4.4),(1.8,-4.4))]
            d.hatch([(-58,-50),(-50,-38),(-28,-41),(0,-31),(28,-41),(50,-38),(58,-50)],[(3,-5),(0,-6),(-3,-5)],54,.7)
        h=Polygon([(-27,-40),(-25,14),(25,14),(27,-40),(0,-28)]);d.fill(h,NAVY,1.1)
        with d.clip(h):
            for i in range(-6,7): d.line([(i*4,-38),(i*4,14)],.6,SAND,'both',False)
        jewel_heart(d,0,-16,10,NAVY,BEIGE);d.stroke([(-24,-72),(-33,-52),(-24,-31),(-8,-20)],2.6,L);d.stroke([(24,-72),(33,-52),(24,-31),(8,-20)],2.6,L);d.stroke([(-24,-72),(-33,-52),(-24,-31),(-8,-20)],1.2,BEIGE);d.stroke([(24,-72),(33,-52),(24,-31),(8,-20)],1.2,BEIGE)
        with head(d):
            for q in(-1,1): # curls
                d.ribbon([(q*8,-17),(q*12.6,-8),(q*12.4,4),(q*12,16)],[(q*9,-20),(q*19,-10),(q*20,4),(q*20,17)],5,BEIGE,L,1.0,1.1)
                for k,(x,y,r) in enumerate(((18,18,5),(20,9,4.6),(14,24,5),(20,0,4.2))): d.fill(disc(q*x,y,r),BEIGE,1.0);d.stroke([(q*x+math.cos(t)*r*(1-t/9)*.8*q,y+math.sin(t)*r*(1-t/9)*.8) for t in np.linspace(0,7,24)],.7,L,False)
            facefront(d,False,1,-.5)
            for k in range(13): # curled beard
                a=PI*k/12;x,y=math.cos(a)*11.6,9+math.sin(a)*12.4;r=4.2;d.fill(disc(x,y,r),SAND,1.0);d.stroke([(x+math.cos(t+a)*r*(1-t/9)*.8,y+math.sin(t+a)*r*(1-t/9)*.8) for t in np.linspace(0,7,22)],.65,L,False)
            for k in range(6): a=PI*(k+.5)/6;x,y=math.cos(a)*6.6,14.6+math.sin(a)*5.4;d.fill(disc(x,y,3.6),SAND,.9);d.stroke([(x+math.cos(t-a)*3.6*(1-t/9)*.8,y+math.sin(t-a)*3.6*(1-t/9)*.8) for t in np.linspace(0,7,20)],.6,L,False)
            for q in(-1,1): d.fill([(0,10.4),(q*4,10.2),(q*8.6,12.6),(q*13,11.4),(q*11,15.6),(q*6,16),(q*2,13.6)],SAND,.95,sm=True);d.line([(q*1.4,11.6),(q*6,13),(q*11.4,12.6)],.6);d.line([(q*2,12.6),(q*6,14.4),(q*10.4,14)],.5)
            d.line([(-3,15),(0,15.6),(3,15)],1.1)
            for i in range(15): # rays
                a=math.radians(-160+i*10);r1=38 if i%2 else 30;R=15.5;c=(0,-6);p=lambda t,rr:(c[0]+math.cos(a+t)*rr*1.12,c[1]+math.sin(a+t)*rr)
                if 1<=i<=13: d.fill([p(-.10,R),p(-.05,(R+r1)*.5),p(0,r1),p(.05,(R+r1)*.5),p(.10,R)],BEIGE if i%2 else SAND,.95);d.line([p(0,R),p(0,r1-3)],.6,L,'in',False)
            crown(d,0,-11.4,16.4,17,[(-1,.62),(-.66,.62),(-.33,.62),(0,.62),(.33,.62),(.66,.62),(1,.62)],BEIGE,NAVY,None,jewel=lambda x,y,i:d.fill(heart(x,y,2.3) if i%2==0 else disc(x,y,.9),SAND,0))
    def sash(d): band(d,[(-100,36.3),(0,0),(100,-36.3)],14,NAVY,'sun',SAND,step=10)
    def over(d): arm_grip(d,BEIGE,NAVY,rod_sun,'flare',W,NAVY,None);arm_chest(d,BEIGE,NAVY,h_flat,'flare',W,NAVY,None)
@who('QH',24)
class QH: # the Swallow Queen
    def base(d):
        with head(d): veil(d,NAVY,W,hi=MIST);hair34(d,BEIGE,34,18)
        mantle(d,SAND,57,69,W,6);neck(d);chest(d,BEIGE,L,20,24,pat='brocade',c2=W);lapel(d,NAVY,'heart',SAND,9,(20,28,30,26),8);ruff(d,-63,24,8)
        with head(d):
            face34(d,True)
            crown(d,.6,-12.6,14.8,21,[(-1,.8),(-.5,.86),(0,1),(.5,.86),(1,.8)],BEIGE,NAVY,lambda x,y,u:d.fill(heart(x,y-1.6,3.9 if u==0 else 3),W if u else SAND,.8),jewel=lambda x,y,i:d.fill(disc(x,y,1.1 if i%2 else .7),SAND,0),curve=1.8)
    def sash(d): band(d,[(-100,-44.5),(0,0),(100,44.5)],13,BEIGE,'heart',NAVY,step=8)
    def over(d):
        def it(d,r):
            with d.g(f'translate(19.5 -7.5) rotate({r})'):
                d.line([(-3,22),(0,0),(-1,-13)],1.8,L,'flat')
                for a,s in ((.5,1),(2.6,-1)): d.fill(leaf((0,-2),-a,11,2.4,.5*s).buffer(.3),NAVY,.8)
                for k in range(3): d.fill(disc(0,-19,8-k*2.2),(BEIGE,SAND,BEIGE)[k],.9);
                for k in range(5): a=2*PI*k/5-PI/2;d.stroke([(math.cos(a)*7.6,-19+math.sin(a)*7.6),(math.cos(a+.8)*4.6,-19+math.sin(a+.8)*4.6),(math.cos(a+1.3)*7.8,-19+math.sin(a+1.3)*7.8)],.8)
                d.stroke([(math.cos(t)*t*.42,-19+math.sin(t)*t*.42) for t in np.linspace(0,8,24)],.8,L,False)
        arm_chest(d,SAND,NAVY,h_pinch,'band',BEIGE,item=it,hi=None,rot=-26,wr=(-47,-24))
        arm_out(d,SAND,NAVY,h_up,None,'band',BEIGE,hi=None,rot=-34,wr=(58,-34));swallow(d,70,-76,.94,True,20)
@who('JH',-24)
class JH: # the Messenger with a sealed love letter
    def base(d):
        mantle(d,BEIGE,58,69,W,6);neck(d);chest(d,W,L,16,22,pat='button',c2=BEIGE);lapel(d,NAVY,'dots',SAND,10,(17,27,29,25),7);ruff(d,-65,25,8,W)
        with head(d,True):
            faceprof(d,False);hairprof(d,SAND,15)
            widehat(d,BEIGE,BEIGE,lambda:feather(d,[(-6,-20),(-16,-33),(-29,-37),(-42,-30),(-46,-20)],W,7.5),NAVY)
            d.fill(heart(5,-16.6,3.6),SAND,.6)
    def sash(d): band(d,[(-100,44.5),(0,0),(100,-44.5)],12,SAND,'rope',L,step=5)
    def over(d):
        arm_chest(d,BEIGE,NAVY,h_flat,'flare',W,NAVY,None)
        def it(d,r): 
            with d.g(f'translate(19.5 -7.5) rotate({r})'): letter(d,5,-17,14)
        arm_out(d,BEIGE,NAVY,h_pinch,it,'flare',W,NAVY,None,rot=-24,wr=(60,-34))
@who('KD',20)
class KD: # the Keeper of Hours
    def base(d):
        mantle(d,SAND,60,68,W,7);chest(d,NAVY,SAND,pat='check',c2=BEIGE);lapel(d,BEIGE,'dia',NAVY,12,(17,28,31,27),8)
        g=d.fill([(-22,-74),(-40,-64),(-34,-50),(-16,-46),(0,-42),(16,-46),(34,-50),(40,-64),(22,-74)],NAVY,1.2,sm=True)
        with d.clip(g):
            for i in range(11): f=-1+i/5;d.line([(f*16,-76),(f*27,-58),(f*32,-44)],1.0,MIST,'both')
        with head(d,True):
            faceprof(d,False,1);beardprof(d,SAND,37);hairprof(d,BEIGE,20)
            crown(d,-2,-11.6,15.6,27,[(-1,.84),(-.5,.9),(0,1),(.5,.9),(1,.84)],BEIGE,NAVY,lambda x,y,u:d.fill(diamond(x,y-1.4,3.4,4.4,0),SAND,.8),jewel=lambda x,y,i:d.fill(diamond(x,y,1.6,2.2,0),SAND,0))
    def sash(d): band(d,[(-100,-36.3),(0,0),(100,36.3)],14,NAVY,'dia',BEIGE,step=8)
    def over(d):
        arm_chest(d,SAND,BEIGE,h_flat,'band',NAVY,SAND,None)
        def it(d,r):
            with d.g(f'translate(15 -3) rotate({r})'): hourglass(d,1,-24,1.02)
        arm_out(d,SAND,BEIGE,h_cup,it,'band',NAVY,SAND,None,rot=-14,wr=(58,-38))
@who('QD',0)
class QD: # the Harvest Queen under a halo of wheat
    def base(d):
        with head(d):
            for i in range(13): ear(d,(0,-6),-168+i*13,13,5,BEIGE if i%2 else SAND,13)
            for q in(-1,1): d.ribbon([(q*4,-19),(q*11,-10),(q*11,8),(q*14,24),(q*12,40)],[(q*6,-22),(q*17,-14),(q*18,6),(q*21,24),(q*25,40)],7,NAVY,MIST,.8,1.1)
        mantle(d,BEIGE,58,71,W,6);neck(d,7);chest(d,NAVY,L,19,24,pat='check',c2=SAND);lapel(d,W,'dia',BEIGE,10,(18,27,30,26),7);collar_band(d,-63,17,8,BEIGE,'dia',NAVY,5)
        with head(d):
            facefront(d,True)
            for q in(-1,1): d.ribbon([(0,-18.6),(q*6,-14),(q*10.6,-6),(q*11,4)],[(0,-20.6),(q*11,-17),(q*15,-6),(q*13.4,8)],4,NAVY,MIST,.7,1.0)
            band(d,[(-15,-10),(-9,-15.6),(0,-17.6),(9,-15.6),(15,-10)],6.6,NAVY,'dia',SAND,step=5.4)
            for q in(-1,1): d.fill(diamond(q*13.6,12.6,2,3.4,0),BEIGE,.7)
    def sash(d): band(d,[(-100,0),(100,0)],15,W,'dia',NAVY,step=9)
    def over(d):
        arm_chest(d,BEIGE,SAND,h_flat,'flare',W,NAVY,None,rot=-34,wr=(-44,-28))
        def rod(d):
            for a,s in ((-104,30),(-76,30),(-97,38),(-83,38),(-90,45)): ear(d,(14,0),a,26,7,BEIGE if s!=38 else SAND,s)
            for k in range(-3,4): d.stroke([(14+k*.8,2),(14+k*2.6,38)],1.9,L,False);d.stroke([(14+k*.8,2),(14+k*2.6,38)],.8,BEIGE,False)
        arm_grip(d,BEIGE,SAND,rod,'flare',W,NAVY,None,wr=(84,-34),r=5)
@who('JD',-24)
class JD: # the Locksmith
    def base(d):
        with head(d): hair34(d,BEIGE,30,20)
        mantle(d,SAND,58,69,W,6);neck(d);chest(d,NAVY,SAND,16,22,pat='button',c2=BEIGE);lapel(d,BEIGE,'chev',NAVY,11,(17,27,29,25),6)
        for q in(-1,1): d.fill([(q*5,-75),(q*19,-71),(q*32,-54),(q*17,-52),(q*4,-63)],W,1.1);d.hatch([(q*19,-71),(q*32,-54)],[(-q*7,3),(-q*8,-1)],9,.9)
        d.fill(diamond(0,-61,4,5.4,0),BEIGE,1);d.fill(diamond(0,-61,1.8,2.6,0),NAVY,0)
        with head(d):
            face34(d,False,0,-.4)
            beret(d,NAVY,lambda:d.fill(diamond(9,-20,3,4.2,0),BEIGE,.9),lambda:feather(d,[(-12,-20),(-22,-28),(-27,-38),(-22,-47)],SAND,5.5),-5)
    def sash(d): band(d,[(-100,44.5),(0,0),(100,-44.5)],13,NAVY,'dia',BEIGE,step=7)
    def over(d):
        arm_grip(d,SAND,NAVY,rod_key,'band',BEIGE,NAVY,None)
        arm_chest(d,SAND,NAVY,h_flat,'band',BEIGE,NAVY,None)
def draw(n): th,c,s=CAST[n];return court(th,c.base,c.sash,c.over,s)
if __name__=='__main__':
    import sys
    ns=sys.argv[1:] or list(CAST);svg=[(draw(n),'-112.5 -157 225 314') for n in ns];render('v.png',svg,640 if len(ns)<=4 else 500,cols=min(len(ns),4))
