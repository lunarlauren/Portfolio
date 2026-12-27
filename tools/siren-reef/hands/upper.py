from yhead import *
import json,base64
sk=json.load(open('r_default.mhskel')); wt=json.load(open('r_default_weights.mhw'))['weights']; N=len(V)
jp=lambda k:F0[sk['joints'][k]].mean(0); hj=lambda b:jp(sk['bones'][b]['head'])
W={b:np.zeros(N) for b in wt}
for b in wt:
    for i,w in wt[b]: W[b][i]=w
tot=sum(W.values()); tot[tot==0]=1
def grp(f): return sum((W[b] for b in W if f(b)),np.zeros(N))/tot
arm=lambda b:any(k in b for k in('lowerarm','wrist','finger','metacarpal'))
gU={s:grp(lambda b:b.endswith(s) and 'upperarm' in b) for s in('.L','.R')}; gF={s:grp(lambda b:b.endswith(s) and arm(b)) for s in('.L','.R')}
gS={s:grp(lambda b:b=='shoulder01'+s) for s in('.L','.R')}; gC={s:grp(lambda b:b=='clavicle'+s) for s in('.L','.R')}
n1,n2,n3=(W[b]/tot for b in('neck01','neck02','neck03'))
body=grp(lambda b:b.startswith('spine') or b.startswith('breast') or b=='root' or 'pelvis' in b or 'leg' in b or 'foot' in b or 'toe' in b)
gH=np.clip(1-body-n1-n2-n3-sum(gU.values())-sum(gF.values())-sum(gS.values())-sum(gC.values()),0,1)
# ---- where each part goes, in Yunoire's proportions
Pc=PchipInterpolator
BUST=[.16,.040,.010,.835]   # evening out around her and up and down, height of the swell, where it sits
ty=Pc([-1,0,1.25,2.0,2.6,3.25,4.21,4.54,5.03,5.40,5.8],[-.05,.15,.385,.530,.665,.822,1.022,1.088,1.180,1.262,1.351])
kx=Pc([-1,1.25,2.0,2.6,3.25,4.0,4.5,4.9,5.25,5.8],[.150,.133,.132,.144,.157,.166,.166,.152,.142,.147])
z0=Pc([-1,1.25,2.0,2.6,3.25,4.25,4.8,5.25,5.8],[.50,.55,.60,.59,.52,.21,.10,.30,.36]); z1=Pc([-1,1.25,2.0,2.6,3.25,4.25,4.8,5.25,5.8],[.02,.022,.028,.032,.036,-.022,-.045,-.046,-.040]); kz=Pc([-1,1.25,2.0,2.6,3.25,4.25,4.8,5.25,5.8],[.14,.146,.128,.142,.166,.150,.148,.138,.140])
def torso(p):
    x,y,z=p.T; o=np.stack([x*kx(y),ty(y),z1(y)+(z-z0(y))*kz(y)],1)
    b=np.exp(-((np.abs(o[:,0])-.118)/.070)**2-((o[:,1]-.818)/.070)**2)*ss(.02,.09,o[:,2]); o[:,2]+=.030*b
    return o
