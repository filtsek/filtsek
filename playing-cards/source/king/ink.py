"""flat tones + soft shading + lines -> grainy dot-shaded print, coloured per deck"""
import numpy as np
from PIL import Image
from scipy import ndimage as N
TH={'pink-red':('E8418F','F9BBD6','1A1416'),'beige-red':('8F6D36','D2BC93','1A1410'),'black':('5F5B5D','CFCFCF','1A1416')}
rgb=lambda h:np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
f,s,l=(np.asarray(Image.open(k+'.png').convert('L'),np.float32) for k in 'FSL')
h,w=f.shape;rng=np.random.default_rng(7)
def grain(sig):   # evenly spread 0..1 noise, the same upside down
    n=N.gaussian_filter(rng.standard_normal((h,w)).astype('float32'),sig,mode='wrap');n=np.where((np.arange(h)[:,None]*w+np.arange(w))<h*w//2,n,n[::-1,::-1])
    n=n/n.std();from math import sqrt
    import numpy as _n;x=_n.sort(n[::7,::7].ravel());return _n.interp(n,x[::50],_n.linspace(0,1,len(x[::50])))
g=grain(1.35);k=1-s/255
dots=1/(1+np.exp(-(k*1.16-.09-g)/.06))                    # soft-edged ink dots, denser where the shade is deeper
dots*=np.clip((k-.015)/.07,0,1);t=f*(1-dots*.80)
mid=np.clip((205-f)/90,0,1)*np.clip(f/60,0,1);t=t+mid*(g-.5)*54     # texture inside the darker cloth
t=np.clip(t,0,255);ink=(1-l/255)[...,None]
def ramp(x,st): return np.stack([np.interp(x,[p for p,_ in st],[c[i] for _,c in st]) for i in range(3)],-1)
for n,(m,li,d) in TH.items():
    M,Li,d=map(rgb,(m,li,d));W=np.array([255.]*3)
    c=ramp(t,[(0,d),(24,d),(92,M),(190,(M+2*Li)/3 if n!='black' else Li*.92),(225,Li*.8+W*.2),(255,W)])
    o=c*(1-ink)+d*ink;Image.fromarray(np.clip(o+.5,0,255).astype('uint8')).resize((w*3//4,h*3//4),Image.LANCZOS).save(f'king-{n}.png')
