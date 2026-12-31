from vin import *
# A: heart trellis, egg-and-diamond border
b=Back();a=15;t=24
b.add(U([fr(2.4,1.6),fr(5.4,.9),eggs(12.2),fr(18.2,.9),fr(20.6,1.6)]),0)
b.add(corners(12.2,U([ring(4.2,1.1),diamond(0,0,2.3,2.3,.3)])),1.2)
b.add(trellis(t,a,[(1.75,1.05)],0),0)
b.cut(lattice(t,a,lambda i,j:diamond(0,0,4.6,4.6,0)));b.add(lattice(t,a,lambda i,j:U([diamond(0,0,3.5,3.5,.0).difference(diamond(0,0,1.7,1.7,0))])),0)
def cell(i,j): return U([rad(heart(0,-5.6,3.9,0),4),diamond(0,0,1.7,1.7,.3),rad(disc(0,-3.9,.72),4,45)])
b.add(lattice(t,a,cell,1),0);b.save('A-heart-trellis')
