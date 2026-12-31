from vin import *
# G: all-over ogee tiles with hearts and diamonds, no medallion
b=Back();b.add(U([fr(2.4,1.6),beads(6.9),fr(9.8,1.6)]),0)
t=13.5;fx,fy=HX-t,HY-t;n,m=4,8  # half counts
ax,ay=fx/ (n+.0),fy/(m/1.0)
def og(ax,ay,w,sh=0):
    u=np.linspace(0,1,40);e=ax*(.5-.5*np.cos(PI*u)) if 0 else ax*(u-.115*np.sin(2*PI*u));P=np.c_[e,-ay*(1-u)]
    q=Polygon(np.r_[P,P[::-1]*[1,-1],P*[-1,-1],P[::-1]*[-1,1]]).buffer(0);return q
ax2,ay2=fx/4,fy/4;Q=og(ax2,ay2,1)
def tile(k): 
    o=[Q.buffer(-.75).difference(Q.buffer(-1.85)),Q.buffer(-3.3).difference(Q.buffer(-4.1))]
    if k: core=U([rad(heart(0,-7.2,4.7,0),4),disc(0,0,1.3),*[A.rotate(leaf((0,-3.4),-PI/2,8.4,1.9,0),45+90*q,origin=(0,0)) for q in range(4)]]);tips=[A.translate(diamond(0,0,1.7,3.4,.15),0,s*18.6) for s in(-1,1)]
    else: core=U([diamond(0,0,7.6,11.2,.12).difference(diamond(0,0,5.7,8.6,.12)),diamond(0,0,3.6,5.6,.12).difference(diamond(0,0,1.2,1.9,.1))]+[leaf((s*(8.6),0),0 if s>0 else PI,4.4,1.9,0) for s in(-1,1)]);tips=[A.translate(heart(0,0,2.7,0 if s<0 else 180),0,s*18.4) for s in(-1,1)]
    return U(o+[core]+tips)
o=[]
for i in range(-4,5):
    for j in range(-4,5):
        if (i+j)%2==0: o.append(A.translate(tile((i%2)==0),i*ax2,j*ay2))
b.add(U(o).intersection(field(t)),0);b.save('G-ogee-tiles')
