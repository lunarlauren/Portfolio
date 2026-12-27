import numpy as np, json
V=[];G={};g=None
for l in open('base.obj'):
    p=l.split()
    if not p: continue
    if p[0]=='v': V.append([float(x) for x in p[1:4]])
    elif p[0]=='g': g=p[1]
    elif p[0]=='f': G.setdefault(g,[]).append([int(q.split('/')[0])-1 for q in p[1:]])
V=np.array(V)
J=lambda n: V[sorted({i for f in G[n] for i in f})].mean(0)
print([n for n in G if n.startswith('joint-l') and ('hand' in n or 'finger' in n)])
W=J('joint-l-hand'); fj={k:[J(f'joint-l-finger-{k}-{i}') for i in (1,2,3,4)] for k in range(1,6)}
E=J('joint-l-elbow')
d=fj[3][0]-W; d/=np.linalg.norm(d)
x=fj[2][0]-fj[5][0]; x-=d*(x@d); x/=np.linalg.norm(x)
B=np.array([x,-d,np.cross(x,-d)])
L=(V-W)@B.T
fl={k:np.array([(p-W)@B.T for p in v]) for k,v in fj.items()}
s=.335/np.linalg.norm(fl[3][3]-0*W); L*=s; fl={k:v*s for k,v in fl.items()}
for k,v in fl.items(): print(k,v.round(3).tolist())
faces=[f for f in G['body'] if all(L[i][1]<.055 and np.linalg.norm(L[i])<.45 for i in f)]
# keep the connected piece at the wrist
idx=sorted({i for f in faces for i in f}); print('verts',len(idx),'faces',len(faces))
P=L[idx].copy(); m={i:k for k,i in enumerate(idx)}; F=[[m[i] for i in f] for f in faces]
# --- relaxed pose: assign each vertex to a finger bone, close the spread, add a soft curl
def seg(p,a,b):
    t=np.clip((p-a)@(b-a)/((b-a)@(b-a)),0,1); return np.linalg.norm(p-a-(b-a)*t),t
def rot(ax,a):
    ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
