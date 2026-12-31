"""Takes the jester off its grey paper and colours it for each deck.
Run: python3 prepare.py picture.jpg     -> jester-<theme>-colour.png, jester-<theme>-black.png (next to this file)
The picture is art by @anairda.tattoo; keep it out of git."""
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as N
THEMES=dict(pink=dict(main='E8418F',light='F9BBD6',dark='1A1416',paper='FFFFFF'),beige=dict(main='8F6D36',light='D2BC93',dark='1A1410',paper='FFFFFF'))
CROP=(215,82,725,1126)      # only the figure: leaves out the frame and paper around it
K,OUT=4,2                   # work at 4x, save at 2x
WHITE=224                   # paper shade in the picture; everything lighter becomes pure white
rgb=lambda h:np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
ss=lambda x,p,q:(lambda t:t*t*(3-2*t))(np.clip((x-p)/(q-p),0,1))
a=np.asarray(Image.open(sys.argv[1]).convert('L').crop(CROP),float);h,w=a.shape
# smooth the paper grain in the light, flat areas only; lines and dark stippling are left alone
flat=N.gaussian_filter(N.median_filter(a,5),1.0);q=ss(flat,185,204)*(1-ss(np.abs(a-flat),9,17));b=a*(1-q)+flat*q
pale=((flat>203)&(flat<222)&(N.maximum_filter(np.abs(a-flat),3)<13)).astype(float);wide=N.gaussian_filter(flat*pale,4)/(N.gaussian_filter(pale,4)+1e-6);p=N.gaussian_filter(pale,.7);b=b*(1-p)+wide*p   # even out big pale areas
# the paper around the figure
lab,_=N.label(N.binary_erosion(flat>206,iterations=2,border_value=1));edge=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]);out=np.isin(lab,edge[edge>0])
out=N.binary_dilation(out,iterations=2);print('outside area %.0f%% of the crop'%(100*out.mean()))
b[out&(b>196)]=255
up=lambda x:np.asarray(Image.fromarray(x.astype('float32'),mode='F').resize((w*K,h*K),Image.BICUBIC),float)
s=up(b);s=s+.55*(s-N.gaussian_filter(s,K*.7))+.2*(s-N.gaussian_filter(s,K*2));s=np.clip((s-14)/(WHITE-14),0,1)*255
rim=np.clip(up(N.gaussian_filter(N.binary_dilation(out,iterations=2).astype(float),.6)),0,1)   # the outline itself stays black
C=((1-rim)*ss(up(N.median_filter(a,5)),26,62)*(1-ss(up(N.median_filter(b,5)),219,232)))[...,None]
def ramp(x,st): return np.stack([np.interp(x,[p for p,_ in st],[c[i] for _,c in st]) for i in range(3)],-1)
here=os.path.dirname(os.path.abspath(__file__))
# tone, colour mask and outside mask in one picture, for the deck editor
Image.fromarray(np.clip(np.stack([s,C[...,0]*255,np.clip(up(N.gaussian_filter(out.astype(float),.7)),0,1)*255],-1)+.5,0,255).astype('uint8')).resize((w*OUT,h*OUT),Image.LANCZOS).save(f'{here}/jester-map.png',optimize=True)
for n,t in THEMES.items():
    d,W,M,L=(rgb(t[k]) for k in ('dark','paper','main','light'))
    grey=ramp(s,[(0,d),(255,W)]);col=ramp(s,[(0,d),(30,d),(84,M),(180,(M+2*L)/3),(232,L*.75+W*.25),(255,W)])
    for k,g in (('colour',grey*(1-C)+col*C),('black',grey)):
        o=np.asarray(Image.fromarray(np.clip(g+.5,0,255).astype('uint8')).resize((w*OUT,h*OUT),Image.LANCZOS)).copy();o[o.min(2)>=247]=W
        Image.fromarray(o).save(f'{here}/jester-{n}-{k}.png',optimize=True)