Jt=np.array([.252,1.030,-.030]); D=np.array([.7660,-.6428,0]); Et=Jt+D*.540; Wt=Et+D*.470
def swing(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
Sj,Ej,Wj=hj('upperarm01.L'),hj('lowerarm01.L'),hj('wrist.L')
def limb(p,a,b,ta,tb,kr):
    u=(b-a)/np.linalg.norm(b-a); d=(tb-ta)/np.linalg.norm(tb-ta); R=swing(b-a,tb-ta); q=p-a; t=q@u; k=kr(t/np.linalg.norm(b-a)) if callable(kr) else kr
    rad=(q-np.outer(t,u))@R.T; return ta+np.outer(t*np.linalg.norm(tb-ta)/np.linalg.norm(b-a),d)+rad*np.reshape(k,(-1,1))
kU=lambda t:np.interp(t,[-.2,.1,.5,1,1.2],[.178,.182,.190,.196,.196]); kF=lambda t:np.interp(t,[-.2,0,.35,1,1.3],[.196,.196,.205,.232,.232])
def mapall(Q,H):
    """Q: source positions, H: the reshaped head for the same vertices"""
    T=torso(Q); out=np.zeros_like(Q); L=Q[:,0]>=0; M=Q*np.array([1,1,1.])
    sgn=np.where(L,1,-1)[:,None]*np.array([[1,0,0]])+np.array([[0,1,1]]); m=Q*sgn
    U=limb(m,Sj,Ej,Jt,Et,kU)*sgn; A=limb(m,Ej,Wj,Et,Wt,kF)*sgn
    wu=gU['.L']+gU['.R']; wf=gF['.L']+gF['.R']; wh=np.clip(gH+n3*.75+n2*.25,0,1)
    wu=wu+.35*(gS['.L']+gS['.R']); rest=np.clip(1-wu-wf-wh,0,1); s=wu+wf+wh+rest
    return (T*rest[:,None]+U*wu[:,None]+A*wf[:,None]+H*wh[:,None])/s[:,None]
inn=((np.abs(F0[:,0])<.30)&(F0[:,2]<1.16)&(F0[:,2]>.35)&(F0[:,1]>5.55)&(F0[:,1]<5.96))
LONE=[i for i in np.where(inn)[0] if not any(inn[j] for f in G['body'] if i in f for j in f if j!=i)]; inn[LONE]=False   # skin of the jaw, not mouth: pulled inward it left a dark nick there
sh=np.zeros_like(F0); sh[inn,2]=-.12; sh[inn,1]=.03
P0=F0-.30*(cL+cR)+.40*sm+sh
Q0=P0; P=mapall(P0,warp(P0)); PB=mapall(P0+1.31*(cL+cR),warp(P0+1.31*(cL+cR))); PS=mapall(P0+.34*mo-.30*sm,warp(P0+.34*mo-.30*sm))
PS=PS+PB-P; P=PB.copy()   # lids stay closed: the eyes are drawn on the smooth surface, like a cel
# smooth the chest and belly so the suit lies like cloth
nb=[set() for _ in range(N)]
for f in G['body']:
    for a_,b_ in zip(f,f[1:]+f[:1]): nb[a_].add(b_); nb[b_].add(a_)
wS=body*np.clip(np.exp(-((np.abs(P[:,0])-.12)/.06)**2-((P[:,1]-.815)/.055)**2)*(P[:,2]>.05)*1.3+np.exp(-(P[:,0]/.035)**2-((P[:,1]-.42)/.07)**2)*(P[:,2]>0)*1.6,0,1); S_=[i for i in range(N) if wS[i]>.02]
for _ in range(26):
    Q_=P.copy()
    for i in S_: Q_[i]=P[i]*(1-.6*wS[i])+.6*wS[i]*P[list(nb[i])].mean(0)
    PB+=Q_-P; PS+=Q_-P; P=Q_
# collarbones with a hollow above them, the notch between them, and the neck muscles that run down to it
def segd(p,a_,b_):
    a_,b_=np.array(a_),np.array(b_); t=np.clip((p-a_)@(b_-a_)/((b_-a_)@(b_-a_)),0,1); return np.linalg.norm(p-a_-np.outer(t,b_-a_),axis=1),t
xy=np.stack([np.abs(P[:,0]),P[:,1]],1); fr=ss(-.045,.0,P[:,2])*(1-np.clip(sum(gF.values()),0,1))*(P[:,1]<1.33)
d1,t1=segd(xy,(.030,1.070),(.215,1.098)); d2,t2=segd(xy,(.060,1.112),(.190,1.128)); d3,_=segd(xy,(.014,1.086),(.056,1.285)); d4=np.hypot(xy[:,0]/.8,xy[:,1]-1.082)
dz=.55*(.0115*np.exp(-(d1/.0125)**2)*(1-.35*t1)-.0100*np.exp(-(d2/.020)**2)+.0060*np.exp(-(d3/.012)**2)-.0080*np.exp(-(d4/.013)**2))*fr
for Q_ in (P,PB,PS): Q_[:,2]+=dz; Q_[:,1]+=.35*dz
# melt the human ear back into the side of the head
wE=ss(.118,.135,np.abs(P[:,0]))*ss(1.30,1.35,P[:,1])*ss(1.60,1.54,P[:,1])*ss(-.17,-.13,P[:,2])*ss(.05,.01,P[:,2])*(gH>.5); E_=[i for i in range(N) if wE[i]>.02 and nb[i]]
for _ in range(120):
    Q_=P.copy()
    for i in E_: Q_[i]=P[i]*(1-.8*wE[i])+.8*wE[i]*P[list(nb[i])].mean(0)
    PB+=Q_-P; PS+=Q_-P; P=Q_
# one calm surface across eyes, brow and temples, since the eyes are drawn on it
wY=ss(.008,.024,np.abs(P[:,0]))*ss(1.385,1.425,P[:,1])*ss(1.66,1.60,P[:,1])*ss(-.06,.0,P[:,2])*(gH>.5); Y_=[i for i in range(N) if wY[i]>.02 and nb[i]]
for _ in range(220):
    Q_=P.copy()
    for i in Y_: Q_[i]=P[i]*(1-.8*wY[i])+.8*wY[i]*P[list(nb[i])].mean(0)
    PB+=Q_-P; PS+=Q_-P; P=Q_
# then lay eyes, temples and the old ear area onto a true skull curve: full at the temples, never pinched
mid=[i for i in range(N) if abs(P[i,0])<.012 and P[i,1]>1.255 and gH[i]>.5]
yy=np.linspace(1.26,1.70,23); zf=np.array([max([P[i,2] for i in mid if abs(P[i,1]-q)<.02] or [np.nan]) for q in yy]); zb=np.array([min([P[i,2] for i in mid if abs(P[i,1]-q)<.02] or [np.nan]) for q in yy])
fill=lambda v:np.interp(yy,yy[np.isfinite(v)],v[np.isfinite(v)]); zf,zb=fill(zf),fill(zb)
flat_=np.interp(yy,[1.26,1.30,1.34,1.40,1.46,1.54,1.60,1.70],[.112,.126,.134,.139,.1385,.143,.138,.115]); zf=np.where(yy<1.56,np.minimum(zf,flat_),zf)
rx=PchipInterpolator([1.25,1.262,1.275,1.30,1.34,1.39,1.45,1.52,1.58,1.66,1.72],[.03,.042,.060,.088,.117,.138,.146,.146,.141,.122,.09])
Z0=-.035; w_=np.maximum(wY,wE)*1.0; w_=np.where(P[:,2]<.02,np.maximum(w_,ss(1.36,1.42,P[:,1])*ss(1.68,1.62,P[:,1])*(gH>.5)*ss(.07,.10,np.abs(P[:,0]))),w_)
w_=np.maximum(w_,ss(.42,.66,np.abs(P[:,0])/rx(np.clip(P[:,1],1.25,1.72)))*ss(1.262,1.280,P[:,1])*ss(1.46,1.42,P[:,1])*ss(-.03,.02,P[:,2])*(gH>.4))
th_=np.arctan2(np.abs(P[:,0]),P[:,2]-Z0); X_=rx(np.clip(P[:,1],1.25,1.72)); Zr=np.where(th_<np.pi/2,np.interp(P[:,1],yy,zf)-Z0,Z0-np.interp(P[:,1],yy,zb)); n_=2.25
R_=(np.abs(np.sin(th_)/X_)**n_+np.abs(np.cos(th_)/Zr)**n_)**(-1/n_)
# anything lying inside the skin (the lining of the mouth) stays where it is, a little further in
lining=np.zeros(N,bool); cand=[i for i in range(N) if gH[i]>.4 and 1.26<P[i,1]<1.43 and P[i,2]>-.03 and abs(P[i,0])<.13]
tr=np.array([[f[0],f[k],f[k+1]] for f in G['body'] for k in range(1,len(f)-1) if all(gH[q]>.4 and 1.24<P[q,1]<1.45 and P[q,2]>-.06 for q in f)])
A_,B_,C_=P[tr[:,0]],P[tr[:,1]],P[tr[:,2]]; e1,e2=B_-A_,C_-A_
for i in cand:
    d_=np.array([P[i,0],0,P[i,2]-Z0]); d_/=np.linalg.norm(d_); h_=np.cross(d_,e2); det=(e1*h_).sum(1); ok_=np.abs(det)>1e-12; iv=np.where(ok_,1/np.where(ok_,det,1),0); s_=P[i]-A_; u_=(s_*h_).sum(1)*iv; q_=np.cross(s_,e1); v_=q_@d_*iv; t2=(e2*q_).sum(1)*iv
    lining[i]=bool((ok_&(u_>=0)&(v_>=0)&(u_+v_<=1)&(t2>.006)).any())
lining[LONE]=False; print('lining',lining.sum(),'lone',[i for i in LONE if i<13380]); w_=w_*(~inn)*(~lining); shrink=lining
for Q_ in (P,PB,PS): Q_[shrink,2]-=.018; Q_[shrink,0]*=.86
T_=P.copy(); T_[:,0]=np.sign(P[:,0])*R_*np.sin(th_); T_[:,2]=Z0+R_*np.cos(th_)
dl=np.where(np.isfinite(T_),(T_-P)*w_[:,None],0); P=P+dl; PB+=dl; PS+=dl
# her profile, drawn as one line: smooth forehead, a dip at the bridge, a nose that runs in one straight line from the bridge to a small tip (Lauren's request: not bulbous, not Roman), lips behind the line from nose to chin,
# a soft hollow, a small chin and a jaw that climbs to the throat. Depth only (z), so the face drawn on from the front never moves.
zT=PchipInterpolator([1.262,1.272,1.280,1.290,1.300,1.311,1.320,1.328,1.337,1.346,1.353,1.362,1.372,1.381,1.389,1.397,1.405,1.414,1.426,1.440,1.455,1.468,1.485,1.510,1.540,1.570,1.600,1.640],
                     [.100, .128, .1380,.1470,.1510,.1520,.1570,.1612,.1585,.1655,.1668,.1655,.1660,.1700,.1800,.1940,.1965,.1925,.1882,.1832,.1779,.1722,.1680,.1710,.1700,.1620,.1470,.1110])
_m=sorted([i for i in set(vid(G['body'])) if abs(P[i,0])<.0005 and 1.27<P[i,1]<1.66 and P[i,2]>.105 and not lining[i] and i not in(540,537,520)],key=lambda i:P[i,1])
_my=np.array([P[i,1] for i in _m]); _k=np.r_[True,np.diff(_my)>1e-4]; zM=PchipInterpolator(_my[_k],np.array([P[i,2] for i in _m])[_k])
_w=PchipInterpolator([1.27,1.30,1.335,1.36,1.385,1.41,1.44,1.47,1.50],[.036,.038,.036,.028,.019,.017,.015,.018,.030])
x_,y_,z_=P.T; yc=np.clip(y_,1.2725,1.64); dz=(zT(yc)-zM(yc))*np.exp(-(x_/_w(np.clip(y_,1.27,1.50)))**2)*ss(.06,.115,z_)*ss(1.262,1.274,y_)*ss(1.55,1.49,y_)*(gH>.4)
# the forehead is one rounded surface from brow to hairline, without the ledge the smoothing above leaves
ff=ss(1.469,1.518,y_)*ss(1.66,1.60,y_)*ss(.03,.08,z_)*(gH>.5)*ss(.135,.110,np.abs(x_)); zF=Z0+(zT(np.clip(y_,1.262,1.64))-Z0)*np.clip(1-(np.abs(x_)/rx(np.clip(y_,1.25,1.72)))**2.25,0,1)**(1/2.25)
dz=dz*(1-ff)+(zF-z_)*ff; dy=.013*ss(.140,.075,z_)*ss(.022,.055,z_)*ss(1.310,1.285,y_)*ss(1.245,1.262,y_)*ss(.110,.060,np.abs(x_))*(gH+n3>.4)
for Q_ in (P,PB,PS): Q_[:,2]+=np.nan_to_num(dz); Q_[:,1]+=np.nan_to_num(dy)
# the closed lids fold in on themselves; lay every layer of the eye area on one smooth curve, so nothing breaks the drawn iris
for sd in(1,-1):
    X=P[:,0]*sd; zo=(gH>.5)&(P[:,2]>.02); rg=zo&(((X-.072)/.074)**2+((P[:,1]-1.462)/.056)**2>1)&(((X-.072)/.105)**2+((P[:,1]-1.462)/.085)**2<1)&(X>.004)
    A_=lambda x,y:np.stack([np.ones_like(x),x,y,x*x,x*y,y*y,x**3,x*x*y,x*y*y,y**3],1); c0=np.linalg.lstsq(A_(X[rg]*10,(P[rg,1]-1.462)*10),P[rg,2],rcond=None)[0]
    d_=np.sqrt(((X-.072)/.074)**2+((P[:,1]-1.462)/.056)**2); we=zo*ss(1.12,.80,d_); dl=(A_(X*10,(P[:,1]-1.462)*10)@c0-P[:,2])*we; print('eye',rg.sum(),round(float(abs(dl).max()),4))
    for Q_ in(P,PB,PS): Q_[:,2]+=dl
# soften the small steps between nose, lips and cheek, which showed as nicks at three-quarter view
wl=(gH>.5)*(P[:,2]>.06)*(~lining)*(~inn)*ss(1.312,1.330,P[:,1])*ss(1.402,1.384,P[:,1])*ss(.075,.050,np.abs(P[:,0])); L_i=[i for i in range(N) if wl[i]>.02 and nb[i]]
for _ in range(10):
    Q_=P.copy()
    for i in L_i:
        nn=[k for k in nb[i] if not lining[k] and not inn[k]]
        if len(nn)>2: Q_[i,2]=P[i,2]*(1-.6*wl[i])+.6*wl[i]*P[nn,2].mean()
    dl=np.nan_to_num(Q_-P); P=P+dl; PB+=dl; PS+=dl
# lips, chin and the underside of the nose: the smoothing above melts them into one slope, which read as a beak from the side. zL lists the
# depth of the midline once more, from chin to nose tip; what is missing is added along the whole mouth, so lips, seam and lining move together.
zL=PchipInterpolator([1.262,1.274,1.279,1.284,1.292,1.300,1.308,1.3133,1.3175,1.320,1.3242,1.3277,1.3307,1.3336,1.3357,1.3388,1.3417,1.344,1.3477,1.3516,1.355,1.360,1.3666,1.372,1.377,1.382,1.387,1.394,1.3994,1.404,1.4106,1.418,1.4283],
                     [.114, .1300,.1375,.1430,.1488,.1518,.1536,.1550, .1590, .1632,.1668, .1682, .1682, .1668, .1645,.1678, .1710, .1727,.1732, .1718, .1696,.1672,.1655, .1648,.1655,.1680,.1770,.1920,.1966, .1966,.1942, .1913,.1873])
_n=[i for i in _m if P[i,1]>1.2745 and P[i,1]<1.4284]; _n.sort(key=lambda i:P[i,1]); _ny=P[_n,1]; _nd=zL(_ny)-P[_n,2]
_wL=PchipInterpolator([1.27,1.30,1.315,1.335,1.355,1.375,1.39,1.41,1.43],[.036,.034,.029,.027,.026,.022,.017,.016,.016])
x_,y_,z_=P.T; yc=np.clip(np.nan_to_num(y_),1.27,1.43); dz=np.nan_to_num(np.interp(yc,_ny,_nd,left=0,right=0)*np.exp(-(x_/_wL(yc))**2)*ss(.07,.11,z_)*(gH>.4))
for Q_ in (P,PB,PS): Q_[:,2]+=dz
# Her nose is one plain, clean form: a ridge (depth zL on the midline) that falls to the cheek on either side. The scan's nostrils and the folds beside them
# are laid flat onto it: they tore the drawn shadow into splinters. NW: half its width at each height; cheek: the surface it stands on.
_c=(gH>.5)&(~lining)&(~inn)&(np.abs(P[:,0])>.031)&(np.abs(P[:,0])<.075)&(P[:,1]>1.365)&(P[:,1]<1.455)&(P[:,2]>.08); _f=lambda x,y:np.stack([np.ones_like(x),x*x*100,(y-1.41)*10,x*x*(y-1.41)*1000,(y-1.41)**2*100,x**4*1e4],1)
_cc=np.linalg.lstsq(_f(P[_c,0],P[_c,1]),P[_c,2],rcond=None)[0]; cheek=lambda x,y:_f(x,y)@_cc
NW=PchipInterpolator([1.355,1.378,1.390,1.402,1.415,1.430,1.445,1.460],[.036,.031,.0275,.0255,.0225,.0200,.0185,.018])
x_,y_,z_=np.nan_to_num(P).T; yc=np.clip(y_,1.355,1.4283); hN=np.clip(1-(x_/NW(np.clip(y_,1.355,1.46)))**2,0,1)**1.6
zN=cheek(x_,yc)+(zL(yc)-cheek(0*x_,yc))*hN+cheek(0*x_,y_)-cheek(0*x_,yc); lw=.007*ss(.006,.014,np.abs(x_)); wN=ss(1.364-lw,1.374-lw,y_)*ss(1.436,1.420,y_)*ss(.046,.034,np.abs(x_))*((gH>.5)&(~inn)&(z_>.135)); dz=np.nan_to_num((zN-z_)*wN)
print('nose',(wN>0).sum(),'cheek',cheek(np.array([0,.03]),np.array([1.39,1.39])).round(4),'moved',round(float(abs(dz).max()),4))
for Q_ in (P,PB,PS): Q_[:,2]+=dz
# The planes of her face. The skull curve above is one even egg, so seen from the three-quarter her cheek ran from temple to chin in a straight line. FORM lists
# what a face has there: [height, angle from straight ahead in degrees, how far out (+) or in (-), spread in height, spread in angle]. All of it moves straight out from the
# axis of her head, so everything drawn on the front stays where it is. Spreads are wide on purpose: narrower than .016 or 14 degrees and the eyes, drawn on this surface, bend.
# It comes after the nose, which is laid on the plain cheek. Never mask it with a step (tried: the inner corner of the eye was nicked).
FORM=[[1.512,40,.0070,.020,24],   # brow ridge
      [1.468,50,-.0070,.029,22],  # the eye sits in a shallow socket
      [1.415,56,.0150,.030,22],   # cheekbone
      [1.350,58,.0225,.036,28],   # full, soft cheeks below it (a hollow here made her gaunt)
      [1.292,46,.0190,.032,30],   # and a soft, rounded jaw
      [1.476,0,-.0050,.020,30],   # the dip between forehead and nose, in profile
      [1.530,0,.0060,.032,26]]    # and the round of the forehead above it
_a=np.degrees(np.arctan2(np.abs(P[:,0]),P[:,2]-Z0)); _on=(gH>.5)*(~lining)*(~inn)*ss(1.258,1.276,P[:,1])*ss(1.56,1.53,P[:,1])*ss(100,84,_a)
_o=np.nan_to_num(_on*sum(h*np.exp(-((P[:,1]-y0)/sy)**2-((_a-a0)/sa)**2) for y0,a0,h,sy,sa in FORM)); _r=np.maximum(np.hypot(P[:,0],P[:,2]-Z0),1e-4)
dl=np.nan_to_num(np.stack([P[:,0]/_r*_o,0*_o,(P[:,2]-Z0)/_r*_o],1)); P=P+dl; PB=PB+dl; PS=PS+dl
# One even surface from nose and mouth to the ear. The scan's folds beside the nose, and the coarse corners of its mesh at cheekbone and jaw, stood out as
# knobs on the outline of the far cheek and frayed the edge of the shade. Cheek and jaw are read as a distance from the axis of her head over angle and height,
# evened out (EVEN: how far, in degrees and in height), and laid back. Nose and mouth lie inside 10 degrees and are not touched.
from scipy.interpolate import griddata,RegularGridInterpolator
from scipy.ndimage import gaussian_filter
EVEN=[9,.015]
_a=np.nan_to_num(np.degrees(np.arctan2(np.abs(P[:,0]),P[:,2]-Z0))); _r=np.nan_to_num(np.hypot(P[:,0],P[:,2]-Z0)); _us=np.zeros(N,bool); _us[vid(G['body'])]=True
_q=_us&(gH>.5)&(~lining)&(~inn)&(P[:,1]>1.262)&(P[:,1]<1.60)&(_a<125); _ga,_gy=np.meshgrid(np.linspace(0,120,121),np.linspace(1.27,1.58,156),indexing='ij')
_src=np.stack([_a[_q]/400,P[_q,1]],1); _R=griddata(_src,_r[_q],(_ga/400,_gy),'linear'); _R=np.where(np.isfinite(_R),_R,griddata(_src,_r[_q],(_ga/400,_gy),'nearest'))
_R=gaussian_filter(_R,(EVEN[0],EVEN[1]/.002),mode=('mirror','nearest'))
_t=RegularGridInterpolator((_ga[:,0],_gy[0]),_R,bounds_error=False,fill_value=None)(np.stack([np.clip(_a,0,120),np.clip(np.nan_to_num(P[:,1]),1.27,1.58)],1))
_w=_q*ss(10,18,_a)*ss(112,88,_a)*ss(1.274,1.300,P[:,1])*ss(1.53,1.47,P[:,1]); _o=np.nan_to_num((_t-_r)*_w); print('cheek evened',round(float(np.abs(_o).max()),4))
dl=np.nan_to_num(np.stack([P[:,0]/np.maximum(_r,1e-4)*_o,0*_o,(P[:,2]-Z0)/np.maximum(_r,1e-4)*_o],1)); P=P+dl; PB=PB+dl; PS=PS+dl
# her chin was a narrow knob that stood away from the jaw, which pinched her face at the three-quarter: fill the corner between the two. It comes after the
# evening out, which would spread so narrow a form away. CHIN: height, angle, how far out, spread in height, spread in angle
CHIN=[1.298,20,.0100,.022,11]
_o=np.nan_to_num((gH>.5)*(~lining)*(~inn)*ss(1.258,1.276,P[:,1])*CHIN[2]*np.exp(-((P[:,1]-CHIN[0])/CHIN[3])**2-((_a-CHIN[1])/CHIN[4])**2)); _r=np.maximum(np.nan_to_num(np.hypot(P[:,0],P[:,2]-Z0)),1e-4)
dl=np.nan_to_num(np.stack([P[:,0]/_r*_o,0*_o,(P[:,2]-Z0)/_r*_o],1)); P=P+dl; PB=PB+dl; PS=PS+dl
# From cheek over the corner of the mouth to the chin in one round curve. Lips, chin and CHIN each end by themselves, which left a nick at the corner of the mouth
# and a square chin on the outline of the far cheek at the three-quarter. Same reading as above, on this patch alone: evened out (ROUND: degrees, height), and laid
# back beside the midline, so her profile stays. Lips, seam and lining get the same push at the same place. MELT: from which angle on.
# FULL gives back what the evening out takes from the rounding of the chin (height, angle, how far out, spreads); without it the cheek runs to the chin in a straight line
ROUND=[7,.013]; MELT=[5,15]; FULL=[1.294,21,.0065,.018,13]
_a=np.nan_to_num(np.degrees(np.arctan2(np.abs(P[:,0]),P[:,2]-Z0))); _r=np.nan_to_num(np.hypot(P[:,0],P[:,2]-Z0)); _y=np.nan_to_num(P[:,1])
_q=np.where(_us&(gH>.4)&(~lining)&(~inn)&(_y>1.255)&(_y<1.44)&(_a<75)&(P[:,2]>-.03))[0]
_q=np.array([i for i in _q if not ((np.abs(_a[_q]-_a[i])<2.5)&(np.abs(_y[_q]-_y[i])<.004)&(_r[_q]>_r[i]+.004)).any()])   # the outer skin only, not the rim turned in between the lips
_ga,_gy=np.meshgrid(np.linspace(0,70,71),np.linspace(1.262,1.43,85),indexing='ij'); _src=np.stack([_a[_q]/400,_y[_q]],1)
_R=griddata(_src,_r[_q],(_ga/400,_gy),'linear'); _R=np.where(np.isfinite(_R),_R,griddata(_src,_r[_q],(_ga/400,_gy),'nearest'))
_D=gaussian_filter(_R,(ROUND[0],ROUND[1]/.002),mode=('mirror','nearest'))-_R+FULL[2]*np.exp(-((_gy-FULL[0])/FULL[3])**2-((_ga-FULL[1])/FULL[4])**2)
_o=RegularGridInterpolator((_ga[:,0],_gy[0]),_D,bounds_error=False,fill_value=None)(np.stack([np.clip(_a,0,70),np.clip(_y,1.262,1.43)],1))
_o=np.nan_to_num(_o*(gH>.4)*(P[:,2]>-.03)*ss(MELT[0],MELT[1],_a)*ss(62,44,_a)*ss(1.270,1.288,_y)*ss(1.392,1.366,_y)); print('mouth to chin',round(float(np.abs(_o).max()),4))
dl=np.nan_to_num(np.stack([P[:,0]/np.maximum(_r,1e-4)*_o,0*_o,(P[:,2]-Z0)/np.maximum(_r,1e-4)*_o],1)); P=P+dl; PB=PB+dl; PS=PS+dl
# the lips meet: the rim of the lower lip tucks up behind the upper one (a slit was left, seen as a stray line through the mouth and past its corners),
# and the lining of the mouth keeps well inside the cheeks (it came through at the jaw). gum: all that lies inside the mouth; it turns dark when she sings
used0=np.array([bool(q) for q in nb]); _lo=(PS-P)[:,1]<np.where(np.abs(P[:,0])>.027,-.0008,-.004); _m=_lo*ss(1.3295,1.3350,P[:,1])*ss(1.345,1.340,P[:,1])*ss(.075,.055,np.abs(P[:,0]))*ss(.09,.12,P[:,2])*(gH>.4); _m=np.nan_to_num(_m); _ax=np.abs(P[:,0])
# at rest the corner tucks up further, or a dash shows beside the mouth; singing it does not, or the corner tears
for Q_,c_ in ((PS,.0015*ss(.026,.032,_ax)),(PB,.0045*ss(.028,.038,_ax)),(P,.0045*ss(.028,.038,_ax))): Q_[:,1]+=(.0030+c_)*_m
gum=inn|(lining&(np.abs(P[:,0])<.075)&(P[:,1]>1.275)&(P[:,1]<1.372)&(P[:,2]>.0)); gum|=np.array([bool(used0[i] and abs(P[i,1]-1.337)<.012 and abs(P[i,0])<.045 and any(gum[j] for j in nb[i])) for i in range(N)])   # and the inner rim of the lips
_in=(inn|lining)*ss(.030,.050,np.abs(P[:,0]))*ss(1.42,1.39,P[:,1])
for Q_ in (P,PB,PS): Q_[:,0]*=1-.25*_in; Q_[:,2]-=.010*_in
_dn=(inn|lining)*ss(.115,.085,P[:,2])*ss(1.40,1.37,P[:,1]); PS[:,1]=P[:,1]+(PS[:,1]-P[:,1])*(1-.75*_dn)   # and it does not drop through her chin when she sings
# clean tapering arms, one smooth line from shoulder to wrist
for sd in(1,-1):
    Dm=np.array([sd*D[0],D[1],0]); Jm=np.array([sd*Jt[0],Jt[1],Jt[2]]); am=((gU['.L']+gF['.L']) if sd>0 else (gU['.R']+gF['.R']))
    t_=(P-Jm)@Dm; r_=P-Jm-np.outer(t_,Dm); rl=np.linalg.norm(r_,axis=1); ts=np.linspace(.10,1.0,31); ms=[]
    for q in ts:
        w_=np.nan_to_num(am*np.exp(-((t_-q)/.04)**2)*(rl<.13)*(P[:,0]*sd>.2)*np.isfinite(rl)); ms.append(np.nansum(w_*np.nan_to_num(rl))/max(w_.sum(),1e-9) or .05)
    # her arm's outline: full at the shoulder, slim just above the elbow, fuller again below it, then a long taper to the wrist
    tgt_=PchipInterpolator([.10,.25,.40,.52,.58,.66,.74,.85,.95,1.0],[.085,.077,.069,.0600,.0605,.0650,.0600,.0490,.0415,.040])(ts)
    k_=np.interp(t_,ts,tgt_/np.array(ms)); w_=np.clip(am*1.2-.2,0,1)*ss(.10,.26,t_)*(rl<.13)
    rn=np.interp(t_,ts,tgt_); r2=r_*(1+(.35*k_+.65*rn/np.maximum(rl,1e-4)-1)*w_)[:,None]; dl=(r2-r_)*(w_>0)[:,None]; dl=np.where(np.isfinite(dl),dl,0); P+=dl; PB+=dl; PS+=dl
    # the wrist: the forearm closes to a rounded end that sits inside the hand, so no cut edge shows (the hand's half is in cut2.py)
    t_=(P-Jm)@Dm; r_=P-Jm-np.outer(t_,Dm); rl=np.linalg.norm(r_,axis=1); wr=np.interp(t_,[.88,.93,.973,.990,1.005,1.03],[.0450,.0402,.0355,.0315,.0225,.010])
    u_=ss(.88,.95,t_)*ss(.4,.7,am)*(rl<.13); dl=r_*((wr/np.maximum(rl,1e-4)-1)*u_)[:,None]; dl=np.where(np.isfinite(dl),dl,0); P+=dl; PB+=dl; PS+=dl
# the bodice: ribcage and bust as one soft form. Read as a distance from an upright axis over angle and height, evened out until
# no corner is left, then given one low, rounded swell. Only the front and sides move; neckline, armholes, waist and back stay.
from scipy.interpolate import griddata
from scipy.ndimage import gaussian_filter
YB=np.linspace(.50,1.06,141); TB=np.linspace(0,2.1,106); AX=-.03
tb=np.arctan2(np.abs(P[:,0]),P[:,2]-AX); rb=np.hypot(P[:,0],P[:,2]-AX); used=np.zeros(N,bool); used[vid(G['body'])]=True
armw=np.nan_to_num(sum(gU.values())+sum(gF.values())); q_=used&(armw<.35)&(P[:,1]>.46)&(P[:,1]<1.10)&(gH<.3)&(rb>.05)
gt,gy=np.meshgrid(TB,YB,indexing='ij'); src_=np.stack([tb[q_],P[q_,1]],1); RB=griddata(src_,rb[q_],(gt,gy),'linear'); RB=np.where(np.isfinite(RB),RB,griddata(src_,rb[q_],(gt,gy),'nearest'))
RB=gaussian_filter(RB,(BUST[0]/.02,BUST[1]/.004),mode=('mirror','nearest'))
RB+=BUST[2]*np.exp(-((gt-.72)/.40)**2-((gy-BUST[3])/np.where(gy<BUST[3],.070,.105))**2)
from scipy.interpolate import RegularGridInterpolator
rt=RegularGridInterpolator((TB,YB),RB,bounds_error=False,fill_value=None)(np.stack([np.clip(np.nan_to_num(tb),0,2.1),np.clip(P[:,1],.50,1.06)],1))
wb=q_*ss(.58,.68,P[:,1])*ss(1.03,.94,P[:,1])*ss(1.95,1.45,tb)*ss(.35,.05,armw); kb=np.where(wb>0,(rt/np.maximum(rb,1e-4)-1)*wb,0)
dl=np.stack([P[:,0]*kb,0*kb,(P[:,2]-AX)*kb],1); P=P+dl; PB=PB+dl; PS=PS+dl
if __name__=='__main__':
    tA=((np.abs(P[:,0])-Jt[0])*D[0]+(P[:,1]-Jt[1])*D[1])
    isarm=(gU['.L']+gU['.R']+gF['.L']+gF['.R'])>.5
    ok=np.where(isarm,tA<1.025,P[:,1]>.355)&~((gF['.L']+gF['.R']>.5)&(sum(W[b] for b in W if 'finger' in b or 'metacarpal' in b)/tot>.35))
    hand=(sum(W[b] for b in W if 'finger' in b or 'metacarpal' in b)/tot)>.5
    fs=[f for f in G['body'] if all(ok[i] and not hand[i] for i in f)]
    lash=[]
    # largest connected piece only
    par={};
    def find(a):
        while par.setdefault(a,a)!=a: par[a]=par[par[a]];a=par[a]
        return a
    for f in fs:
        for i in f[1:]: par[find(i)]=find(f[0])
    from collections import Counter
    big=Counter(find(f[0]) for f in fs).most_common(1)[0][0]; fs=[f for f in fs if find(f[0])==big]
    idx=vid(fs+lash); m={i:k for k,i in enumerate(idx)}; Lq=set(vid(lash)); b=P[idx]
    c=np.abs(cL+cR).sum(1); up=(cL+cR)[:,1]<0; c=c/c.max()
    a=np.zeros((len(idx),3)); a[:,1]=gum[idx]
    face=ss(.140,.122,np.abs(b[:,0]))*ss(1.268,1.280,b[:,1])*ss(1.70,1.67,b[:,1])*ss(.06,.09,b[:,2])
    edge=np.where(isarm[idx],ss(1.005,.97,tA[idx]),ss(.375,.42,b[:,1]))
    a[:,2]=(1-face)*edge*np.array([i not in Lq for i in idx])
    # runtime bones: 0 root 1/2 arms 3/4 forearms 5 head 6 chest 7/8 collarbones 9/10 deltoid helpers 11 neck 12/13 elbow helpers
    B=np.zeros((N,18)); y=P[:,1]; ch=ss(.36,.72,y)
    core=body+sum(gC.values())*.0; B[:,0]+=body*(1-ch); B[:,6]+=body*ch
    for k,s in enumerate(('.L','.R')):
        tU=np.clip((np.where(k==0,P[:,0],-P[:,0])-Jt[0])*D[0]+(P[:,1]-Jt[1])*D[1],None,None)
        near=ss(.17,.02,tU)*.45
        B[:,7+k]+=gC[s]*.85+gS[s]*.35; B[:,6]+=gC[s]*.15; B[:,9+k]+=gS[s]*.65+gU[s]*near; B[:,1+k]+=gU[s]*(1-near); B[:,3+k]+=gF[s]
    B[:,6]+=n1*.45; B[:,11]+=n1*.55+n2*.85+n3*.40; B[:,6]+=n2*.0; B[:,5]+=n2*.15+n3*.60+gH
    for k in(0,1):   # a round elbow: upper arm, then a helper bone that turns half as far, then forearm (arm2.js poses it)
        tk=(np.where(k==0,P[:,0],-P[:,0])-Jt[0])*D[0]+(P[:,1]-Jt[1])*D[1]; s_=('.L','.R')[k]; tot_=B[:,1+k]+B[:,3+k]; f_=np.clip((tk-.54)/.175,-1,1); fm_=1-(.65*np.abs(f_)+.35*ss(0,1,np.abs(f_))); on=(gU[s_]+gF[s_]>.6)&(tk>.3); B[on,12+k]=(tot_*fm_)[on]; B[on,3+k]=(tot_*(1-fm_)*(f_>0))[on]; B[on,1+k]=(tot_*(1-fm_)*(f_<=0))[on]
    B/=B.sum(1,keepdims=True); bb=B[idx]
    si=np.argsort(-bb,1)[:,:4]; sw=np.take_along_axis(bb,si,1); sw/=sw.sum(1,keepdims=True)
    F=[[m[i] for i in f] for f in fs+lash]
    # Her arms from below the shoulder to the wrist: the scanned mesh bunches dozens of points at the elbow and leaves long bare stretches beside it, so a bent
    # arm had corners. Its last part is swapped for a plain tube of even rings, sewn onto the edge loop at CUT, with weights that turn steadily through the elbow.
    # Five bones share the elbow: upper arm, three helpers (14, 12, 16; the other arm 15, 13, 17) a quarter, half and three quarters of the way round, forearm.
    # arm2.js lays the helpers along one curve, so the arm bends in an arc. BEND_: how far above and below the elbow the bend spreads (more: rubbery); the same number as ELB in model.js.
    CUT=.26; BEND_=.13
    RT=[.305,.340,.372,.404,.434,.462,.488,.514,.540,.566,.592,.618,.646,.676,.708,.750,.805,.865,.925,.973,.990,1.005,1.020]
    RAD=PchipInterpolator([.20,.25,.40,.50,.56,.62,.68,.76,.85,.93,.973,.990,1.005,1.03],[.0795,.0770,.0675,.0600,.0580,.0600,.0615,.0575,.0490,.0402,.0355,.0315,.0225,.010])
    np_,na_,nb_,gone=[],[],[],set()
    for k,sd in enumerate((1,-1)):
        tq=lambda p:(p[0]*sd-Jt[0])*D[0]+(p[1]-Jt[1])*D[1]
        cutf=[j for j,f in enumerate(fs) if P[f].mean(0)[0]*sd>0 and isarm[f].mean()>.5 and tq(P[f].mean(0))>CUT]; ce={(f[q],f[(q+1)%4]) for j in cutf for f in [fs[j]] for q in range(4)}
        nx={u:v for u,v in ce if (v,u) not in ce and min(tq(P[u]),tq(P[v]))<.8}; lp=[next(iter(nx))]
        while nx[lp[-1]]!=lp[0]: lp.append(nx[lp[-1]])
        assert len(lp)==len(nx); gone|=set(cutf); n=len(lp)
        Dm=np.array([sd*D[0],D[1],0]); Jm=np.array([sd*Jt[0],Jt[1],Jt[2]]); e1=np.array([sd*-D[1],D[0],0]); e2=np.array([0,0,1.])
        r0=P[lp]-Jm; t0=r0@Dm; a0=np.unwrap(np.arctan2(r0@e2,r0@e1)); l0=np.hypot(r0@e1,r0@e2); dr=np.sign(a0[-1]-a0[0]); au=a0.mean()+dr*(np.arange(n)-(n-1)/2)*2*np.pi/n
        prev=[m[i] for i in lp]
        for h,tr in enumerate(RT):
            u=ss(0,1,(h+1)/4); tt=tr+(t0-t0.mean())*(1-u)*(1-ss(0,.5,(h+1)/4)); an=a0+(au-a0)*u; rr=RAD(tt)+(l0-RAD(t0))*(1-u)
            cur=[]
            for j in range(n):
                np_.append(Jm+Dm*tt[j]+rr[j]*(np.cos(an[j])*e1+np.sin(an[j])*e2)); cur.append(len(idx)+len(np_)-1)
                f_=2+2*np.clip((tt[j]-.54)/BEND_,-1,1); i_=min(int(f_),3); w=np.zeros(18); el_=(1,14,12,16,3); w[el_[i_]+k]=1-(f_-i_); w[el_[i_+1]+k]+=f_-i_
                w=w*(v_:=ss(0,1,(h+1)/3))+bb[m[lp[j]]]*(1-v_); nb_.append(w); na_.append([0,0,ss(1.005,.97,tt[j])])
            F+=[[prev[j],prev[(j+1)%n],cur[(j+1)%n],cur[j]] for j in range(n)]; prev=cur
        print('arm tube',n,'round,',len(RT)*n,'faces for',len(cutf))
    b=np.vstack([b,np_]); a=np.vstack([a,na_]); bb=np.vstack([bb,nb_])
    # Her shoulders: the scanned mesh has only four or five long faces from neck to sleeve, so their outline was a row of straight pieces, and square like a coat hanger.
    # First the line is lowered into one slope from neck to arm (SLOPE: how far down, where along x, how wide; TRAP the same, up, at the root of the neck),
    # then the faces over the top are split in four and rounded off, weights and all. Faces next to them take the new edge points, so nothing opens.
    SLOPE,TRAP=(.036,.245,.090),(.012,.110,.040)
    ax_=np.abs(b[:,0]); tq=(ax_-Jt[0])*D[0]+(b[:,1]-Jt[1])*D[1]; pq=(ax_-Jt[0])*-D[1]+(b[:,1]-Jt[1])*D[0]; top=ss(-.03,.06,pq)*ss(.32,.12,tq)*ss(.070,.10,ax_)
    b[:,1]+=top*(TRAP[0]*np.exp(-((ax_-TRAP[1])/TRAP[2])**2)-SLOPE[0]*np.exp(-((ax_-SLOPE[1])/SLOPE[2])**2))
    fc=np.array([b[f].mean(0) for f in F]); fx=np.abs(fc[:,0]); ft=(fx-Jt[0])*D[0]+(fc[:,1]-Jt[1])*D[1]; fp_=(fx-Jt[0])*-D[1]+(fc[:,1]-Jt[1])*D[0]
    S={j for j in range(len(F)) if len(set(F[j]))==4 and fx[j]>.088 and fc[j,1]<1.20 and ft[j]<.335 and fp_[j]>(-.012 if ft[j]>-.02 else .0)}
    X=np.hstack([b,a,bb]); E_={}; vf,ve={},{}
    for j in S:
        for q in range(4): E_.setdefault(tuple(sorted((F[j][q],F[j][(q+1)%4]))),[]).append(j); vf.setdefault(F[j][q],[]).append(j)
    use=Counter(i for f in F for i in f); inner={i for i in vf if len(vf[i])==use[i]}; new=[]; nid=lambda x:(new.append(x),len(X)+len(new)-1)[1]
    fpt={j:X[F[j]].mean(0) for j in S}; ei_={}
    for e,js in E_.items():
        for i in e: ve.setdefault(i,[]).append(e)
        m_=X[list(e)].mean(0); ei_[e]=nid(m_ if len(js)<2 else (m_+(fpt[js[0]]+fpt[js[1]])/2)/2)
    X2=X.copy()
    for i in inner: k=len(vf[i]); X2[i]=(np.mean([fpt[j] for j in vf[i]],0)+2*np.mean([X[list(e)].mean(0) for e in ve[i]],0)+(k-3)*X[i])/k
    G_=[]; ek=lambda u,v:ei_.get(tuple(sorted((u,v))))
    for j,f in enumerate(F):
        if j in S:
            c_=nid(fpt[j]); G_+=[[f[q],ek(f[q],f[(q+1)%4]),c_,ek(f[q-1],f[q])] for q in range(4)]; continue
        if j in gone: continue
        pl=[]; 
        for q in range(len(f)):
            pl.append(f[q]); h=ek(f[q],f[(q+1)%len(f)])
            if h is not None: pl.append(h)
        if len(pl)==len(f): G_.append(f); continue
        s0=next(q for q,i in enumerate(pl) if i>=len(X)); pl=pl[s0:]+pl[:s0]
        for q in range(1,len(pl)-1,2): G_.append([pl[0],pl[q],pl[q+1],pl[min(q+2,len(pl)-1)]])
    print('shoulders',len(S),'faces split,',len(F)-len(gone),'to',len(G_)); X=np.vstack([X2,new]); b,a,bb=X[:,:3],X[:,3:6],X[:,6:]; F=G_
    live=sorted({i for f in F for i in f}); rn_={i:j for j,i in enumerate(live)}; F=[[rn_[i] for i in f] for f in F]; full=len(idx); keep=np.array(live); src=np.array(idx)[keep[keep<full]]; b,a,bb=b[keep],a[keep],bb[keep]
    si=np.argsort(-bb,1)[:,:4]; sw=np.take_along_axis(bb,si,1); sw/=sw.sum(1,keepdims=True)
    pad=lambda q:np.vstack([q[src],np.zeros((len(b)-len(src),3))])   # the new points never move with lids or mouth
    ef=G['helper-l-eye']+G['helper-r-eye']; ei=vid(ef); em={i:k for k,i in enumerate(ei)}
    # eyeballs use the head map directly
    EP=warp(F0)[ei]
    b64=lambda q:base64.b64encode(q.tobytes()).decode(); i16=lambda q:(q*16000).round().astype('<i2')
    dB_,dS_=pad(PB-P),pad(PS-P); mv=np.nonzero((np.abs(dB_)+np.abs(dS_)).sum(1)>1e-5)[0]
    o='const FACE={p:"%s",mi:"%s",b:"%s",s:"%s",a:"%s",f:"%s",si:"%s",sw:"%s",ep:"%s",ef:"%s"};'%(b64(i16(b)),b64(mv.astype('<u2')),b64(i16(dB_[mv])),b64(i16(dS_[mv])),b64((a*255).round().astype('u1')),b64(np.array(F,'<u2')),b64(si.astype('u1')),b64((sw*255).round().astype('u1')),b64(i16(EP)),b64(np.array([[em[i] for i in f] for f in ef],'<u2')))
    open('face.js','w').write(o)
    print('verts',len(b),'faces',len(F),'moving',len(mv),'KB',len(o)//1024,'lids',P[[i for i in vid(fs) if c[i]>.5 and P[i,0]>0]].min(0).round(3),P[[i for i in vid(fs) if c[i]>.5 and P[i,0]>0]].max(0).round(3))
    for t0 in(.1,.25,.4,.54,.65,.8,.95):
        q=[i for i in idx if isarm[i] and P[i,0]>0 and abs(tA[i]-t0)<.02]; r=P[q]-(Jt+D*t0); r=r-np.outer(r@D,D); print('arm',t0,len(q),np.linalg.norm(r,axis=1).mean().round(3) if len(q) else '-')
    for y0 in(.40,.53,.66,.82,.95,1.05,1.12,1.2,1.25):
        q=[i for i in idx if not isarm[i] and abs(P[i,1]-y0)<.02 and gH[i]<.5]; print('y',y0,P[q][:,0].max().round(3),P[q][:,2].min().round(3),P[q][:,2].max().round(3)) if q else None
    fig,ax=plt.subplots(1,4,figsize=(24,9))
    for q,v in zip(ax,('front','q','side')): draw(q,P,fs+lash,v,lw=.2)
    hf=[f for f in fs+lash if all(P[i,1]>1.0 and abs(P[i,0])<.4 for i in f)]; draw(ax[3],P,hf,'q',lw=.15)
    plt.tight_layout();plt.savefig('h2.png',dpi=65)
