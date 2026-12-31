from vin import *
# F: grand medallion with a compass of suits, checkered ground
b=Back();a=5.625;t=31.5
b.add(U([fr(2.4,1.6),fr(26.4,1.0),fr(28.8,1.6)]),0)
tre=U([A.translate(club(0,0,4.3),0,.4)]);b.add(suitband(9.3,5.1,tre,A.translate(heart(0,0,1.7),0,2.4)),0);b.add(corners(9.3,rad(heart(0,-2.6,2.2,0),4,45)),1)
b.add(U([fr(14.8,1.0)]),0);b.add(wheels(20.6,11,4.4),0);b.add(corners(20.6,U([ring(3.7,1.0),diamond(0,0,2,2,.2)])),1)
b.add(lattice(t,a,lambda i,j:diamond(0,0,a-.7,a-.7,0).difference(diamond(0,0,1.6,1.6,0)),0),0)
R=60;b.cut(disc(0,0,R+4.8));b.add(U([ring(R+3.2,1.0),ring(R+.4,1.7),disc(0,0,R-2.6)]),0)
ink=U([ring(R-6,1.0),rad(U([A.translate(heart(0,0,3.1,0),0,-(R-11.6))]),18),rad(diamond(0,-(R-11.6),1.5,3.2,.1),18,10),ring(R-17,1.0),
 *[A.rotate(U([Polygon([(0,-41),(5.2,-10),(0,-6),(-5.2,-10)]).difference(Polygon([(0,-35),(0,-10),(-3.2,-11.5)]).union(Polygon([(0,-35),(0,-10),(3.2,-11.5)])).buffer(-.0) if 0 else Polygon([(0,-33),(2.6,-13),(-2.6,-13)]))]),q*90,origin=(0,0)) for q in range(4)],
 *[A.rotate(U([Polygon([(0,-33),(4.4,-12),(0,-7),(-4.4,-12)])]),q*90+45,origin=(0,0)) for q in range(4)],
 rad(leaf((0,-17),-PI/2,18,3.2,0),8,22.5),rad(disc(0,-38.4,1.2),8,22.5),disc(0,0,9.4).difference(U([rad(heart(0,-4.5,3.0,0),4),disc(0,0,.9)]))])
b.cut(ink)
g=[A.rotate(spade(0,-0,0.01),0)]
b.save('F-grand-medallion')
