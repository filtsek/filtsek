# ECHO: hearts and a diamond send out ripples; colours flip where the shapes overlap
from orn import *
b=Back()
src=U([heart(0,-80,17,180),heart(0,80,17,0),diamond(0,0,17,27,.0)])
rings=[];step=5.2;k=0
f=src.buffer(-3.4)
W=[src.difference(src.buffer(-1.9)),src.buffer(-4.2).difference(src.buffer(-6)),src.buffer(-8.4)]
for i in range(1,30):
    w=2.9-1.5*min(1,i/13)*1.0
    W.append(src.buffer(i*step,32).difference(src.buffer(i*step-w,32)))
R=U(W);pan=rrect(HX-6.2,HY-6.2,2)
lobes=U([diamond(0,0,HX-6.2,HY-6.2,.0)])
flip=lobes
g=R.symmetric_difference(flip).intersection(pan)
b.W=g.buffer(0);b.add(outline(rrect(HX-2.6,HY-2.6,3),1.5),0)
b.save('5-echo')
