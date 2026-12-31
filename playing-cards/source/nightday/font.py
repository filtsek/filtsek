from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from orn import *
import json
class Font:
    def __init__(s,path): s.f=TTFont(path);s.c=s.f.getBestCmap();s.g=s.f.getGlyphSet();s.u=s.f['head'].unitsPerEm
    def glyph(s,ch,n=10):
        """outline of one letter as a shape, baseline y=0, y down, em=1"""
        p=DecomposingRecordingPen(s.g);s.g[s.c[ord(ch)]].draw(p);R=[];cur=[]
        for op,a in p.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur.append(a[0])
            elif op=='curveTo':
                p0=np.array(cur[-1],float);b,c_,e=map(np.array,a)
                for t in np.linspace(0,1,n+1)[1:]: cur.append(tuple((1-t)**3*p0+3*t*(1-t)**2*b+3*t*t*(1-t)*c_+t**3*e))
            elif op=='qCurveTo':
                pts=[np.array(q,float) for q in a];p0=np.array(cur[-1],float)
                for i in range(len(pts)-1):
                    c_=pts[i];e=pts[i+1] if i==len(pts)-2 else (pts[i]+pts[i+1])/2
                    for t in np.linspace(0,1,n+1)[1:]: cur.append(tuple((1-t)**2*p0+2*t*(1-t)*c_+t*t*e))
                    p0=e
            elif op in('closePath','endPath'):
                if len(cur)>2: R.append(cur)
        g=Polygon()
        for r in R: g=g.symmetric_difference(Polygon(r).buffer(0)) if len(R)<4 else g.symmetric_difference(Polygon(r).buffer(0))
        return A.scale(g,1/s.u,-1/s.u,origin=(0,0))
def fit(g,cx,top,h,wmax=None,sx=1):
    x0,y0,x1,y1=g.bounds;k=h/(y1-y0);kx=k*sx
    if wmax and (x1-x0)*kx>wmax: kx=wmax/(x1-x0)
    return A.translate(A.scale(A.translate(g,-(x0+x1)/2,-y0),kx,k,origin=(0,0)),cx,top)
