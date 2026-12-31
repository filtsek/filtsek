from art import *
# window in a gothic frame (top right quarter, mirrored)
q=[(0,-141)]+[tuple(p) for p in smooth([(0,-141),(9,-138),(17,-130),(27,-123.5),(36,-123)],False,12)][1:]+[tuple(p) for p in smooth([(36,-123),(46,-121.5),(55,-116),(62,-108),(71,-104.5),(79,-101),(84,-93),(86.5,-82)],False,12)][1:]+[(86.5,0)]
q=np.array(q);win=Polygon(np.r_[q,(q*[1,-1])[::-1][1:],(q*[-1,-1])[1:],(q*[-1,1])[::-1][1:-1]]).buffer(0)
S=[]
defs='''<clipPath id="win"><path d="%s"/></clipPath>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="150"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#FFFDF8"/><stop offset="1" stop-color="#F1E2C6"/></radialGradient>
<linearGradient id="mist" gradientUnits="userSpaceOnUse" x1="0" y1="92" x2="0" y2="140"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#FBF5E9" stop-opacity=".82"/></linearGradient>'''%d_(win)
S.append(P(win,'url(#glow)'))
# fine light rays
R=15;ry=[]
for i in range(120):
    a=2*PI*(i+.5)/120;f=(1,.72,.86,.6)[min(i%8,7-i%8)];ry.append(taper([(math.cos(a)*34,math.sin(a)*34),(math.cos(a)*(34+40*f),math.sin(a)*(34+40*f))],[.55,.25],False))
S.append(P(s4(U(ry).intersection(box(0,-200,200,0))),'#D9B26A'))
# clouds, quarter then mirrored
def cloud(cs):
    g=U([disc(*c) for c in cs]);ln=[]
    for x,y,r in cs:
        Q,_,u=path((x+r*.72,y+r*.05),-PI/2-.2,r*2.6,-3.6,.6,40);ln.append(taper(Q,.2+.55*np.sin(PI*u),False))
    return g,U(ln).intersection(g.buffer(-.8))
