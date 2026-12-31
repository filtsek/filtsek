from vin import *
# E: two moons in a pointed oval over a carpet of diamonds
b=Back();a=9;t=27
b.add(U([fr(2.4,1.6),ticks(6.4,2.6),fr(9.2,1.0),fr(22.6,1.6)]),0)
b.add(suitband(16.6,6.4,U([club(0,0,4.0)]),U([diamond(0,0,1.7,3.4,.1)])),0);b.add(corners(16.6,U([ring(3.6,1.0),disc(0,0,1.3)])),1.2)
def cell(i,j): return U([diamond(0,0,a-1.2,a-1.2,0).difference(diamond(0,0,a-2.5,a-2.5,0)),rad(leaf((0,-1.0),-PI/2,4.6,1.6,0),4),rad(disc(0,-2.8,.62),4,45)]) 
b.add(lattice(t,a,cell,0),0)
r=133;V=disc(-r+66,0,r).intersection(disc(r-66,0,r))
V=A.scale(V,1,HY and (118/ (math.sqrt(r*r-(r-66)**2))),origin=(0,0))
b.cut(V.buffer(1.4))
b.add(U([outline(V,1.7),outline(V,.9,-3)]),0)
ed=V.buffer(-6.6).exterior;n=112;L=ed.length
bd=U([ed.interpolate(i/n,normalized=True).buffer(.95) for i in range(n)]);bd=s4(bd.intersection(box(-.0,-200,200,0)))
b.add(bd,0)
# moons
yc=38;R=33
hub=U([ring(26,1.5),ring(22.8,.9),rad(taper([(0,-9),(0,-21.2)],[.8,1.7],False),48),disc(0,0,7.4).difference(U([rad(heart(0,-3.5,2.3,0),4)]))])
b.add(hub.intersection(V.buffer(-10)) if 0 else hub,0)
for s in(-1,1):
    b.cut(disc(0,s*yc,R+2.2));b.add(U([ring(R,1.5,0,s*yc),disc(0,s*yc,R-2.4)]),0)
    ink=U([ring(27.2,.9),rad(disc(0,-24.4,.85),40),ring(21.6,.9),heart(0,.4,11.5,0).difference(heart(0,0,7.2,0)),heart(0,0,4.2,0),*[A.rotate(leaf((0,-15.6),-PI/2,5.0,1.7,0),q*15,origin=(0,0)) for q in range(24)]])
    ink=A.rotate(ink,0 if s>0 else 180,origin=(0,0));b.cut(A.translate(ink,0,s*yc))
tip=U([heart(0,-9,10,0).difference(heart(0,-9.3,6.6,0)),heart(0,-9.4,3.6,0),diamond(0,-25.5,1.8,4.2,.15),*[Point(sx*(11.5+4.2*k),-5+3.2*k).buffer(1.7-.35*k) for sx in(-1,1) for k in range(3)]])
b.add(s4(A.translate(tip,0,-78)).intersection(V.buffer(-7.8)),0)
b.save('E-two-moons')
