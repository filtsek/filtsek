"""Cleans up the small jester picture and colours it for each deck.
Run: python3 prepare.py picture.png     -> jester-<theme>-colour.png, jester-<theme>-black.png (next to this file)"""
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as N
THEMES=dict(pink=dict(main='E8418F',light='F9BBD6',dark='1A1416',paper='FFFFFF'),beige=dict(main='8F6D36',light='D2BC93',dark='1A1410',paper='FFFFFF'))
rgb=lambda h:np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
K=6;OUT=4      # work at 6x, save at 4x
im=Image.open(sys.argv[1]).convert('RGBA');bg=Image.new('RGBA',im.size,'white');im=Image.alpha_composite(bg,im).convert('L').crop((112,162,368,706))
a=np.asarray(im,float);a[a>247]=255
big=np.asarray(Image.fromarray(a.astype('uint8')).resize((im.width*K,im.height*K),Image.LANCZOS),float)
s=N.gaussian_filter(big,K*.34);s=s+1.25*(s-N.gaussian_filter(s,K*.75))+.35*(s-N.gaussian_filter(s,K*2.2))      # sharpen the soft edges
s=np.clip((s-16)/(246-16),0,1)*255
# "tone" is the shade of the area around a point: thin lines and edges stay neutral, stripes and shading take the colour
m=N.median_filter(a,size=5);m=np.asarray(Image.fromarray(m.astype('uint8')).resize((im.width*K,im.height*K),Image.BICUBIC),float);m=N.gaussian_filter(m,K*.3)
ss=lambda x,p,q:(lambda t:t*t*(3-2*t))(np.clip((x-p)/(q-p),0,1))
C=(ss(m,22,60)*(1-ss(m,212,248)))[...,None]
here=os.path.dirname(os.path.abspath(__file__))
def ramp(x,stops): return np.stack([np.interp(x,[p for p,_ in stops],[c[i] for _,c in stops]) for i in range(3)],-1)
for n,t in THEMES.items():
    d,w,M,L=(rgb(t[k]) for k in ('dark','paper','main','light'))
    grey=ramp(s,[(0,d),(255,w)]);col=ramp(s,[(0,d),(28,d),(118,M),(205,L),(255,w)])
    for k,g in (('colour',grey*(1-C)+col*C),('black',grey)):
        o=np.asarray(Image.fromarray(np.clip(g+.5,0,255).astype('uint8')).resize((im.width*OUT,im.height*OUT),Image.LANCZOS)).copy()
        o[o.min(2)>=240]=w          # no faint specks: almost-white becomes pure paper
        Image.fromarray(o).save(f'{here}/jester-{n}-{k}.png',optimize=True)
