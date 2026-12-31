# Finds the empty background behind each court figure (and the joker's outline) and saves it as vector paths
import sys,json;sys.path.insert(0,'lib')
import cv2,numpy as np
S=6
BG=dict(js=[2,3],qs=[6,12],ks=[2,3],jh=[2,6],qh=[2,12],kh=[3,2,30],jc=[3,2],qc=[3,6,34],kc=[3,2],jd=[2,3],qd=[2,10],kd=[3,2])
def path(m):
    cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);o=[]
    for c in cs:
        if cv2.contourArea(c)<60: continue
        c=cv2.approxPolyDP(c,.8,True)[:,0]
        if len(c)<3: continue
        o.append('M'+'L'.join('%.2f %.2f'%((x+.5)/S,(y+.5)/S) for x,y in c)+'Z')
    return ''.join(o)
k3=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9));R={}
for n,ids in BG.items():
    im=cv2.imread(n+'.png');w=(im.min(2)>200).astype('uint8');k,lab,st,_=cv2.connectedComponentsWithStats(w,connectivity=4)
    sel=set(ids)
    for i in ids:
        d=cv2.distanceTransform((lab==i).astype('uint8'),cv2.DIST_L2,3);y,x=np.unravel_index(d.argmax(),d.shape);j=lab[1883-y,1349-x]
        if j<2: print(n,i,'no partner',j)
        else: sel.add(int(j))
    m=cv2.dilate(np.isin(lab,list(sel)).astype('uint8'),k3)
    ys,xs=np.where(lab!=1);hw=min(675-xs.min(),xs.max()-675)/S;hh=min(942-ys.min(),ys.max()-942)/S
    R[n]=dict(bg=path(m),hw=round(hw,2),hh=round(hh,2));print(n,sorted(sel),R[n]['hw'],R[n]['hh'],len(R[n]['bg']))
im=cv2.imread('joker-colour.png');w=(im.min(2)>200).astype('uint8');k,lab,st,_=cv2.connectedComponentsWithStats(w,connectivity=4)
sol=(lab!=1).astype('uint8');k,lb,st,_=cv2.connectedComponentsWithStats(sol,connectivity=8)
fig=(lb==1+st[1:,4].argmax()).astype('uint8');fig=cv2.dilate(fig,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
R['joker']=dict(fig=path(fig));json.dump(R,open('figures.json','w'))
