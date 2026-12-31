from vin import *
# H: carpet of five borders around a small lattice
b=Back();b.add(U([fr(2.4,1.6),wheels(10,12.6,5.2),fr(16.2,1.0),ticks(19.6,3.0),fr(22.2,1.0)]),0)
b.add(corners(10,U([ring(4.6,1.1),diamond(0,0,2.6,2.6,.3)])),1.2)
b.add(suitband(28.6,6.3,heart(0,0,3.5),diamond(0,0,2.1,3.5,.1)),0);b.add(corners(28.6,diamond(0,0,3.4,3.4,.4)),1)
b.add(U([fr(33.8,1.0),beads(37.4,3.2,.9),fr(40,1.6)]),0)
a=45/5;t=99-9*6
def cell(i,j): return U([ring(4.9,1.0),diamond(0,0,2.5,2.5,.25)])
F=field(t)
b.add(lattice(t,a,cell,0),0)
b.add(lattice(t,a,lambda i,j:U([rad(leaf((0,-.6),-PI/2,4.6,1.8,0),4),]),1),0)
b.add(fr(t-2.2,1.0) if 0 else Polygon(),0)
b.save('H-carpet')
