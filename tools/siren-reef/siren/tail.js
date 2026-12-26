// ---------- Tail: a simulated spine, for every animation ----------
// Muscles drive a wave that travels from hip to fluke and grows on the way, as in dolphins; the tail beats faster, not wider, at speed.
// Water does the rest: it resists sideways motion far more than sliding, so the tail lags in turns, trails, recoils and settles by itself.
const tailR=u=>{const P=[[0,.19],[.030,.285],[.062,.312],[.083,.321],[.15,.319],[.30,.268],[.46,.192],[.58,.160],[.68,.136],[.82,.085],[.94,.052],[1,.044]];let i=0;while(i<P.length-2&&P[i+1][0]<u)i++;const a=P[i],b=P[i+1],m=j=>{const p=P[Math.max(0,j-1)],q=P[Math.min(P.length-1,j+1)];return(q[1]-p[1])/(q[0]-p[0])},d=b[0]-a[0],q=(u-a[0])/d,q2=q*q,q3=q2*q;return a[1]*(2*q3-3*q2+1)+m(i)*d*(q3-2*q2+q)+b[1]*(3*q2-2*q3)+m(i+1)*d*(q3-q2)};
const TN=16,FN=9,TL=3.55,FL=2.35,v3a=n=>Array.from({length:n},()=>new T.Vector3()),tl={p:v3a(TN),o:v3a(TN),g:v3a(TN),l:v3a(TN),f:[-1,1].map(s=>({s,p:v3a(FN),o:v3a(FN),g:v3a(FN),l:v3a(FN)})),acc:0,ok:false,roll:0,rec:0,surf:0};
const tA=new T.Vector3(),tB=new T.Vector3(),tC=new T.Vector3(),tT=new T.Vector3(),tS=new T.Vector3(),tN=new T.Vector3(),tM=new T.Matrix4();
// water on one point: quadratic drag, split along and across the body; solved so it can never overshoot
function wet_(p,o,ax,h,cn,ct){tA.subVectors(p,o).divideScalar(h);const w=p.y<tl.surf,k=w?1:.04,al=tA.dot(ax);tB.copy(ax).multiplyScalar(al);tA.sub(tB);tB.multiplyScalar(1/(1+ct*k*Math.abs(al)*h));tA.multiplyScalar(1/(1+cn*k*tA.length()*h));o.copy(p);p.addScaledVector(tB,h).addScaledVector(tA,h);p.y+=(w?.5:-8)*h*h}
function links(p,len){for(let k=0;k<5;k++)for(let i=1;i<p.length;i++){tA.subVectors(p[i],p[i-1]);const d=tA.length()||1e-4,e=(d-len)/d;if(i===1)p[i].addScaledVector(tA,-e);else{p[i].addScaledVector(tA,-e*.62);p[i-1].addScaledVector(tA,e*.38)}}}
function tailPose(ph,up,go,turn,kick,len){ // where the muscles want each point, in her own space
 const w=ph+.28*Math.sin(ph),amp=mix(.235,.215+.135*kick,go)*(1-.35*me.dive*(1-go)),n=48,ds=TL*len/n;let y=-.03,z=0,x=0,j=0;for(let i=0;i<=n;i++){const u=i/n;if(i%(n/(TN-1))<1e-6||Math.abs(i/n*(TN-1)-j)<.5/n*(TN-1)&&j<TN){tl.g[j].set(x,y,z);j++}
  const env=.06+.55*u+1.05*u*u,th=-up*1.42*(1-ease(u*1.05)*.92)+Math.sin(w-u*4.1)*amp*env-.10*me.dive*go;y+=Math.sin(th)*ds;z-=Math.cos(th)*ds;x+=turn*(.35+u*1.1)*ds}
 while(j<TN)tl.g[j++].set(x,y,z)}
