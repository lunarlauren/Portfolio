# Last step of the build (g.py runs it on the finished page, s): faster per-frame geometry, and movement that behaves like a body in water.
# ---------- speed ----------
# Vertex normals straight on the arrays: the same result as three's computeVertexNormals, about eight times faster
r("// A smooth grid surface: f(u,v) gives a point","""const vnorm=g=>{const I=g.index.array,P=g.attributes.position.array,A=g.attributes.normal;if(!A){g.computeVertexNormals();return}const N=A.array;N.fill(0);
 for(let i=0;i<I.length;i+=3){const a=I[i]*3,b=I[i+1]*3,c=I[i+2]*3,bx=P[b],by=P[b+1],bz=P[b+2],ux=P[c]-bx,uy=P[c+1]-by,uz=P[c+2]-bz,vx=P[a]-bx,vy=P[a+1]-by,vz=P[a+2]-bz,x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;
  N[a]+=x;N[a+1]+=y;N[a+2]+=z;N[b]+=x;N[b+1]+=y;N[b+2]+=z;N[c]+=x;N[c+1]+=y;N[c+2]+=z}
 for(let i=0;i<N.length;i+=3){const l=1/(Math.sqrt(N[i]*N[i]+N[i+1]*N[i+1]+N[i+2]*N[i+2])||1);N[i]*=l;N[i+1]*=l;N[i+2]*=l}A.needsUpdate=true};
// A smooth grid surface: f(u,v) gives a point""")
r("if(line){const l=new T.Mesh(g,line);l.frustumCulled=false;p.add(l)}}g.attributes.position.needsUpdate=true;g.computeVertexNormals()};","if(line){const l=new T.Mesh(g,line);l.frustumCulled=false;p.add(l)}}o.done()};o.done=()=>{g.attributes.position.needsUpdate=true;vnorm(g)};")
r("hAt.needsUpdate=true;hairG.computeVertexNormals();","hAt.needsUpdate=true;vnorm(hairG);")
# tail: after the first frame the rings are written straight into the mesh
r(" tail.set((u,v)=>{const i=Math.round(u*TR)",""" if(tail.ok){const A=tail.geometry.attributes.position.array;let k=0;for(let i=0;i<=TR;i++){const u=i/TR,q=rings[i],e=ease((u-.86)/.14),R=spine[i][4],rc=R*mix(.60,.86,clamp(u*2.2,0,1))*(1-.45*e),rs=R*(1+1.6*e*e);for(let j=0;j<=28;j++){const c=RING[j*2]*rc,s=RING[j*2+1]*rs;A[k++]=q[0]+q[3]*s+q[6]*c;A[k++]=q[1]+q[4]*s+q[7]*c;A[k++]=q[2]+q[5]*s+q[8]*c}}tail.done()}
 else tail.set((u,v)=>{const i=Math.round(u*TR)""")
