# outline of the hair on her head at rest, in head space: how far back and how far to each side at each height, and the turn from one step to the next in degrees
src=open('t.py').read().split("    pg.evaluate('game.step(.5)")[0]
src+='''
    r=pg.evaluate("""()=>{game.S.mode='play';game.rocks.forEach(r=>r.g.visible=false);Object.assign(game.me,{x:60,z:-60});for(let i=0;i<90;i++){game.step(.0333);game.draw(.0333)}
     let h;game.mer.traverse(o=>{if(!h&&o.geometry&&o.geometry.attributes.aH)h=o});if(!h){let q=game.mer;while(q.parent)q=q.parent;q.traverse(o=>{if(!h&&o.geometry&&o.geometry.attributes.aH)h=o})}
     const M=game.head().matrixWorld.clone().invert(),p=h.geometry.attributes.position,v=game.mer.position.clone(),I=h.geometry.index.array,T=[];h.updateMatrixWorld();
     for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(h.matrixWorld).applyMatrix4(M);T.push([v.x,v.y,v.z])}
     return [T,Array.from(I)]}""")
    import numpy as np
    P=np.array(r[0]);I=np.array(r[1]).reshape(-1,3);E=np.vstack([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]);A=P[E[:,0]];B=P[E[:,1]]
    ys=np.arange(1.74,1.10,-.025);R=[]
    for y in ys:
        m=(A[:,1]-y)*(B[:,1]-y)<0
        if not m.any(): R.append([np.nan]*3);continue
        a=A[m];b=B[m];t=((y-a[:,1])/(b[:,1]-a[:,1]))[:,None];q=a+(b-a)*t;R.append([-q[:,2].min(),-q[:,0].min(),q[:,0].max()])
    R=np.array(R);d=np.degrees(np.arctan(np.diff(R,axis=0)/.025));dd=np.diff(d,axis=0)
    for i,y in enumerate(ys): print(round(y,3),R[i].round(3),dd[i-1].round(0) if 0<i<=len(dd) else '')
'''
exec(src)
