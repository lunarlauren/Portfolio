// Hair is built from big, tapered clumps: a smooth cap, swept bangs, and long locks that carry the physics
{const hg=new T.Group(),hm=flat(0xffffff,'vec3(.80,.86,.92)',{vertexColors:true},q=>{sway(q);q.vertexShader='varying vec3 vL;varying vec2 vH;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvL=position;vH=uv;').replace(/(vec3 transformed=position[^;]*;)/,'$1vL=position;vH=uv;');q.fragmentShader='varying vec3 vL;varying vec2 vH;\n'+q.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 {bool inn=vH.x<-.02||!gl_FrontFacing;float a=atan(abs(vL.x),vL.z+.03),w=fwidth(vL.y)*.9+.0004;
 // drawn hair: a crisp jagged shine across the crown and a few strand lines that follow the sweep
 float b=vL.x-.056*(1.-smoothstep(-.05,.10,-vL.z)),q=(abs(b)-.075)/.058,e=max(0.,1.-q*q)*smoothstep(.02,.07,vL.z),sw=b<0.?1.:.72,y0=1.690-.75*b*b,wv=.5+.5*sin(b*105.+.9),hi=abs(vL.y-y0+.004*wv*e)-.0135*sw*e*(.62+.38*wv);
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.80,1.,.975),(1.-smoothstep(-w,w,hi))*step(.001,e)*(inn?0.:1.));
 // the inside of the hair is one flat shade: no shine and no darker rim in there
 if(inn){cSh=-3.;fR=0.;}
 // where it passes behind the ear it lies in the ear's shadow, one shape with the shaded long hair next to it
 if(a>1.55&&vL.y<1.452-.05*(a-1.55)){cSh=-3.;diffuseColor.rgb*=vec3(.983,1.054,1.022);}
 // her parting: one fine line from the point over her brow back over the crown, thinning out on the way. Drawn where the panels of both sides meet (PART), by place, so it stays whole across them
 {float x=vL.x-.0575*smoothstep(-.125,.008,vL.z),w3=fwidth(x)*.8+.0002,t=smoothstep(-.085,.06,vL.z)*smoothstep(.128,.085,vL.z);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.33,.74,.80),(1.-smoothstep(-w3,w3,abs(x)-.0021*t))*step(1.62,vL.y)*step(.004,t)*(inn?0.:1.));}
 // two strand lines run the length of the front panel. The ones behind it stay plain: lined as well, her crown was a stack of ribs from straight ahead
 if(vH.y<1.5)for(int i=0;i<2;i++){float c2=i==0?.34:.66,l=(abs(vH.x-c2-.05*sin(vH.y*4.))-.010*smoothstep(.06,.25,vH.y)*smoothstep(i==0?.80:.62,.45,vH.y)),w2=fwidth(vH.x)*.8+.0004;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.33,.74,.80),(1.-smoothstep(-w2,w2,l))*step(.06,vH.y)*step(vH.y,i==0?.80:.62)*step(a,2.3));}}`)},'cap'),cen=new T.Vector3(...HX(0,1.575,-.03));
 // the hair shell: full behind, but close to the temples and brow, so it reads as hair on her skull and not as a hat
 const fit=(x,y,z)=>1-ease((z+.62)/.85)*(mix(.150,.035,ease(y/.90))+.05*clamp(-y/.45,0,1))-.040*ease((z-.25)/.6);
 // her parting lies off the middle, over her left eye: everything near it is moved across by PART, fading out toward ears and crown
 const PART=.32,shift=(x,y,z)=>x+PART*(1-x*x)*ease(y/.70)*ease((z+.45)/.60);
 // cap, cut to a hairline: notched to a point at the parting, high over the brow, down past the ears, low at the nape
 {const nu=22,nvv=36,g=new T.BufferGeometry(),P=[],ix=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nvv;j++){const a=j/nvv*6.28319,f=(1-Math.cos(a))/2,lim=mix(2.05,1.02,Math.pow(f,1.6))-.42*Math.exp(-Math.pow((a-3.14159-.42)/.20,2)),b=i/nu*lim,X=-Math.sin(a)*Math.sin(b),Y=Math.cos(b),Z=-Math.cos(a)*Math.sin(b),k=fit(X,Y,Z);P.push(...HX(X*k*.196,1.578+Y*k*.222,Z*k*.226-.026));if(i<nu&&j<nvv){const q=i*(nvv+1)+j,e=q+nvv+1;ix.push(q,e,q+1,q+1,e,e+1)}}g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(ix);g.computeVertexNormals();
  const n=g.attributes.normal,p=g.attributes.position;let o=0;for(let i=0;i<p.count;i++)o+=n.getX(i)*p.getX(i)+n.getY(i)*(p.getY(i)-1.578)+n.getZ(i)*p.getZ(i);if(o<0){const e=g.index.array;for(let i=0;i<e.length;i+=3){const t=e[i];e[i]=e[i+1];e[i+1]=t}g.computeVertexNormals()}mesh(g,hm,0,0,0,hg)}
 // front hair: flat panels, lapped like the long ones behind. Each leaves the centre part, lies along the skull and sweeps over the temple.
 // Points are directions on the skull (side, up, front); below its widest line a panel falls straight and tapers to a tip.
 {const E=[.196,.222,.226],lay=(p,l,m)=>{p.x=m*shift(m*p.x,p.y,p.z);const r=p.y>0?p.length():Math.hypot(p.x,p.z),f=fit(p.x/r,p.y/r,p.z/r),k=f*(1+l)/r;return HX(p.x*k*E[0],1.578+(p.y>0?p.y*k:p.y)*E[1],p.z*k*E[2]-.026)};
 const PN=[ // lift, half width, tip start, path
  // the front panel is given by its two edges instead. The first is her hairline, as the show draws it: from a sharp point at the parting
  // it runs nearly straight down past the end of the brow, so her forehead is a triangle. The second lies back over the crown.
  // At the temple it turns back, passes behind the ear and ends under the long hair, so front and back are one sweep, not a cap with a spike.
  [.060,0,.66,[[.0,.715,.70],[.135,.51,.85],[.29,.32,.90],[.46,.09,.88],[.62,-.14,.77],[.805,-.110,.53],[.915,-.175,.29],[.97,-.255,.05],[.95,-.46,-.20],[.83,-.79,-.45]],[[.0,1.0,.10],[.36,.90,.20],[.70,.66,.14],[.90,.38,-.06],[.95,.06,-.30],[.86,-.28,-.56],[.79,-.56,-.66],[.74,-.80,-.70]]],
  [.040,.270,.70,[[.0,.96,.20],[.42,.86,.14],[.78,.60,-.04],[.93,.22,-.30],[.86,-.20,-.56],[.72,-.62,-.76]]],
  [.044,.270,.70,[[.0,1.0,-.14],[.48,.84,-.18],[.80,.52,-.30],[.86,.06,-.54],[.74,-.40,-.74]]],
  [.030,.290,.60,[[.0,.88,-.48],[.50,.74,-.46],[.78,.36,-.54],[.76,-.12,-.68],[.62,-.55,-.84]]]];
 // the big side of the sweep bows down over her forehead before it turns back at the temple
 const NEAR=[[.19,.51,.85],[.41,.32,.86],[.56,.115,.82],[.69,-.045,.71]],SWEEP=[[.26,.48,.87],[.42,.245,.90],[.55,.055,.84],[.68,-.065,.73]];
 for(const m of[-1,1])for(const[pn,[l,W,tip,p0,pt2]]of PN.entries()){const pts=pt2?[p0[0],...(m<0?SWEEP:NEAR),...p0.slice(5)]:p0;const cv=v=>new T.CatmullRomCurve3(v.map(q=>new T.Vector3(...q)),false,'centripetal'),c=cv(pts),c2=pt2&&cv(pt2),o2=new T.Vector3(),n=36,S=8,R=2*(S+1),P=[],uv=[],ix=[],o=new T.Vector3(),t=new T.Vector3(),a=new T.Vector3(),r=new T.Vector3(),q=new T.Vector3();
  for(let i=0;i<=n;i++){const u=i/n;c.getPointAt(u,o);c2&&c2.getPointAt(u,o2);c.getTangentAt(u,t);r.set(o.x,Math.max(0,o.y),o.z).normalize();a.crossVectors(t,r).normalize();const e_=clamp((u-tip)/(1-tip),0,1),w=W*(1-.999*Math.pow(e_,1.7)),fl=1-Math.pow(e_,3),up=c2?mix(l*ease(.35+u*3),-.055,ease((u-.50)/.24)):mix(l*ease(.35+u*3),-.05,e_*e_);
   for(let j=0;j<R;j++){const top=j<=S,k=(top?j:2*S+1-j)/S*2-1;if(c2)q.copy(o).lerp(o2,(k+1)/2);else q.copy(o).addScaledVector(a,k*w);const v=lay(q,up-(c2?.075*(1-ease(u/.30))*(1-k)/2:0)+(top?.026*(1-k*k*k*k):-.020)*fl,m);P.push(v[0]*m,v[1],v[2]);uv.push(top?.5+k/2:-1,u+2*pn);if(i<n){const e=i*R+j,f=i*R+(j+1)%R;m>0?ix.push(e,f,e+R,e+R,f,f+R):ix.push(e,e+R,f,f,e+R,f+R)}}}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();
  // wind it outward, whichever way the sweep runs
  const N=g.attributes.normal,A=g.attributes.position,z=(n>>1)*R+(S>>1);if(N.getX(z)*A.getX(z)+N.getY(z)*(A.getY(z)-cen.y)+N.getZ(z)*A.getZ(z)<0){for(let i=0;i<ix.length;i+=3){const t=ix[i];ix[i]=ix[i+1];ix[i+1]=t}g.setIndex(ix);g.computeVertexNormals()}
  // at the very tip the ink runs on past the end, so the outline closes to a point
  {const N=g.attributes.normal,b=(n-3)*R,e=n*R;t.set(P[e*3]-P[b*3+(S>>1)*3],P[e*3+1]-P[b*3+(S>>1)*3+1],P[e*3+2]-P[b*3+(S>>1)*3+2]).normalize();for(let j=0;j<R;j++)N.setXYZ(e+j,t.x,t.y,t.z)}
  mesh(g,hm,0,0,0,hg)}}
 const h=merge(hg).children[0],p=h.geometry.attributes.position,c=new Float32Array(p.count*3),k=new T.Color();for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),an=Math.abs(Math.atan2(x,z+.03));k.set(0x8dfde9);k.toArray(c,i*3)}h.geometry.setAttribute('color',new T.BufferAttribute(c,3));weld(h.geometry);h.frustumCulled=false;headG.add(h);const l=new T.Mesh(h.geometry,inkH);l.frustumCulled=false;headG.add(l)}