r("function drawTail(","const RING=Array.from({length:58},(_,i)=>{const a=(i>>1)/28*6.28319+Math.PI;return i&1?Math.sin(a):Math.cos(a)});let FINT=null;\nfunction drawTail(")
# fins: everything about a point that never changes (FINT) is worked out once; FE, FS, FW, FB and FR mean the same as before
i=s.index("  const q=[];o.set((u,v)=>{const x=v*FP"); j=s.index("})})}",i)+5
s=s[:i]+"""  if(!FINT){FINT=[];for(let i=0;i<=RN;i++)for(const v of VS){const u=i/RN,x=v*FP,f=x-Math.floor(Math.min(x,FP-1e-4)),r=x>FP-.5?0:1-Math.sqrt(Math.max(0,1-(2*f-1)*(2*f-1))),U=u*(1-FE*Math.pow(1-v,.8)-FS*(1.25-.6*v)*r),g=U*RN,n=Math.min(RN-1,g|0),
    w=.085+FW*Math.pow(Math.sin(Math.min(1,U*1.55)*1.571),1.35)*(1-.45*ease((U-.62)/.38)),am=FR*U*U*(1-v*v*.95),p=v*6.2+U*2.4;FINT.push(n,g-n,(v-.5)*w,Math.cos((v-.5)*3.14)*w*FB-w*.03*Math.min(1,U*3)*r,am*Math.sin(p),am*Math.cos(p))}}
  const a_=-ph*.8+k*.7,ca=Math.cos(a_),sa=Math.sin(a_),A=o.geometry.attributes.position.array;
  if(!o.ok){let n=0;const pt=()=>{const e=FINT,z=n;n+=6;const a=C[e[z]],b=C[e[z]+1],m=e[z+1],d=e[z+2],c=e[z+3]+e[z+4]*ca+e[z+5]*sa;return[0,1,2].map(x=>mix(a[x],b[x],m)+mix(a[x+3],b[x+3],m)*d+mix(a[x+6],b[x+6],m)*c)};o.set(pt)}
  else{for(let z=0,w=0;z<FINT.length;z+=6,w+=3){const a=C[FINT[z]],b=C[FINT[z]+1],m=FINT[z+1],l=1-m,d=FINT[z+2],c=FINT[z+3]+FINT[z+4]*ca+FINT[z+5]*sa;for(let x=0;x<3;x++)A[w+x]=a[x]*l+b[x]*m+(a[x+3]*l+b[x+3]*m)*d+(a[x+6]*l+b[x+6]*m)*c}o.done()}})}"""+s[j:]
# She throws no shadow: nothing near her could show one (the sea and her own flat colours take none), yet it was a third of the shadow pass
r("hairM.castShadow=true;","")
r("// ---------- Ships ----------","mer.traverse(o=>{o.castShadow=false});\n// ---------- Ships ----------")
# ---------- movement ----------
# breath: in a little faster than out, with a rest at the end, instead of an even sine
r("function idleArm(s,t){","""const breath=t=>{const a=t*1.45-.9;return Math.sin(a+.38*Math.cos(a))*.86-.10*Math.cos(2*a)};
// Each hand sculls in its own time: the two drift slightly apart and together again, and no stroke is quite as wide as the last
const scull=(s,t)=>t*2.55+(s>0?.22:0)+.34*Math.sin(t*.29+s*1.1)+.13*Math.sin(t*.71+s*2.3),wide_=(s,t)=>1+.10*Math.sin(t*.43+s*1.7)+.06*Math.sin(t*1.07-s*.8);
let rs_=7;const rn_=()=>(rs_=(rs_*16807)%2147483647)/2147483647;   // her own dice, so the game's luck is left alone
const eye={x:0,y:0,t:1,hx:0,hy:0,d:0},sylS={t:0,v:.8,o:.8};
function idleArm(s,t){""")
assert s.count("br=Math.sin(t*1.45-.9)")==3; s=s.replace("br=Math.sin(t*1.45-.9)","br=breath(t)")
r("-.02*Math.sin(t*1.45-.9))*up","-.02*breath(t))*up")
r("const w=t*2.55+(s>0?.22:0),c=Math.cos(w)","const w=scull(s,t),A_=wide_(s,t),c=Math.cos(w)*A_")
r(".45*Math.sin(t*2.55-1.1+(s>0?.22:0))*wi",".45*Math.sin(scull(s,t)-1.1)*wi")
# the water carries her on each push of the hands, so her rise follows what the hands really do; the tail kicks in an uneven, slow rhythm
r(".045*Math.sin(t*5.1-.9)",".0225*(Math.sin(2*scull(1,t)-.9)+Math.sin(2*scull(-1,t)-.9))")
r("ph+=dt*(3.3*(1-mv)","ph+=dt*(3.3*(1+.13*Math.sin(t*.37)+.07*Math.sin(t*.91))*(1-mv)")
# her chest gives a little toward the hand that pushes wider
r("-ln*.20)*up+swayT*.55*mv","-ln*.20+.075*(Math.cos(scull(1,t)-.5)*wide_(1,t)-Math.cos(scull(-1,t)-.5)*wide_(-1,t)))*up+swayT*.55*mv")
# eyes rest on one spot, jump to the next and rest again, as real eyes do; the head comes after them, slowly and only part of the way. A wide jump often takes a blink with it.
i=s.index("const bk=Math.max(0,1-Math.abs(blinkT-.10)/.10)"); j=s.index("faceU.sing.value+=",i)
s=s[:i]+"""eye.t-=dt;if(eye.t<0){const big=rn_()<.34,x=big?(rn_()*2-1)*.85:clamp(eye.x+(rn_()-.5)*.34,-.85,.85)*.8;if(Math.abs(x-eye.x)>.55&&blinkT>.5&&rn_()<.7)blinkT=.26;eye.x=x;eye.t=big?.9+rn_()*2.2:.35+rn_()*1.3}
  // the lid falls in .07 s and takes .19 s to come up again; now and then she blinks twice
  if(blinkT<=0||blinkT>9)blinkT=2;const bk=blinkT>.26?0:blinkT>.19?ease((.26-blinkT)/.07):ease(blinkT/.19),dreamy=.12;faceU.blink.value=Math.max(bk,dreamy);
  const gx=clamp(eye.x*(1-.5*me.sing)*(title?.8:1)+clamp(bank*1.4,-.8,.8)*(1-up)*-1,-1,1),gz=1-Math.exp(-dt*42);faceU.gaze.value.x+=(gx-faceU.gaze.value.x)*gz;eye.hx+=(gx*.17*up-eye.hx)*(1-Math.exp(-dt*2.6));
  // singing: uneven syllables, some held, a short breath between phrases
  sylS.t-=dt;if(sylS.t<0){const held=rn_()<.25;sylS.v=.52+.48*rn_()+(held?.2:0);sylS.t=held?.55+rn_()*.5:.17+rn_()*.16;if(rn_()<.10){sylS.v=.5;sylS.t=.34}}sylS.o+=(Math.min(1,sylS.v)-sylS.o)*(1-Math.exp(-dt*13));
  """+s[j:]
