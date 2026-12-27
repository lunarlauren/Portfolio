import io,contextlib,sys
with contextlib.redirect_stdout(io.StringIO()):
    from upper import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def outline(P,a,ys):
    fs=np.array([[f[0],f[k],f[k+1]] for f in G['body'] for k in range(1,len(f)-1) if all(gH[q]>.4 for q in f)])
    h=P[:,0]*np.cos(a)-P[:,2]*np.sin(a); y=P[:,1]; e=np.concatenate([fs[:,[0,1]],fs[:,[1,2]],fs[:,[2,0]]]); out=[]
    ya,yb=y[e[:,0]],y[e[:,1]]
    for q in ys:
        s=(ya-q)*(yb-q)<0; t=(q-ya[s])/(yb[s]-ya[s]); out.append((h[e[s,0]]*(1-t)+h[e[s,1]]*t).min())
    return np.array(out)
if __name__=='__main__':
    ys=np.linspace(1.262,1.55,145); ax=plt.subplots(1,6,figsize=(20,9))[1]
    for A,a in zip(ax,(0,.2,.35,.6,.8,1.0)):
        A.plot(outline(P,a,ys),ys); A.set_aspect('equal'); A.set_title(a); A.grid(alpha=.4)
    plt.tight_layout(); plt.savefig(sys.argv[1] if len(sys.argv)>1 else 'outl.png',dpi=80)
