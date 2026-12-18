"""Evaluate held-out board images. Columns are zero-based pixel centers."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from scipy.io import loadmat

root = Path(__file__).resolve().parents[1]
code = loadmat(root/'data/Color_Code.mat')['Code'].ravel()
lookup = {tuple(t):i for i,t in enumerate(zip(code,code[1:],code[2:]),3)}
# Camera response prototypes for red, yellow, green, cyan, blue and magenta.
colors = np.array([[80,30,10],[85,145,8],[4,142,0],[0,140,115],[0,0,130],[80,8,130]],float)
colors /= np.linalg.norm(colors,axis=1)[:,None]

def decode(path, refined):
    im = np.asarray(Image.open(path),float)
    smooth = gaussian_filter(im,(1.5,1,0))
    out = np.full((48,149),np.nan)
    for row,y in enumerate(range(5,480,10)):
        d = np.linalg.norm(np.diff(smooth[y],axis=0),axis=1)
        p = find_peaks(d,distance=12,prominence=6)[0]
        if len(p)<4: continue
        x = p+0.5
        if refined:
            x += 0.5*(d[p-1]-d[p+1])/(d[p-1]-2*d[p]+d[p+1])
        mid = (p[1:]+p[:-1]+1)//2
        rgb = im[y,mid]
        if refined:
            rgb = np.median(im[y-2:y+3,mid[:,None]+np.arange(-3,4)],axis=(0,2))
        score = rgb@colors.T/np.maximum(np.linalg.norm(rgb,axis=1,keepdims=True),1)
        labels = score.argmax(1)+1
        if refined:
            labels[(np.ptp(np.sort(score)[:,-2:],axis=1)<.05) | (score.max(1)<.87)] = 0
        ids = np.array([lookup.get(tuple(t),0) for t in zip(labels,labels[1:],labels[2:])])
        for k,i in enumerate(ids):
            if 3<=i<=36 and (ids==i).sum()==1:
                if refined and not ((k and ids[k-1]==i-1) or (k+1<len(ids) and ids[k+1]==i+1)): continue
                out[row,i]=x[k+3]
    return out

def evaluate(refined):
    scans={int(p.stem):decode(p,refined) for p in (root/'image/标定').glob('*.bmp')}
    train=np.array([0,20,40,60,80])
    x=np.stack([scans[z] for z in train])
    # Normalized quadratic mapping per stripe and row.
    t=(train-40)/40
    design=np.column_stack([np.ones(5),t,t*t])
    valid=np.isfinite(x).all(0)&(np.diff(x,axis=0)>8).all(0)&(np.diff(x,axis=0)<32).all(0)
    samples=x[:,valid].T
    coeff=samples@np.linalg.pinv(design).T
    if refined:
        # Huber reweighting in pixel space.
        for _ in range(4):
            w=np.minimum(1,.5/np.maximum(abs(samples-coeff@design.T),1e-9))
            lhs=design.T@(w[:,:,None]*design)
            rhs=(w*samples)@design
            coeff=np.linalg.solve(lhs,rhs[:,:,None])[:,:,0]
    a,b,c=coeff.T
    errors={}
    for z,v in sorted(scans.items()):
        if z in train:continue
        delta=v[valid]-a
        pred=40+80*delta/(b+np.sqrt(np.maximum(0,b*b+4*c*delta)))
        err=np.full(v.shape,np.nan)
        err[valid]=pred-z
        errors[z]=err
    return errors

if __name__=='__main__':
    old,new=evaluate(False),evaluate(True)
    def stats(v):
        a=v[np.isfinite(v)]
        return len(a),np.round([np.mean(abs(a)),np.sqrt(np.mean(a*a)),np.percentile(abs(a),95),np.max(abs(a))],3)
    for z,v in new.items():print(z,stats(v))
    a,b=np.stack(list(old.values())),np.stack(list(new.values()))
    mask=np.isfinite(a+b)
    print('all',stats(a),stats(b),'paired',stats(a[mask]),stats(b[mask]))
