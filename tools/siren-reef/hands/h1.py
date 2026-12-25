from headlib import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
F0=V+tgt('caucasian-female-young')
J=lambda n:F0[vid(G[n])].mean(0)
if __name__=='__main__':
  for n in ('joint-neck','joint-head','joint-l-eye','joint-r-eye','joint-mouth','joint-jaw'): print(n, J(n).round(3) if n in G else None)
for n in ('helper-l-eye','helper-l-eyelashes-1','helper-l-eyelashes-2'): 
    q=F0[vid(G[n])];print(n,len(q),len(G[n]),q.min(0).round(3),q.max(0).round(3))
yn=J('joint-neck')[1]
faces=[f for f in G['body'] if all(F0[i][1]>yn-.25 for i in f)]
print('faces',len(faces),'verts',len(vid(faces)), F0[vid(faces)].min(0).round(2),F0[vid(faces)].max(0).round(2))
for t in ('eye-left-closure','eye-right-closure','mouth-open'):
    d=tgt(t);n=np.nonzero(np.abs(d).sum(1))[0];print(t,len(n),V[n].min(0).round(2),V[n].max(0).round(2),'max',np.abs(d).max().round(3))
def draw(ax,P,fs,view,col='#8fd3ff',lw=.25):
    a={'front':(0,1,2),'side':(2,1,0),'q':None}[view]
    if view=='q':
        c,s=np.cos(.65),np.sin(.65); Q=P@np.array([[c,0,-s],[0,1,0],[s,0,c]]).T; a=(0,1,2)
    else: Q=P
    if view=='side': Q=P*np.array([1,1,1])
    d=Q[:,a[2]]; poly=[];sh=[];z=[]
    for f in fs:
        p=Q[f][:,[a[0],a[1]]]; q3=Q[f]; n=np.cross(q3[2]-q3[0],q3[3%len(f)]-q3[1]); n/=np.linalg.norm(n)+1e-9
        nn=n[a[2]]
        if nn<=0: continue
        poly.append(p);z.append(d[f].mean());sh.append(.35+.65*max(0,n@np.array([.35,.5,.79] if view!='side' else [.79,.5,.35])))
    o=np.argsort(z); import matplotlib.colors as mc; c=np.array(mc.to_rgb(col))
    ax.add_collection(PolyCollection([poly[i] for i in o],facecolors=[c*sh[i] for i in o],edgecolors='#102030',linewidths=lw)); ax.set_aspect('equal');ax.autoscale();ax.axis('off')
if __name__=='__main__':
    fig,ax=plt.subplots(1,3,figsize=(18,8))
    fs=faces+G['helper-l-eye']+G['helper-r-eye']
    for a,v in zip(ax,('front','q','side')): draw(a,F0,fs,v)
    plt.tight_layout();plt.savefig('h1.png',dpi=70)
