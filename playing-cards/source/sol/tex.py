# Watercolour textures made from layered noise. Mirrored four ways so card backs stay symmetrical.
import numpy as np
from PIL import Image,ImageFilter
W,H=816,1110
def noise(w,h,rng,octs=((3,1),(6,.6),(13,.35),(28,.2),(60,.12),(140,.08))):
    o=np.zeros((h,w))
    for f,a in octs:
        g=rng.random((int(f*h/w)+2,f+2)).astype('float32');o+=a*np.asarray(Image.fromarray(g).resize((w,h),Image.BICUBIC))
    o-=o.min();return o/o.max()
def ramp(t,stops):
    p=[s[0] for s in stops];c=np.array([[int(s[1][i:i+2],16) for i in(1,3,5)] for s in stops],float)
    return np.stack([np.interp(t,p,c[:,k]) for k in range(3)],-1)
def make(name,stops,seed,grain=.05,specks=0,speck='#ffffff',edges=.12):
    rng=np.random.default_rng(seed);w,h=W//2,H//2;n=noise(w,h,rng);m=noise(w,h,rng)
    e=np.abs((m*7)%1-.5)*2;t=n+edges*(e**6)+grain*(rng.random((h,w))-.5)*2   # pigment edges + paper grain
    im=ramp(np.clip(t,0,1),stops)
    if specks:
        lay=Image.new('L',(w*2,h*2));from PIL import ImageDraw;d=ImageDraw.Draw(lay)
        for _ in range(specks):
            x,y,r=rng.random()*w*2,rng.random()*h*2,.5+rng.exponential(.9);d.ellipse((x-r,y-r*rng.uniform(.5,1),x+r,y+r*.8),fill=int(rng.uniform(120,255)))
        a=np.asarray(lay.resize((w,h),Image.LANCZOS))[...,None]/255.;im=im*(1-a)+a*np.array([int(speck[i:i+2],16) for i in(1,3,5)])
    q=im.clip(0,255).astype('uint8');top=np.concatenate([q[:,::-1],q],1);full=np.concatenate([top[::-1],top],0)
    Image.fromarray(full).save(name+'.jpg',quality=84);
if __name__=='__main__':
    make('gold',[(0,'#7E4F12'),(.3,'#A56C1B'),(.55,'#BC8229'),(.8,'#D09A3F'),(1,'#E2B866')],3,specks=160,speck='#F3DFAE')
    make('suitgold',[(0,'#7A4A0E'),(.35,'#94600F'),(.6,'#A87018'),(.85,'#BA8127'),(1,'#CB953C')],3,specks=110,speck='#EBCB86')
    make('ink',[(0,'#0D0B0A'),(.5,'#191614'),(.8,'#2B2623'),(1,'#443D37')],5,specks=70,speck='#B9AFA2',edges=.08)
    make('robe',[(0,'#2E2A27'),(.35,'#57504A'),(.65,'#8A8076'),(1,'#BDB2A4')],8)
    make('bronze',[(0,'#4A2F10'),(.4,'#86601F'),(.7,'#B78A3C'),(1,'#E6C583')],11,grain=.12)
    make('night',[(0,'#080706'),(.55,'#12100E'),(.85,'#2A2014'),(1,'#4A3417')],14,specks=420,speck='#C99A4A',edges=.03)