cl,ln=cloud([(88,-58,13),(74,-52,9.5),(83,-40,11),(66,-44,6.5),(90,-26,8),(60,-52,5)])
half=lambda g:U([g,mx(g)]);both=lambda g:s4(g)
S.append(P(both(cl).buffer(.45),'#C79A55')+P(both(cl),'#F6E9D2')+P(both(ln),'#D3AB6B'))
# stars
st=[(52,-13,6.2),(70,-14,3.0),(33,-31,3.4),(44,-62,2.4),(63,-29,4.0),(25,-50,2.2),(78,-8,2.0),(16,-62,2.6),(57,-68,3.2),(46,-41,2.2)]
S.append(P(both(U([star(x,y,r,8,.22,0) for x,y,r in st])),TX('gold')))
r2=np.random.default_rng(4);pts=[(r2.uniform(3,84),r2.uniform(-78,-3),r2.uniform(.35,.8)) for _ in range(70)];S.append(P(both(U([disc(*p) for p in pts if math.hypot(p[0],p[1])>30]).difference(cl)),TX('gold')))
# eclipse
C=corona(R,46,29,12,16,5.4);C=U([C.intersection(box(0,-200,200,0))]);C=s4(C)
hor=s4(U([spike(0,R*1.15,79,5.6)]).intersection(box(0,-9,200,0)))
C=U([C,hor]);tips=both(U([star(0,-(R*1.15+43),3.4,4,.2),star(74,0,3.0,4,.2)]))
sun=outlined(U([C]),TX('gold'),.5)+P(sun_detail(R),INK)+outlined(disc(0,0,R),INK,.7)+P(s4(U([star(0,0,5.4,8,.16),star(7.4,-6.6,1.2,4,.25),star(0,-10.6,1.1,4,.25),star(10.8,0,1.1,4,.25),disc(4.4,-8.6,.35),disc(9.4,-3.2,.35),disc(4.6,-4.2,.3)])),'#E9C983')
S.append(sun)
# pilgrims: lower half, right side then mirrored, centre last
def pair(s): return f'<g>{s}</g><g transform="scale(-1,1)">{s}</g>'
low=''
# far row, almost black, then the reaching ones
low+=pair(figure(Robe(25,64,92,0,.95,1,12),shade=.62,folds=5))
low+=pair(figure(Robe(66,68,92,0,.95,-1,13),shade=.62,folds=5))
low+=pair(figure(Robe(11.5,60,92,0,.9,-1,2),shade=.5,folds=5,arms=[dict(s=-.2,t=.22,to=(7.6,47.5),k=1.25,out=1,dark=True,sleeve=.36,drop=.4)]))
low+=pair(figure(Robe(79,73,92,.02,1.05,-1,3),shade=.28,folds=7,arms=[dict(s=-.7,t=.25,to=(63,51),k=1.45,out=-1,sleeve=.52,drop=.75)]))
low+=pair(figure(Robe(52,63,94,.03,1.12,-1,4),shade=.12,folds=8,arms=[dict(s=-.75,t=.25,to=(36.5,47),k=1.5,out=-1,dark=True,sleeve=.52,drop=.75)]))
low+=pair(figure(Robe(33,75,92,.02,1.12,-1,6),shade=0,folds=8,arms=[dict(s=-.75,t=.25,to=(20.5,53),k=1.5,out=-1,sleeve=.50,drop=.75)]))
low+=figure(Robe(0,82,92,0,1.2,0,9),shade=0,folds=11,sym=True)
low+='<path fill="url(#mist)" d="M-130 80H130V170H-130Z"/>'
S.append(f'<g>{low}</g><g transform="rotate(180)">{low}</g>')
inside=f'<g clip-path="url(#win)">{"".join(S)}</g>'
# frame
L=LineString(q)
fr=U([win.buffer(3.2,join_style=1).difference(win.buffer(-.2))]);groove=win.buffer(1.75).difference(win.buffer(1.2))
def sprig(p,a,L,dir,w=3.0,turn=1.1,th=(.18,.36,.54)):
    g,Q,t=curl(p,a,L,dir,turn,w,.9,1.6);o=[g]
    for f in th:
        j=int(f*69);o.append(leaf(Q[j],t[j]-dir*.7,L*.26*(1.2-f),L*.052,dir*.7))
    return U(o)
orn=U([sprig((86.5,-82),-PI*.42,40,-1),sprig((87.5,-86),PI*.42,30,-1,2.4),sprig((79,-101),-PI*.62,34,1,2.8),sprig((62,-108),-PI*.30,34,1,2.8),
 sprig((55,-116),PI*1.12,30,1,2.4),sprig((36,-123),-PI*.40,30,1,2.8),sprig((27,-123.5),-PI*.30,24,-1,2.2),sprig((1.5,-143),-.2,34,1,2.4),
 leaf((86.5,-80),-PI/2+.25,17,4,.3),leaf((36,-123),-PI/2+.5,11,3,.4),leaf((62,-107),-PI/4,13,3.4,-.2)])
mid=U([sprig((88.5,-3),-PI*.35,22,1,2.2),diamond(88.4,0,4.2,8.5,.2)])
fin=U([diamond(0,-145.5,3.4,6,.2)])
orn=both(U([orn,mid,fin])).intersection(box(-107,-152,107,152))
F=U([fr,orn]).buffer(-.12).buffer(.12)
frame=P(F.buffer(.75),INK)+P(F,TX('bronze'))+P(groove,'#2B1B08')+P(both(U([disc(88.4,0,1.6),disc(0,-145.5,1.3)])),INK)
bgst=both(U([star(x,y,r,8,.2) for x,y,r in((100,-140,3.2),(74,-132,2.4),(101,-118,1.8),(56,-141,1.7))]))
bg='<rect x="-130" y="-175" width="260" height="350" fill="%s"/>'%TX('night')
json.dump(dict(defs=defs,art=bg+P(bgst,TX('gold'))+'<g transform="scale(.965)">'+inside+frame+'</g>'),open('back.json','w'))