function drawTail(dt,ph,up,go,turn,kick){mer.updateMatrixWorld(true);const M=mer.matrixWorld,sc=1.35,len=1+go*(.10*beat(swP,.93,.13)-.07*beat(swP,.72,.12));tailPose(ph,up,go,turn,kick,len);for(const q of tl.g)q.applyMatrix4(M);tl.surf=wave(me.x,me.z)+.1;
 if(!tl.ok||tl.g[0].distanceTo(tl.p[0])>4){tl.ok=true;tl.p.forEach((p,i)=>{p.copy(tl.g[i]);tl.o[i].copy(p)});tC.subVectors(tl.g[TN-1],tl.g[TN-2]).normalize();for(const f of tl.f)f.p.forEach((p,i)=>{p.copy(tl.g[TN-1]).addScaledVector(tC,i*FL*sc/(FN-1));f.o[i].copy(p)})}
 // carry last frame's points toward this frame's goals in small steps
 const from=tl.from||(tl.from=v3a(TN));if(!tl.fok){from.forEach((q,i)=>q.copy(tl.g[i]));tl.fok=1}const n=clamp(Math.round(dt*90),dt>0?1:0,6),h=n?dt/n:0;
 for(let s=1;s<=n&&h>1e-4;s++){for(let i=0;i<TN;i++){const u=i/(TN-1),p=tl.p[i];tC.lerpVectors(from[i],tl.g[i],s/n);if(i<2){tl.o[i].copy(p);p.copy(tC);continue}tT.subVectors(tl.p[Math.min(TN-1,i+1)],tl.p[i-1]).normalize();wet_(p,tl.o[i],tT,h,.10+.34*u,.006);p.lerp(tC,1-Math.exp(-h*mix(46,11,Math.sqrt(u))))}
  links(tl.p,TL*len*sc/(TN-1));
  tT.subVectors(tl.p[TN-1],tl.p[TN-3]).normalize();tS.setFromMatrixColumn(M,0).normalize();tS.addScaledVector(tT,-tS.dot(tT)).normalize();tN.crossVectors(tS,tT);
  // each fin ribbon is its own soft chain: held at the root, free at the tip
  for(const f of tl.f){for(let i=0;i<FN;i++){const u=i/(FN-1),p=f.p[i],cx=f.s*(.95*Math.sin(Math.min(1,u*1.5)*1.571)+.30*u-.22*Math.sin(u*5.6-.4)*u);tC.copy(tl.p[TN-1]).addScaledVector(tS,(cx+(i?0:0))*sc).addScaledVector(tT,(u*FL-.05)*sc).addScaledVector(tN,Math.sin(ph*.6-u*6+f.s)*.05*u*sc);if(!i){f.o[i].copy(p);p.copy(tC);continue}
    wet_(p,f.o[i],tT,h,.55+.9*u,.010);p.lerp(tC,1-Math.exp(-h*mix(34,4.2,Math.pow(u,.6))))}links(f.p,FL*sc/(FN-1)*1.03)}}
 from.forEach((q,i)=>q.copy(tl.g[i]));
 // back into her space, then skin it
 tM.copy(M).invert();tl.p.forEach((p,i)=>tl.l[i].copy(p).applyMatrix4(tM));for(const f of tl.f)f.p.forEach((p,i)=>f.l[i].copy(p).applyMatrix4(tM));
 const tipY=tl.l[TN-1].y-tl.g[TN-1].clone().applyMatrix4(tM).y;tl.rec+=(clamp(tipY,-.8,.8)-tl.rec)*(1-Math.exp(-dt*9));tl.roll+=(turn*1.5-tl.roll)*(1-Math.exp(-dt*2.6));
 const at=(P,u,o)=>{const s=clamp(u,0,1)*(P.length-1),i=Math.min(P.length-2,s|0),f=s-i,a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(P.length-1,i+2)],f2=f*f,f3=f2*f;for(const k of['x','y','z'])o[k]=.5*(2*b[k]+(c[k]-a[k])*f+(2*a[k]-5*b[k]+4*c[k]-d[k])*f2+(3*b[k]-a[k]-3*c[k]+d[k])*f3);return o};
 const rings=[];for(let i=0;i<=TR;i++){const u=i/TR;at(tl.l,u,tC);at(tl.l,u+.02,tA);at(tl.l,u-.02,tB);tT.subVectors(tA,tB).normalize();tS.set(1,0,0).addScaledVector(tT,-tT.x).normalize();tN.crossVectors(tS,tT);const r=tl.roll*u*u,c=Math.cos(r),s=Math.sin(r);rings.push([tC.x,tC.y,tC.z,tS.x*c+tN.x*s,tS.y*c+tN.y*s,tS.z*c+tN.z*s,tN.x*c-tS.x*s,tN.y*c-tS.y*s,tN.z*c-tS.z*s,tT.x,tT.y,tT.z]);spine[i]=[tC.x,tC.y,tC.z,0,tailR(u)*(2-len)]}
 tail.set((u,v)=>{const i=Math.round(u*TR),q=rings[i],R=spine[i][4],a=v*6.28319+Math.PI,e=ease((u-.86)/.14),c=Math.cos(a)*R*mix(.60,.86,clamp(u*2.2,0,1))*(1-.45*e),s=Math.sin(a)*R*(1+1.6*e*e);return[q[0]+q[3]*s+q[6]*c,q[1]+q[4]*s+q[7]*c,q[2]+q[5]*s+q[8]*c]});
 fluke.position.set(0,0,0);fluke.rotation.set(0,0,0);const e=rings[TR-1];
 ribs.forEach(({s,o},k)=>{const F=tl.f[k].l,C=[];for(let i=0;i<=RN;i++){const u=i/RN;at(F,u,tC);at(F,u+.03,tA);at(F,u-.03,tB);tT.subVectors(tA,tB).normalize();
   tS.set(e[3]*s*1.05-e[9]*.70,e[4]*s*1.05-e[10]*.70,e[5]*s*1.05-e[11]*.70);tS.addScaledVector(tT,-tS.dot(tT)*.55);tN.crossVectors(tS,tT).normalize();C.push([tC.x,tC.y,tC.z,tS.x,tS.y,tS.z,tN.x,tN.y,tN.z])}
  // a wide fan: the outer ray runs longest and ends in a long tip, the trailing edge is one sweep of round scallops like the edge of her suit.
  // FE: how much shorter the inner ray is; FS: depth of the scallops; FB: how far the fan is hollowed like a hand; FR: height of the slow wave that runs round its edge
  const q=[];o.set((u,v)=>{const x=v*FP,f=x-Math.floor(Math.min(x,FP-1e-4)),r=x>FP-.5?0:1-Math.sqrt(Math.max(0,1-(2*f-1)*(2*f-1))),U=u*(1-FE*Math.pow(1-v,.8)-FS*(1.25-.6*v)*r),g=U*RN,i=Math.min(RN-1,g|0),m=g-i;for(let k=0;k<9;k++)q[k]=mix(C[i][k],C[i+1][k],m);
   const w=.085+FW*Math.pow(Math.sin(Math.min(1,U*1.55)*1.571),1.35)*(1-.45*ease((U-.62)/.38)),d=(v-.5)*w,c=Math.cos((v-.5)*3.14)*w*FB-w*.03*Math.min(1,U*3)*r+Math.sin(v*6.2+U*2.4-ph*.8+k*.7)*FR*U*U*(1-v*v*.95);return[q[0]+q[3]*d+q[6]*c,q[1]+q[4]*d+q[7]*c,q[2]+q[5]*d+q[8]*c]})})}
