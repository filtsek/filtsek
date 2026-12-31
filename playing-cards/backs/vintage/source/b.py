from vin import *
# B: net of interlocking circles, heart medallion, leaf border
b=Back();a=11.25;t=20.25
b.add(U([fr(2.4,1.6),fr(17,1.6)]),0)
lf=U([leaf((s*.5,3.4),-PI/2+s*.95,6.6,2.3,-s*.9) for s in(-1,1)]+[leaf((0,3.8),-PI/2,8.4,2.3,0)])
b.add(suitband(10.2,5.6,lf,U([diamond(0,.6,1.1,3.2,.1)])),0)
b.add(corners(10.2,U([heart(0,0,0.01),rad(leaf((0,-.9),-PI/2,4.6,1.9,0),4,45),disc(0,0,1.1)])),1.1)
fx,fy=HX-t,HY-t
net=U([ring(a,1.05,i*a,j*a) for i in range(-9,10) for j in range(-13,14)]).intersection(field(t))
b.add(net,0)
b.add(U([diamond((i+.5)*a,(j+.5)*a,1.75,1.75,.35) for i in range(-8,8) for j in range(-12,12)]).intersection(field(t)),0)
b.cut(disc(0,0,31))
m=U([ring(29,1.7),ring(26.2,.9),rad(disc(0,-23.4,.95),36),ring(20.8,.9),rad(heart(0,-14.6,5.4,0),6),rad(U([leaf((0,-6.6),-PI/2,12.2,2.9,0)]),6,30),ring(5.2,1.1),diamond(0,0,2.5,2.5,.25)])
b.add(m,0);b.save('B-circle-net')