r("(me.sing*(.75+.25*Math.sin(t*5.2))-faceU.sing.value)*(1-Math.exp(-dt*10))","(me.sing*sylS.o-faceU.sing.value)*(1-Math.exp(-dt*22))")
r("if(blinkT<0)blinkT=2.2+Math.random()*3.4;","if(blinkT<0)blinkT=rn_()<.16?.42:2.2+rn_()*3.6;")
# the head keeps level while the body under it rocks and kicks, and turns into a curve before the shoulders do
r("N_.y=(Math.sin(t*.43)*.13+idle.look*.62*Math.sin((T_-1)*1.45))*ti-idle.hair*.16-swayT*.9*(1-up);","N_.y=(Math.sin(t*.43)*.07+eye.hx-.55*bones[6].rotation.y)*ti-(swayT*.45+clamp(bank*.7,-.3,.3)*.6)*(1-up);")
r("N_.x=(.05+.03*br+.05*Math.sin(t*.6))*ti","N_.x=(.05+.012*br+.03*Math.sin(t*.6)-.040*Math.sin(ph-.6)*(1-me.sing)+.05*me.sing*(sylS.o-.75))*ti")
r("N_.z=(Math.sin(t*.57)*.04+","N_.z=(Math.sin(t*.57)*.022-Math.sin(t*.725)*.030+")
# swimming, she holds her gaze ahead while the stroke bends the body under it: the neck takes out most of the nod
r("-(1-up)*.42+me.sing*-.12;","-(1-up)*.42+(.30*beat(swP,.70,.145)-.22*beat(swP,.94,.14))*(1-up)+me.sing*-.12;")
