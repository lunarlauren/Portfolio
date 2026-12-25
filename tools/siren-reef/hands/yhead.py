from headlib import *
from h1 import draw, plt
F0=V+.6*tgt('caucasian-female-young')+.4*tgt('asian-female-young')
cL,cR,mo,sm=tgt('eye-left-closure'),tgt('eye-right-closure'),tgt('mouth-open'),tgt('mouth-corner-puller')
bv=np.array(vid(G['body'])); cy=5.40; top=7.43   # measured from the midline profile
from scipy.interpolate import PchipInterpolator
remap=PchipInterpolator([1.0,1.262,1.351,1.415,1.4826,1.560,1.712,1.9],[1.0,1.262,1.341,1.398,1.459,1.547,1.700,1.88])
eyec=F0[vid(G['helper-l-eye'])].mean(0); print('chin',cy,'top',top,'eye',eyec)
S=(1.712-1.262)/(top-cy); zc=.60
ss=lambda e0,e1,x:(lambda t:t*t*(3-2*t))(np.clip((x-e0)/(e1-e0),0,1))
def base(p): q=p-np.array([0,cy,zc]); q=q*S; q[:,1]+=1.262; q[:,1]=remap(q[:,1]); return q
E=base(eyec[None])[0]; print('eye bind',E.round(3))
def warp(p,oval=True):
    q=base(p); x,y,z=q[:,0].copy(),q[:,1].copy(),q[:,2].copy(); s=np.sign(x)+(x==0)
    front=ss(-.02,.07,z)
    # nose: short, narrow, slightly upturned
    ny=1.392; w=np.exp(-(x/.034)**2)*np.exp(-((y-ny)/.046)**2)*ss(.14,.18,z)
    x*=1-.42*w; z-=w*np.clip(z-.168,0,None)*.38; y+=w*.010
    # mouth: narrower, calmer lips
    my=1.331; w=np.exp(-(x/.050)**2)*np.exp(-((y-my)/.026)**2)*ss(.06,.11,z)
    x*=1-.20*w; z-=w*.011; y=y+(my-y)*.22*w
    # jaw: tapers to a small soft chin; cheeks stay full
    t=ss(1.440,1.255,y)*ss(-.10,.05,z); x*=1-.36*t**1.35
    y+=.010*ss(1.31,1.26,y)*front
    x*=1+.035*np.exp(-((y-1.375)/.055)**2)*front
    # eyes: large almonds, set a little wider, outer corners lifted
    cx,ey=E[0]*1.0,E[1]
    dx,dy=np.abs(x)-cx,y-ey; r2=(dx/.074)**2+(dy/.064)**2; w=np.exp(-r2)*ss(.02,.08,z)*(1-.75*ss(.112,.150,np.abs(x)))*ss(.0,.040,np.abs(x))
    a=.36*w; c_,s_=np.cos(a),np.sin(a); ux,uy=dx*c_-dy*s_, dx*s_+dy*c_
    ux=ux*(1+1.12*w); uy=uy*(1+1.45*w*(1-.35*np.clip(np.abs(ux)/.09,0,1)))
    x=s*np.abs(cx+ux+.013*w); y=ey+uy-.004*w
    # brow softer, sockets shallower so the eyes read from afar
    z+=.006*np.exp(-r2*.8)*ss(.02,.08,z)
    # skull: lower crown, less back
    y=np.where(y>1.56,1.56+(y-1.56)*.86,y); z=np.where(z<-.02,-.02+(z+.02)*.86,z)
    x*=1-.05*ss(1.50,1.60,y)
    if oval:   # one clean oval: match the outline to target half-widths at each height
        k=OV(np.clip(y,1.262,1.62)); f=ss(-.10,-.02,z)*ss(1.255,1.275,y); x=x*(1+(k-1)*f)
    e=ss(.03,-.0,z)*ss(-.16,-.12,z)*ss(1.34,1.37,y)*ss(1.54,1.51,y); lim=.150; x=np.where(np.abs(x)>lim,s*(lim+(np.abs(x)-lim)*(1-.9*e)),x)
    return np.stack([x,y,z],1)


_f=[i for i in vid(G['body']) if F0[i,1]>5.2]; _p=warp(F0-.30*(cL+cR),False)[_f]; _ys=np.linspace(1.262,1.62,28); _hw=[]
for yy in _ys:
    q=_p[(np.abs(_p[:,1]-yy)<.010)&(_p[:,2]>-.02)]; _hw.append(np.abs(q[:,0]).max() if len(q) else .05)
_t=PchipInterpolator([1.262,1.275,1.300,1.340,1.390,1.450,1.520,1.62],[.036,.056,.086,.117,.137,.145,.144,.128])(_ys)
from scipy.ndimage import gaussian_filter1d
OV=PchipInterpolator(_ys,np.clip(gaussian_filter1d(_t/np.array(_hw),1.6),.55,1.35))