curl={2:(10,12,8),3:(14,16,10),4:(18,20,12),5:(22,22,14),1:(4,8,8)}
sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
ln_tot=lambda k:sum(np.linalg.norm(fl[k][i+1]-fl[k][i]) for i in range(3))
LEN={1:1.16,2:1.12,3:1.10,4:1.10,5:1.18};THK={1:.92,2:.96,3:.97,4:.97,5:.98};TAPER=.30;THUMB=.36   # THUMB: how far the thumb closes toward the fingers. Its first pose angle, negative, lifts it out of the palm
# sp_: where each finger points, in degrees from straight ahead (+ is toward the thumb). Keep them close: spread fingers read as a rake
def pose(cv,sp_):
    out=P.copy()
    for n,p in enumerate(P):
        best=min(((seg(p,v[i],v[i+1])[0],k,i) for k,v in fl.items() for i in range(3)))
        k=best[1]; v=fl[k]; dirn=v[1]-v[0]; ln=np.linalg.norm(dirn)
        along=(p-v[0])@dirn/ln
        if k!=1 and along<-.015 or k==1 and along<-.01: continue
        spread=np.arctan2(dirn[0],-dirn[1]); q=p.copy(); jp=v.copy()
        # her finger length and thickness: LEN and THK against the base hand; TAPER is how much a fingertip slims
        u=dirn/ln; w0=sm((along+.02)/.05); st,th=LEN[k],THK[k]
        al_=(p-v[0])@u; tip=np.clip(al_/ln_tot(k),0,1); th=th*(1-TAPER*tip**2)
        r=p-v[0]; al=r@u; q=v[0]+u*al*(1+(st-1)*(w0 if al>0 else 0))+(r-u*al)*(1+(th-1)*w0)
        jp=np.array([v[0]+(h-v[0])*st for h in v])
        for i in range(3):
            dv=jp[i+1]-jp[i]; w=sm(((q-jp[i])@dv/np.linalg.norm(dv)+.013)/.026)
            if w<=0: continue
            ax=np.array([1.,0,0]) if k!=1 else np.array([.75,.0,.3])
            full=rot(ax,np.radians(-cv[k][i])); fw=rot(ax,np.radians(-cv[k][i])*w)
            if i==0 and k!=1: full=full@rot(np.array([0,0,1.]),-(spread-np.radians(sp_[k]))); fw=fw@rot(np.array([0,0,1.]),-(spread-np.radians(sp_[k]))*w)
            if i==0 and k==1: full=full@rot(np.array([0,0,1.]),-THUMB); fw=fw@rot(np.array([0,0,1.]),-THUMB*w)
            q=jp[i]+fw@(q-jp[i]); jn=jp.copy()
            for h in range(i+1,4): jn[h]=jp[i]+full@(jp[h]-jp[i])
            jp=jn
        out[n]=q
    # slimmer, feminine: narrow the palm and fingers slightly, taper the wrist to meet the sleeve
    out[:,0]*=.90; out[:,2]*=.86
    t=sm((out[:,1]+.02)/.06); c=out[out[:,1]>.02].mean(0)
    out[:,0]=out[:,0]*(1-t)+(c[0]*0+(out[:,0]-c[0])*.80)*t; out[:,2]=out[:,2]*(1-t)+((out[:,2]-c[2])*.72)*t

    # the wrist: rounded, centred on the forearm and narrowing into it, so hand and arm read as one shape
    y=out[:,1].copy(); u=sm((y+.050)/.050); ys=np.linspace(-.06,.054,20)
    for ax,R in((0,[.041,.035,.0335,.024]),(2,[.032,.0275,.028,.020])):
        lo=np.array([out[abs(y-q)<.012,ax].min() for q in ys]); hi=np.array([out[abs(y-q)<.012,ax].max() for q in ys])
        mid=np.interp(y,ys,(lo+hi)/2); half=np.interp(y,ys,(hi-lo)/2); want=np.interp(y,[-.03,0,.025,.053],R)
        out[:,ax]+=u*((out[:,ax]-mid)*want/half-out[:,ax])
    return out
# two hands: at rest, fingers fall into a graceful fan (index long, little finger tucked), and a flat paddle for swimming
soft=pose({2:(6,16,10),3:(20,26,14),4:(28,32,18),5:(24,28,16),1:(-18,10,14)},{2:4,3:0,4:-1.5,5:-4})
flat=pose({2:(3,6,4),3:(5,7,5),4:(5,8,5),5:(3,8,6),1:(-20,6,8)},{2:2,3:0,4:-1,5:-2.5})
import base64
# where fingers lie side by side: 1 on the flank that faces a neighbour, 0 elsewhere. The skin shader turns it into one crisp line of shade between them
def gaps(q):
    n=np.zeros_like(q)
    for f in F:
        a=np.cross(q[f[2]]-q[f[0]],q[f[3]]-q[f[1]]); n[f]+=a
    n/=np.linalg.norm(n,axis=1)[:,None]+1e-12
    c=q.mean(0); n*=np.sign(((q-c)*n).sum()); o=np.zeros(len(q))
    for i,p in enumerate(P):
        k=min((seg(p,v[j],v[j+1])[0],k) for k,v in fl.items() for j in range(3))[1]; v=fl[k]; u=v[1]-v[0]; al=(p-v[0])@u/np.linalg.norm(u)
        if k==1: continue
        x=n[i,0]; x=max(x if k!=2 else 0,-x if k!=5 else 0); o[i]=sm((x-.35)/.5)*sm((al-.006)/.02)
    return o
e=lambda q:base64.b64encode((q*8e4).round().astype('<i2').tobytes()).decode()
open('hand.js','w').write('const HAND=["'+e(soft)+'","'+base64.b64encode(np.array(F,'<u2').tobytes()).decode()+'","'+e(flat)+'","'+base64.b64encode((gaps(flat)*255).round().astype('u1').tobytes()).decode()+'"];')
print(abs(soft).max(),abs(flat).max())
