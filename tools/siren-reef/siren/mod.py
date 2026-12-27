s=open('gfx_v6.js').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
def cut(a,b,t):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+t+s[j:]
cut("// Body, built from real proportions","// Hair: many fine tapered locks",open('model.js').read())
cut("// Hair: many fine tapered locks","// Arms: two bones of fixed length",open('hairs.js').read())
cut("// Arms: two bones of fixed length","// Tail: one smooth skin",open('arm2.js').read())
# her own light, fixed to the view, like a key animator would place it
i=s.index("const flat=(c,shade"); j=s.index("\n",i)
s=s[:i]+"""const flat=(c,shade,o={},pre,key='')=>{const m=new T.MeshLambertMaterial({color:c,side:2,...o});m.onBeforeCompile=q=>{q.fragmentShader='float cSh=0.,fQ=0.,fW=0.,fR=1.;\\n'+q.fragmentShader.replace('#include <output_fragment>','float cq=mix(dot(normalize(normal),vec3(-.50,.60,.62)),fQ,fW)+cSh,cw=fwidth(cq)*.6+.004;outgoingLight=diffuseColor.rgb*mix('+shade+',vec3(1.),smoothstep(.12-cw,.12+cw,cq));\\n#include <output_fragment>');pre&&pre(q)};m.customProgramCacheKey=()=>'hero'+shade+key;return m};"""+s[j:]
# long hair: fewer, bigger clumps
r("HL=44","HL=17");r("HR=22","HR=26")
r("w:.066+.05*h(4)","w:.150");r("len:.70+.3*h(3)-(i%3===0?.1:0)","len:(i%2?.98:.84)-.012*Math.abs(i-(HL-1)/2),sd:Math.sign((HL-1)/2-i)");r("off:(i%3-1)*.034+(h(2)-.5)*.02","off:(i%2?.018:-.022)");r("ph:Math.floor(i/4)*1.35+h(5)*.7","ph:Math.abs(i-(HL-1)/2)*.38")
r("(h(1)-.5)*.5,0,HG","0,0,HG");r("*d*.36)*wd","*d*.30)*wd",3);r("c*.36","c*.30",4)
r("(Math.sin(u*11+l.ph+t*.6)*.085+Math.sin(u*19+l.ph*2.-t*.5)*.02)*Math.min(1,u*2.2)","Math.sin(u*9.5+l.ph+t*.6)*.080*Math.min(1,u*2.)*(l.sd||.4)")
r("Math.pow(1-u,.55)*1.35+.0015","Math.pow(1-u,.62)*1.35+.0012")
r("k.set(l.c?0x79e0dd:0x8dfde9)","k.set(l.c?0x7deadf:0x8dfde9)")
r("x*(i?.152+.085*q+.17*s+.03*Math.sin(s*3.2):.045),i?1.745-s:1.787,z*(i?.175+.05*q:.05)-.032","x*(i?.165+.085*q+.16*s+.03*Math.sin(s*3.2):.05),i?1.735-s:1.765,z*(i?.190+.05*q:.05)-.040")
r("set(0,1.625,-.03)","set(0,1.60,-.03)");r("new T.Vector3(),.262]","new T.Vector3(),.285]")
# hips flow into the tail
r("[.045,.322],[.09,.352],[.17,.338],[.30,.272]","[.030,.335],[.07,.361],[.15,.352],[.30,.282]")
r("mix(.66,.86,clamp(u*2.5,0,1))","mix(.60,.86,clamp(u*2.2,0,1))")
r("c:i%4===1?1:0","c:i%2")
# tail: a strong kick as the arms shoot forward, a small one on the outsweep, then a long still glide
r("k=(.13+go*.2)*(.72+.28*Math.sin(ph*.31))","k=.13+go*(-.04+.30*kick)")
r("function drawTail(ph,up,go,turn){","function drawTail(ph,up,go,turn,kick){")
# rings on the water
r("sc:{value:new Float32Array(NS)}};","sc:{value:new Float32Array(NS)},rng:{value:Array.from({length:10},()=>new T.Vector4(9999,9999,9,0))}};\nlet rpI=0;const ripple=(x,z,size)=>{U.rng.value[rpI=(rpI+1)%10].set(x,z,0,size)};")
r("uniform float sc[${NS}];","uniform float sc[${NS}];uniform vec4 rng[10];")
r("col=mix(col,vec3(1.,.985,.95),foam*.96);","""col=mix(col,vec3(1.,.985,.95),foam*.96);
 if(d<40.)for(int i=0;i<10;i++){vec4 r=rng[i];if(r.z<1.){float k=length(p-r.xy)+(n2-.5)*.16,a=r.z,w2=.055*(1.-a)+.012+d*.0012;for(int j=0;j<2;j++){float R=r.w*(.12+a*1.7)*(j==0?1.:.55);col=mix(col,vec3(.93,1.,.98),(1.-smoothstep(w2*.6,w2,abs(k-R)))*(1.-a)*(j==0?.95:.6)*step(.02,a));}}}""")
r("+.0022)}}","+.0022+.011*Math.min(1,me.v/10))}}")
r("dr=wet?.925:.972,","fl_=Math.min(1,me.v/9),dr=wet?.925:.972-.045*fl_,")
r(":-7.5)*h*h",":-7.5+4.2*fl_)*h*h")
# hair follows the head
r("function hairStep(h,t){const M=body.matrixWorld;","function hairStep(h,t){const M=headM;")
r("mer.updateMatrixWorld(true);const M=body.matrixWorld;","mer.updateMatrixWorld(true);headM.copy(headG.matrixWorld);const M=body.matrixWorld;")
r("hA.copy(guides[0].rest[0]).applyMatrix4(M)","hA.copy(guides[0].rest[0]).applyMatrix4(headM)")
r("G.p[i].copy(r).applyMatrix4(M)","G.p[i].copy(r).applyMatrix4(headM)")
r("set(0,1.60,-.03).applyMatrix4(M)","set(0,1.60,-.03).applyMatrix4(headM)")
i=s.index("return new T.Vector3(x*(i?.165"); j=s.index(")})",i); s=s[:i]+s[i:j].replace("return new T.Vector3(","return new T.Vector3(...HX(")+")"+s[j:]
s=s.replace("new T.Vector3(),.285]","new T.Vector3(),.335]")
r("w:.150","w:.165")
# hair as one sculpted mass: a thick shell with soft grooves and rounded tips, carried by the same physics
i=s.index("const locks=Array.from"); j=s.index("const hA=new T.Vector3()",i)
s=s[:i]+"""const HV=54,HP=2*HV,LOBES=5,hv=(HR+1)*(HP+1),hp=new Float32Array(hv*3),hairG=new T.BufferGeometry();
{const c=new Float32Array(hv*3),ix=[],k=new T.Color(0x8dfde9);for(let v=0;v<hv;v++)k.toArray(c,v*3);for(let r=0;r<HR;r++)for(let j=0;j<HP;j++){const v=r*(HP+1)+j,b=v+HP+1;ix.push(v,v+1,b,b,v+1,b+1)}
 hairG.setAttribute('position',new T.BufferAttribute(hp,3));hairG.setAttribute('normal',new T.BufferAttribute(new Float32Array(hv*3),3));hairG.setAttribute('color',new T.BufferAttribute(c,3));hairG.setIndex(ix)}
const hairM=new T.Mesh(hairG,hairD),hairL=new T.Mesh(hairG,hairI);hairM.castShadow=true;for(const o of[hairM,hairL]){o.frustumCulled=false;scene.add(o)}
// lobe: 0 in a groove, 1 on the crown of a lock
const lobe=v=>{const f=v*LOBES%1*2-1;return Math.sqrt(Math.max(0,1-f*f))};
"""+s[j:]
i=s.index("let k=0;for(const l of locks){"); j=s.index("hairM.visible=hairL.visible=mer.visible}",i)
s=s[:i]+"""const col={g:0},P=hp;for(let i=0;i<=HV;i++){const v=i/HV,lb=lobe(Math.min(.99999,v)),mid=1-Math.pow(Math.abs(v*2-1),3);col.g=clamp(v*(HG-1),0,HG-1.001);const S=(HM-1)*(.70+.24*lb+.06*mid);
  for(let r=0;r<=HR;r++){const u=r/HR,s=u*S;at(col,s,hA);at(col,Math.min(HM-1,s+.4),hB);at(col,Math.max(0,s-.4),hC);hT.subVectors(hB,hC).normalize();hO.copy(ax).lerp(ay,clamp(u*1.3,0,1));hO.subVectors(hA,hO);hO.addScaledVector(hT,-hO.dot(hT)).normalize();hN.crossVectors(hT,hO);
   const body_=Math.pow(1-u,.32)*Math.min(1,.45+u*2.4),th=(.050+.135*lb*(.55+.45*Math.min(1,u*2))+.03*mid)*body_,wv=Math.sin(u*7.2+Math.abs(v-.5)*5+t*.55)*.075*u*(v<.5?1:-1),pinch=(Math.floor(v*LOBES*.99999)+.5)/LOBES-v,pk=.62*(HG-1)*pinch*Math.pow(u,2.2)*.34;
   hA.addScaledVector(hN,wv);const A_=(r*(HP+1)+i)*3,B_=(r*(HP+1)+HP-i)*3,side=-pk;
   P[A_]=hA.x+hO.x*th+hN.x*side;P[A_+1]=hA.y+hO.y*th+hN.y*side;P[A_+2]=hA.z+hO.z*th+hN.z*side;
   if(i<HV){const q=-.035*body_;P[B_]=hA.x+hO.x*q+hN.x*side;P[B_+1]=hA.y+hO.y*q+hN.y*side;P[B_+2]=hA.z+hO.z*q+hN.z*side}}}
 hairG.attributes.position.needsUpdate=true;hairG.computeVertexNormals();"""+s[j:]
r("caps[1][0].set(0,.98,-.02).applyMatrix4(M)","caps[1][0].set(0,.98,-.02).applyMatrix4(chestG.matrixWorld)")
# softer, clay-like light on her
r("cw=fwidth(cq)*.6+.004;","cw=.15;")
r("function drawTail(ph,up,go,turn,kick){let y=-.03,z=0,x=0;const L=3.9,","function drawTail(ph,up,go,turn,kick){let y=-.03,z=0,x=0;const L=3.9*(1+go*(.10*beat(swP,.93,.13)-.07*beat(swP,.72,.12))),")
r("f=wet?2.6:1.1","f=wet?1.25:.8");r("+.0022+.011*","+.0085+.009*")
s=s.replace(".050+.135*lb",".034+.112*lb").replace("*.075*u*(v<.5?1:-1)","*.100*u*(v<.5?1:-1)")
assert s.count("caps=[[new T.Vector3(),new T.Vector3(),.335]")==1
s=s.replace("caps=[[new T.Vector3(),new T.Vector3(),.335]","caps=[[new T.Vector3(),new T.Vector3(),.288]")
# back hair as flat wefts, like tape-in extensions: every strip hangs on its own chain of bones and wafts by itself
i=s.index("const HV=54,"); j=s.index("const hA=new T.Vector3()",i)
s=s[:i]+"""const WC=5,WR=2*WC,WEFT=[];
for(let g=0;g<HG;g++)WEFT.push({g:Math.min(g,HG-1.001),lay:g%2?.050:.078,len:.90+.10*Math.sin(g*2.3+1),w:.150,ph:g*1.9});         // outer row, lapped like shingles
for(let g=0;g<HG-1;g++)WEFT.push({g:g+.5,lay:.012,len:.78+.08*Math.sin(g*1.7),w:.150,ph:g*1.9+1});                             // under row, set in the gaps
const hv=WEFT.length*(HR+1)*WR,hp=new Float32Array(hv*3),hairG=new T.BufferGeometry();
{const c=new Float32Array(hv*3),ix=[],k=new T.Color();WEFT.forEach((w,n)=>{const b0=n*(HR+1)*WR;for(let r=0;r<=HR;r++)for(let j=0;j<WR;j++){k.set(n>=HG?0x79dfdc:n%2?0x86f7e4:0x8dfde9);k.toArray(c,(b0+r*WR+j)*3);if(r<HR){const v=b0+r*WR+j,q=b0+r*WR+(j+1)%WR;ix.push(v,q,v+WR,v+WR,q,q+WR)}}});
 hairG.setAttribute('position',new T.BufferAttribute(hp,3));hairG.setAttribute('normal',new T.BufferAttribute(new Float32Array(hv*3),3));hairG.setAttribute('color',new T.BufferAttribute(c,3));hairG.setIndex(ix)}
const hairM=new T.Mesh(hairG,hairD),hairL=new T.Mesh(hairG,hairI);hairM.castShadow=true;for(const o of[hairM,hairL]){o.frustumCulled=false;scene.add(o)}
"""+s[j:]
i=s.index("const col={g:0},P=hp;"); j=s.index("hairG.attributes.position.needsUpdate=true;hairG.computeVertexNormals();",i)
s=s[:i]+"""const P=hp;let k=0;for(const w of WEFT){const S=(HM-1)*w.len;for(let r=0;r<=HR;r++){const u=r/HR,s=u*S;at(w,s,hA);at(w,Math.min(HM-1,s+.4),hB);at(w,Math.max(0,s-.4),hC);hT.subVectors(hB,hC).normalize();hO.copy(ax).lerp(ay,clamp(u*1.3,0,1));hO.subVectors(hA,hO);hO.addScaledVector(hT,-hO.dot(hT)).normalize();hN.crossVectors(hT,hO);
   // the strip twists as it wafts, more toward the free end
   const tw=u*u*(.55*Math.sin(t*.95+w.ph-u*3.2)+.25*Math.sin(t*1.7+w.ph*2.)),ct=Math.cos(tw),st_=Math.sin(tw),lift=w.lay*Math.min(1,.35+u*3),wv=Math.sin(u*6.5+w.ph*.35+t*.6)*.055*u;
   hA.addScaledVector(hO,lift).addScaledVector(hN,wv);const wd=w.w*Math.min(1,.62+u*1.5)*Math.pow(Math.max(0,1-Math.pow(u,3.4)),.62)+.002;
   for(let j=0;j<WR;j++){const top=j<WC,q=top?j/(WC-1)*2-1:1-(j-WC)/(WC-1)*2,x=q*wd,arch=-.20*q*q*wd,y=arch+(top?.0085:-.0085)*(1-.55*Math.abs(q)),X=x*ct-y*st_,Y=x*st_+y*ct;P[k++]=hA.x+hN.x*X+hO.x*Y;P[k++]=hA.y+hN.y*X+hO.y*Y;P[k++]=hA.z+hN.z*X+hO.z*Y}}}
 """+s[j:]
# looser neighbours and a stronger, staggered current so strips move apart
r("f=wet?1.25:.8","f=wet?2.3:1.25");r("Math.sin(t*1.7-i*.5+g*.4)","Math.sin(t*1.7-i*.5+g*1.7)");r("Math.sin(t*1.4+i*.45+g*.7)","Math.sin(t*1.4+i*.45+g*2.1)")
r("(d-mx)/d*.22","(d-mx)/d*.12");r("+.0085+.009*","+.0050+.009*")
i=s.index("const tailR=u=>"); j=s.index("mer.scale.setScalar(1.35);\nconst note" if "mer.scale.setScalar(1.35);\nconst note" in s else "mer.scale.setScalar(1.35);",i)
s=s[:i]+open('tail.js').read()+s[j:]
# back hair: wide flat panels, each stretched across several chains of bones so it bends and wafts as one flat sheet
i=s.index("const WC=5,WR=2*WC,WEFT=[];"); j=s.index("const hv=WEFT.length",i)
s=s[:i]+"""const WC=5,WR=2*WC,WEFT=[];
for(let n=0;n<6;n++){const q=n-2.5;WEFT.push({g:5+q*1.74,sp:1.02,lay:n%2?.050:.074,len:.985-.022*q*q,ph:Math.abs(q)*1.3,top:1})}   // outer panels, lapped
for(let n=0;n<5;n++){const q=n-2;WEFT.push({g:5+q*1.86,sp:1.05,lay:.012,len:.84-.02*q*q,ph:Math.abs(q)*1.3+.8,top:0})}               // under panels
"""+s[j:]
r("k.set(n>=HG?0x79dfdc:n%2?0x86f7e4:0x8dfde9)","k.set(w.top?(n%2?0x83f3e1:0x8dfde9):0x74dad8)")
i=s.index("const P=hp;let k=0;for(const w of WEFT){"); j=s.index("hairG.attributes.position.needsUpdate=true;hairG.computeVertexNormals();",i)
s=s[:i]+"""const P=hp,L_={g:0},hE=new T.Vector3(),hF=new T.Vector3();let k=0;for(const w of WEFT){const S=(HM-1)*w.len;for(let r=0;r<=HR;r++){const u=r/HR,s=u*S;at(w.c||(w.c={g:clamp(w.g,0,HG-1.001)}),s,hA);at(w.c,Math.min(HM-1,s+.4),hB);at(w.c,Math.max(0,s-.4),hC);hT.subVectors(hB,hC).normalize();
   L_.g=clamp(w.g-w.sp,0,HG-1.001);at(L_,s,hE);const gl=w.g-L_.g;L_.g=clamp(w.g+w.sp,0,HG-1.001);at(L_,s,hF);const gr=L_.g-w.g;
   hO.copy(ax).lerp(ay,clamp(u*1.3,0,1));hO.subVectors(hA,hO);hO.addScaledVector(hT,-hO.dot(hT)).normalize();
   // across the panel: from bone to bone, kept flat and never narrower than a real strip
   hN.subVectors(hF,hE);hN.addScaledVector(hT,-hN.dot(hT));let hw=hN.length()*.5*(2*w.sp/Math.max(.6,gl+gr));if(hw<1e-3)hN.crossVectors(hT,hO);hN.normalize();hB.crossVectors(hN,hT);if(hB.dot(hO)<0)hB.negate();hO.lerp(hB,.75).normalize();hw=clamp(hw,.150+.03*u,.30);
   const tw=u*u*.20*Math.sin(t*.9+w.ph-u*2.6),ct=Math.cos(tw),st_=Math.sin(tw);hA.addScaledVector(hO,w.lay*Math.min(1,.35+u*3)).addScaledVector(hN,Math.sin(u*5.2+w.ph+t*.55)*.035*u);
   const wd=hw*Math.min(1,.70+u*1.6)*(1-.80*ease((u-.80)/.20));
   for(let j=0;j<WR;j++){const top=j<WC,q=top?j/(WC-1)*2-1:1-(j-WC)/(WC-1)*2,x=q*wd,y=-.07*q*q*wd+(top?.0055:-.0055),X=x*ct-y*st_,Y=x*st_+y*ct,cut=-Math.abs(q)*.10*ease((u-.86)/.14);
    P[k++]=hA.x+hN.x*X+hO.x*Y+hT.x*cut;P[k++]=hA.y+hN.y*X+hO.y*Y+hT.y*cut;P[k++]=hA.z+hN.z*X+hO.z*Y+hT.z*cut}}}
 """+s[j:]
s=s.replace("(d-mn)/d*.25","(d-mn)/d*.42")
r("mn=.07+i*.013","mn=.100-i*.0015");r("mx=.2+i*.034","mx=.160-i*.002");r("(d-mx)/d*.12","(d-mx)/d*.34")   # neighbours stay side by side all the way down
# the length lies along her back: it may trail in a turn, but is always drawn home instead of sliding off one side
r("  for(let k=0;k<5;k++)for(let g=0;g<HG;g++){const G=guides[g];for(let i=1;i<HM;i++){","  hO.setFromMatrixColumn(mer.matrixWorld,0).normalize();hT.setFromMatrixPosition(mer.matrixWorld);for(let i=3;i<HM;i++){let m=0;for(const G of guides)m+=hA.subVectors(G.p[i],hT).dot(hO)/HG;m*=-.085*Math.min(1,i/6);for(const G of guides)G.p[i].addScaledVector(hO,m)}\n  for(let k=0;k<5;k++)for(let g=0;g<HG;g++){const G=guides[g];for(let i=1;i<HM;i++){")
r("inkM('.0085','normal')","inkM('.0060','normal')")

# a strip resists sharp folding, and is drawn through smoothed bones so it curls instead of crumpling
r("   if(k>2)for(let i=2;i<HM;i++){const p=G.p[i];for(","   for(let i=4;i<HM;i++){const a=G.p[i-2],b=G.p[i];hB.subVectors(b,a);const d=hB.length()||.001,mn=G.seg*1.80;if(d<mn){const e=(d-mn)/d*.5;a.addScaledVector(hB,e*.5);b.addScaledVector(hB,-e*.5)}}\n   if(k>2)for(let i=2;i<HM;i++){const p=G.p[i];for(")
r(" const at=(l,s,out)=>{const g=l.g|0,f=l.g-g,A=guides[g].p,B=guides[g+1].p,",""" for(const G of guides){if(!G.s){G.s=G.p.map(q=>q.clone());G.w=G.p.map(q=>q.clone())}for(let i=0;i<HM;i++)G.s[i].copy(G.p[i])}
 for(let n=0;n<3;n++){for(let g=0;g<HG;g++){const G=guides[g],L=guides[Math.max(0,g-1)].s,R=guides[Math.min(HG-1,g+1)].s;for(let i=0;i<HM;i++){const q=G.w[i].copy(G.s[i]);if(i>1){hA.copy(G.s[i-1]).add(G.s[Math.min(HM-1,i+1)]).multiplyScalar(.5);if(i<HM-1)q.lerp(hA,.45);hA.copy(L[i]).add(R[i]).multiplyScalar(.5);if(g&&g<HG-1)q.lerp(hA,.30*Math.min(1,i/5))}}}for(const G of guides){const x=G.s;G.s=G.w;G.w=x}}
 const at=(l,s,out)=>{const g=l.g|0,f=l.g-g,A=guides[g].s,B=guides[g+1].s,""")

r(".165+.085*q+.16*s+",".165+.060*q-.015*s+")   # the length falls straight in a column, no wider than her shoulders

# cel shading: one crisp step, no airbrushed bands on her
r("cw=.15;","cw=.030;")
r("(g/(HG-1)-.5)*3.5,","(g/(HG-1)-.5)*3.16,")
r("i?.190+.05*q:.05)-.040-.05*s","i?.190+.05*q:.05)-.062-.05*s")
r("0x74dad8)","0x7be6de)")
r("vec3(.78,.82,.90)',{vertexColors:true}), hairI","vec3(.82,.88,.93)',{vertexColors:true}), hairI")

# ---- speed ----
# the same painted noise, read from a small table: one lookup instead of four computed hashes, for every pixel of sea and sky
i=s.index("const NOISE=`");j=s.index("`;",i)+2
s=s[:i]+"""const noiseT=(()=>{const n=256,a=new Uint8Array(n*n),d=new Uint8Array(n*n*4);let q=1234567;for(let i=0;i<n*n;i++){q=(Math.imul(q,1664525)+1013904223)>>>0;a[i]=q>>>24}for(let y=0;y<n;y++)for(let x=0;x<n;x++){const k=(y*n+x)*4,X=(x+1)%n,Y=(y+1)%n;d[k]=a[y*n+x];d[k+1]=a[y*n+X];d[k+2]=a[Y*n+x];d[k+3]=a[Y*n+X]}const t=new T.DataTexture(d,n,n,T.RGBAFormat);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=t.minFilter=T.NearestFilter;t.needsUpdate=true;return t})();
const NOISE=`uniform sampler2D nt;float ns(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);vec4 c=texture2D(nt,(i+.5)*.00390625);vec2 m=mix(c.xz,c.yw,f.x);return mix(m.x,m.y,f.y);}`;"""+s[j:]
r("U={s:{value:sunDir},","U={nt:{value:noiseT},s:{value:sunDir},")
r("uniforms:{s:U.s,t:U.t}","uniforms:{nt:U.nt,s:U.s,t:U.t}")
# the sky is painted last, so only where nothing covers it
r("sky.renderOrder=-2;","sky.renderOrder=5;")
# very slow machines: the same sea without its finest ripples
r("U={nt:{value:noiseT},","U={lo:{value:0},nt:{value:noiseT},")
r("varying vec3 w;uniform vec3 eye;","varying vec3 w;uniform float lo;uniform vec3 eye;")
r("vec2 rp=vec2(ns(","vec2 rp=vec2(0.);if(lo<.5)rp=vec2(ns(")
r(" {float ln=ns(p*.55"," if(lo<.5&&d<48.){float ln=ns(p*.55")
# long hair always lies over her back: it can never sink through the waist or hips and come out in front
r("if(d<r)p.copy(hC).addScaledVector(hB,r/d)}}}}\nfunction drawHair","if(d<r)p.copy(hC).addScaledVector(hB,r/d)}}}\n  backM.copy(body.matrixWorld).invert();for(const G of guides)for(let i=3;i<HM;i++){const p=hC.copy(G.p[i]).applyMatrix4(backM),w=ease((p.y+.85)/.45)*ease((1.35-p.y)/.25);if(w<=0)continue;const x=clamp(p.x/.36,-1,1),lim=-(p.y>.45?.135+.05*clamp((p.y-.45)/.4,0,1):.135+.150*ease((.45-p.y)/.45))*(1-.35*x*x);if(p.z>lim){p.z+=(lim-p.z)*.45*w;G.p[i].copy(p.applyMatrix4(body.matrixWorld))}}}\nconst backM=new T.Matrix4();\nfunction drawHair")

# ---- no outlines, at Lauren's request: form is carried by flat colour, one crisp shadow and a slightly deeper tone where a surface turns away ----
r("const INK=0x2b2352, inkM=(w,at,pre,key='')=>{const m=new T.MeshBasicMaterial({color:INK,side:1});","const INK=0x2b2352, OUTLINES=false, inkM=(w,at,pre,key='')=>{const m=new T.MeshBasicMaterial({color:INK,side:1});m.visible=OUTLINES;")
i=s.index("const flat=(c,shade");j=s.index("\n",i)
f=s[i:j];x="\\n#include <output_fragment>');pre&&pre(q)";assert f.count(x)==1,f[:700]
s=s[:i]+f.replace(x,"{float rm=1.-abs(normalize(normal).z);outgoingLight*=mix(vec3(1.),vec3(.80,.84,.94),smoothstep(.58,.80,rm)*.75*fR);}"+x)+s[j:]
s=s.replace("diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.169,.137,.322),1.-smoothstep(.0028,.0028+w,abs(e)));","")
s=s.replace("k.set(v<.18||v>.82||u>.985?INK:0xfad6ef)","k.set(0xfad6ef)")

r("p<0||u>.985?INK:p%2?0xf6c6e8:0xfcdcf2","p<0||u>.985?0xffeefa:p%2?0xf6c6e8:0xfcdcf2")


# ---- back hair: softer. Slow waves travel down each panel and grow toward the tips, each panel a little out of step ----
r("f=wet?2.3:1.25;","f=wet?4.4:2.8;")
r("+.0050+.009*Math.min(1,me.v/10)","+.0022+.007*Math.min(1,me.v/10)")
r("m*=-.085*Math.min(1,i/6)","m*=-.060*Math.min(1,i/6)")
r("tw=u*u*.20*Math.sin(t*.9+w.ph-u*2.6)","fw=1-.45*Math.min(1,me.v/9),tw=u*(.46*Math.sin(t*1.15+w.ph*1.7+w.g-u*4.2)+.16*Math.sin(t*2.1-u*7+w.g*2.3))*fw")
r("const ax=caps[0][1],ay=caps[1][1];const P=hp,","hW.setFromMatrixColumn(body.matrixWorld,0).normalize();const ax=caps[0][1],ay=caps[1][1];const P=hp,");r("const backM=new T.Matrix4();","const backM=new T.Matrix4(),hW=new T.Vector3();")
r("addScaledVector(hN,Math.sin(u*5.2+w.ph+t*.55)*.035*u)","addScaledVector(hN,(Math.sin(u*6.0-t*1.35+w.g*.9)*.095+Math.sin(u*10.5-t*2.0+w.g*2.1)*.030)*Math.pow(u,1.1)*fw).addScaledVector(hW,(Math.sin(u*4.6-t*1.05)*.150+Math.sin(u*2.4-t*.62)*.060)*u*(.55+.45*fw)).addScaledVector(hO,(.052+.070*Math.sin(u*5.4-t*1.2+w.g*1.35))*u*fw)")
# ---- night: a starry sky over water that glows where it is touched ----
i=s.index("const SKY=`");j=s.index("`;",i)+2
s=s[:i]+"""const SKY=`uniform vec3 s;vec3 skyCol(vec3 n){float h=clamp(n.y,0.,1.);float d=max(dot(n,s),0.);vec3 c=mix(vec3(.20,.37,.52),vec3(.13,.24,.44),smoothstep(0.,.10,h));c=mix(c,vec3(.075,.13,.33),smoothstep(.06,.32,h));c=mix(c,vec3(.035,.055,.19),smoothstep(.28,.80,h));return c+vec3(.30,.42,.62)*pow(d,9.)*.22;}`;"""+s[j:]
i=s.index("void main(){vec3 n=normalize(p);vec3 c=skyCol(n);");j=s.index("gl_FragColor=vec4(c,1.);}`",i)
s=s[:i]+"""vec3 star(vec2 q,float cut,float big){vec2 i=floor(q);vec4 a=texture2D(nt,(i+.5)*.00390625),b=texture2D(nt,(i+vec2(97.5,41.5))*.00390625);float r=mix(.035,big,b.y*b.y*b.y);float k=length(q-i-(a.xw*.6+.2));return mix(vec3(.72,.88,1.),vec3(1.,.93,.82),step(.7,b.z))*smoothstep(r,r*.35,k)*step(cut,b.x)*(.62+.38*sin(t*(1.+a.y*2.)+b.w*40.));}
void main(){vec3 n=normalize(p);vec3 c=skyCol(n);
 if(n.y>-.02){vec2 q=n.xz/(1.+max(n.y,0.));float up=smoothstep(.0,.07,n.y);
  // the Milky Way: two flat steps of violet with a dark rift, thick with small stars
  float b=dot(n,normalize(vec3(.62,.38,-.46))),w=exp(-b*b*11.),f=fb(q*5.+3.);float mw=w*(.35+f*1.15);c=mix(c,vec3(.17,.20,.50),smoothstep(.40,.50,mw)*.42*up);c=mix(c,vec3(.33,.33,.68),smoothstep(.64,.74,mw)*.42*up);c=mix(c,vec3(.06,.08,.25),smoothstep(.50,.54,fb(q*9.+11.))*smoothstep(.75,.95,w)*.45*up);
  c+=(star(q*46.,.64,.15)+star(q*88.+17.,.55-.35*w,.10)*.85+star(q*19.+5.,.80,.12)*1.3)*up;
  float g=fb(n.xz/(n.y+.13)*.8+vec2(t*.004,0.)),m=smoothstep(.560,.572,g-(1.-smoothstep(.02,.12,n.y))*.4);c=mix(c,mix(vec3(.12,.17,.38),vec3(.22,.29,.52),smoothstep(.60,.612,g)),m*.62);}
 // moon, with a soft ring
 float d=dot(n,s);c+=vec3(.45,.60,.85)*smoothstep(.975,1.,d)*.35;vec2 mp=(n-s*d).xy*22.;c=mix(c,mix(vec3(.97,.98,.93),vec3(.80,.86,.90),smoothstep(.52,.56,ns(mp*2.1+4.))),smoothstep(.9960,.9964,d));"""+s[j:]
r("soft('rgba(255,236,190,.6)','rgba(255,190,110,.12)')","soft('rgba(200,225,255,.16)','rgba(120,170,255,.07)')")
r("new T.Color(0xf6cbbd).lerp(new T.Color(0x86b9cc)","new T.Color(0x35507c).lerp(new T.Color(0x1c2d58)")
r("color:0x2a7f9e","color:0x0a2c4d")
# sea
r("vec3 col=mix(vec3(.13,.52,.68),vec3(.20,.66,.76),","vec3 col=mix(vec3(.030,.120,.260),vec3(.045,.185,.340),")
r("col=mix(col,vec3(.36,.80,.82),smoothstep(.62-aa","col=mix(col,vec3(.075,.310,.460),smoothstep(.62-aa")
r("col=mix(col,vec3(.80,.97,.95),(1.-smoothstep(wd","col=mix(col,vec3(.22,.92,.90),(1.-smoothstep(wd")
r("col=mix(col,vec3(.50,.90,.84),smoothstep(.34,.38,","col=mix(col,vec3(.05,.46,.56),smoothstep(.34,.38,")
r("col=mix(col,vec3(1.,.97,.88),smoothstep(.984-ga*.4","col=mix(col,vec3(.62,.80,.96),smoothstep(5.,38.,d)*smoothstep(.984-ga*.4")
r("foam=smoothstep(.40,.46,max(","float fr0=max(foam,cap);foam=smoothstep(.40,.46,max(")
r("col=mix(col,vec3(1.,.985,.95),foam*.96);","""
 // living light: plankton that glows around her, in every wake and wherever a wave breaks, with single sparks drifting between
 {vec2 r0=p-sh[0].xy;float nr=exp(-dot(r0,r0)*.030),mv=min(1.,sc[0]*3.4);col+=vec3(.01,.50,.56)*nr*(.38+.80*smoothstep(.40,.60,n2))*(.75+.75*mv);
 if(d<70.){vec2 q=p*1.35+vec2(sin(t*.3),cos(t*.23))*.4,ci=floor(q);vec4 a=texture2D(nt,(ci+.5)*.00390625),b=texture2D(nt,(ci+vec2(61.5,133.5))*.00390625);float k=length(q-ci-(a.xw*.6+.2)),sz=.045+.05*b.y+d*.0012;col+=vec3(.25,1.,.88)*smoothstep(sz,sz*.35,k)*step(.62-.45*nr,b.x)*max(0.,.25+sin(t*(1.+a.y*1.6)+b.w*50.))*(.55+nr)*(1.-smoothstep(30.,70.,d));}}
 col=mix(col,mix(vec3(.05,.72,.82),vec3(.62,1.,.95),smoothstep(.62,.98,fr0*(.55+n3*.7))),foam*.95);""")
r("col=mix(col,vec3(.93,1.,.98),(1.-smoothstep(w2*.6","col=mix(col,vec3(.38,1.,.93),(1.-smoothstep(w2*.6")
# moonlight on the world; she keeps her own colours, lit a little from the water below
r("smoothstep(.27,.30,cq))+emissive*.35;","smoothstep(.27,.30,cq))*vec3(.46,.56,.86)+emissive*.30;")
i=s.index("{float rm=1.-abs(normalize(normal).z);");s=s[:i]+"outgoingLight*=vec3(.90,.94,1.);"+s[i:]

r("pearl:gloss(0xfff3da,{emissive:0x8a7050,","pearl:gloss(0xffffff,{emissive:0xffffff,")

# Aeterra has two moons: the big silver one, and a smaller violet one higher up, each with its own path of light on the sea
r("sunDir=new T.Vector3(.35,.24,-.88)","sunDir=new T.Vector3(.33,.185,-.88)")
MOON2="normalize(vec3(-.25,.225,-.88))"
r(" // moon, with a soft ring"," {vec3 s2="+MOON2+";float d=dot(n,s2);c+=vec3(.52,.34,.80)*smoothstep(.985,1.,d)*.32;vec2 mp=(n-s2*d).xy*40.;c=mix(c,mix(vec3(.86,.74,.98),vec3(.68,.55,.88),smoothstep(.50,.54,ns(mp*1.9+21.))),smoothstep(.9984,.9986,d));}\n // moon, with a soft ring")
i=s.index("col=mix(col,vec3(.62,.80,.96),smoothstep(5.,38.,d)");j=s.index(";",s.index("shade)",i))+1
s=s[:j]+"{float g2=dot(normalize(vec3(Rf.x,Rf.y*.55,Rf.z)),normalize(vec3(-.25,.19,-.88)));col=mix(col,vec3(.62,.48,.92),smoothstep(8.,44.,d)*smoothstep(.9905-ga*.3,.9905+ga*.3,g2+(n3-.5)*.026)*.62*(1.-step(.5,shade)));}"+s[j:]

# ---- back hair, seen from the side: it follows the round of the skull, comes in at the nape and lies down her back, instead of hanging off the crown like a slab ----
# rest shape: first bone hidden in the crown, second high on the back of the skull, the rest down the back. RX, RZ: how far out to the side and behind at each bone
i=s.index("rest:Array.from({length:HM}");j=s.index(",p:Array.from({length:HM}",i)
s=s[:i]+"""rest:Array.from({length:HM},(_,i)=>{const RX=[.04,.154,.197,.206,.212],RZ=[.04,.146,.204,.204,.200],k=Math.min(i,4),s=Math.max(0,i-1)*HSEG*l/1.35;return new T.Vector3(...HX(x*RX[k],i?1.662-s-x*x*(i<2?.036:.018):1.768,z*RZ[k]-.044-x*x*(i?.072+.040*ease(s/.45):0)-.018*Math.max(0,s-.5)))})"""+s[j:]
# one fine strand line, like those on her front hair, runs down every panel, and rows sit closer together where the hair rounds the skull
r("hairG.setAttribute('color',new T.BufferAttribute(c,3));hairG.setIndex(ix)}","hairG.setAttribute('color',new T.BufferAttribute(c,3));{const uv=new Float32Array(hv*2);for(let n=0,o=0;n<WEFT.length;n++)for(let r=0;r<=HR;r++)for(let j=0;j<WR;j++){uv[o++]=j<WC?j/(WC-1):-1;uv[o++]=r/HR}hairG.setAttribute('uv',new T.BufferAttribute(uv,2))}hairG.setIndex(ix)}")
r("hairD=flat(0xffffff,'vec3(.82,.88,.93)',{vertexColors:true})","""hairD=flat(0xffffff,'vec3(.82,.88,.93)',{vertexColors:true},q=>{q.vertexShader='varying vec2 vH;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvH=uv;');q.fragmentShader='varying vec2 vH;\\n'+q.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 {float e=.80,c2=.40+.09*sin(vH.y*6.),l=abs(vH.x-c2)-.013*smoothstep(.06,.25,vH.y)*smoothstep(e,e-.45,vH.y),w2=fwidth(vH.x)*.8+.0004;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.33,.74,.80),(1.-smoothstep(-w2,w2,l))*step(.06,vH.y)*step(vH.y,e)*step(0.,vH.x));}`)},'back')""")
r("HR=26,","HR=28,");r("const u=r/HR,s=u*S;at(w.c","const v_=r/HR,u=v_*(.70+.30*v_),s=u*S;at(w.c")
# tips stay broad: panels keep their width almost to the end, twist less there and bend through smoother bones, so they close like cut lengths of hair and do not fray into strings
r("lay:n%2?.050:.074","lay:n%2?.044:.084");r("y=-.07*q*q*wd","y=-(.07+.34*(1-ease(u*5)))*q*q*wd");r("w.lay*Math.min(1,.35+u*3)","w.lay*Math.min(1,.30+u*9)")
r("(1-.80*ease((u-.80)/.20))","(1-.66*ease((u-.82)/.18))")
r("+.16*Math.sin(t*2.1-u*7+w.g*2.3))*fw,ct","+.16*Math.sin(t*2.1-u*7+w.g*2.3))*fw*(1-.65*ease((u-.55)/.4)),ct")
r("if(i<HM-1)q.lerp(hA,.45);","if(i<HM-1)q.lerp(hA,i>7?.62:.45);else q.lerp(hA.copy(G.s[i-1]).multiplyScalar(2).sub(G.s[i-2]),.55);")
r("if(g&&g<HG-1)q.lerp(hA,.30*Math.min(1,i/5))","if(g&&g<HG-1)q.lerp(hA,.30*Math.min(1,i/5)+.15*(i>8))")
# ---- hair ends: one soft body of hair under water instead of crumpled strings ----
# under water it used to float up into itself and fold; now it sinks very slightly at rest, so every length hangs open (it still floats while she swims)
r("wet?clamp((U.surf-.25-p.y)*1.6,-1.5,2.2)+","wet?-1.5*(1-fl_)+fl_*clamp((U.surf-.25-p.y)*1.6,-1.5,2.2)+")
# neighbouring panels follow the same wave a moment apart, so they stay lapped; the phases (w.g*...) set how far apart
r("Math.sin(t*1.15+w.ph*1.7+w.g-u*4.2)","Math.sin(t*1.15+w.g*.42-u*4.2)");r("Math.sin(t*2.1-u*7+w.g*2.3)","Math.sin(t*2.1-u*7+w.g*.8)")
r("Math.sin(u*6.0-t*1.35+w.g*.9)","Math.sin(u*6.0-t*1.35+w.g*.38)");r("Math.sin(u*10.5-t*2.0+w.g*2.1)","Math.sin(u*10.5-t*2.0+w.g*.7)")
r("Math.sin(u*5.4-t*1.2+w.g*1.35)","Math.sin(u*5.4-t*1.2+w.g*.34)")
# a panel turns gradually along its length: each row keeps some of the direction of the row above
r("hN.normalize();hB.crossVectors(hN,hT);","hN.normalize();if(r){hN.lerp(hP,.62);hN.addScaledVector(hT,-hN.dot(hT)).normalize()}hP.copy(hN);hB.crossVectors(hN,hT);")
r("const backM=new T.Matrix4(),","const hP=new T.Vector3(),backM=new T.Matrix4(),")
# rounded ends that cup toward her, so they keep their body when seen edge-on
r("(1-.66*ease((u-.82)/.18))","(1-.50*Math.pow(clamp((u-.80)/.20,0,1),2.2))")
r("cut=-Math.abs(q)*.10*ease((u-.86)/.14)","cut=-q*q*.17*ease((u-.80)/.20)")
r("(1-ease(u*5)))*q*q*wd","(1-ease(u*5))+.30*ease((u-.45)/.5))*q*q*wd")
# ---- crown: the first two bones are too few to round a skull, so the top of every panel is wrapped over it and hands over to the bones at the nape ----
# skull(): a point on the back of the head. g: which way round, s: how far along the panel, off: how far above the skull. EX, EY, EZ: size of the skull the hair lies on
r("hW.setFromMatrixColumn(body.matrixWorld,0).normalize();const ax=","""const EX=.194,EY=.217,EZ=.220,skull=(g,s,off,out)=>{const a=(g/(HG-1)-.5)*3.16,x=Math.sin(a),th=.40+Math.max(0,s)*.92,tc=Math.min(th,1.62),sn=Math.sin(tc);return out.set(...HX(x*(EX+off)*sn,1.578+(EY+off)*Math.cos(tc)-Math.max(0,th-1.62)*.21,-Math.cos(a)*(EZ+off)*sn-.030-x*x*.090*ease(th/1.5))).applyMatrix4(headM)},at0=(l,s,out)=>{at(l,s,out);return s<2.2?out.lerp(skull(l.g,s,0,hQ),1-ease((s-.9)/1.3)):out};
 hW.setFromMatrixColumn(body.matrixWorld,0).normalize();const ax=""")
for a in ("at(w.c||(w.c={g:clamp(w.g,0,HG-1.001)}),s,hA)","at(w.c,Math.min(HM-1,s+.4),hB)","at(w.c,Math.max(0,s-.4),hC)","at(L_,s,hE)","at(L_,s,hF)"): r(a,a.replace("at(","at0(",1))
r("const hP=new T.Vector3(),","const hP=new T.Vector3(),hQ=new T.Vector3(),")
# rows sit closer together over the crown, and the lap between panels opens gradually, so there is no step where they start
r("u=v_*(.70+.30*v_)","u=v_*(.52+.48*v_)");r("w.lay*Math.min(1,.30+u*9)","w.lay*(.30+.70*ease((s-.3)/1.9))")
# every point of a panel, not just its middle, lies on the skull there; roots tuck in under the front hair
r("const wd=hw*","const wr=1-ease((s-.6)/2.1),of=mix(-.004,.004+w.lay*.20,ease(s/.55))+w.lay*.45*ease((s-.8)/1.6),wd=hw*")
i=s.index("P[k++]=hA.x+hN.x*X");j=s.index("}}}",i)
s=s[:i]+"let X_=hA.x+hN.x*X+hO.x*Y+hT.x*cut,Y_=hA.y+hN.y*X+hO.y*Y+hT.y*cut,Z_=hA.z+hN.z*X+hO.z*Y+hT.z*cut;if(wr>0){skull(w.g+q*1.36,s,of+(top?.004:-.004),hQ);X_+=(hQ.x-X_)*wr;Y_+=(hQ.y-Y_)*wr;Z_+=(hQ.z-Z_)*wr}P[k++]=X_;P[k++]=Y_;P[k++]=Z_"+s[j:]
# ---- drawn shade across the long hair, as in the show's art: one crisp darker shape with a wavy top edge and hanging points, running on from panel to panel ----
r("hairD=flat(0xffffff,'vec3(.82,.88,.93)'","hairD=flat(0xffffff,'vec3(.70,.81,.88)'")
# aH: where a point sits on the whole head of hair (x: which way round, 5 is the middle of her back; y: how far down, 0 crown, about 14 the tips). Set once, nothing to work out per frame
r("hairG.setAttribute('uv',new T.BufferAttribute(uv,2))}","hairG.setAttribute('uv',new T.BufferAttribute(uv,2));const aH=new Float32Array(hv*2);let o=0;for(const w of WEFT)for(let r=0;r<=HR;r++)for(let j=0;j<WR;j++){const v_=r/HR,q=(j<WC?j:WR-1-j)/(WC-1)*2-1;aH[o++]=w.g+q*1.36;aH[o++]=v_*(.52+.48*v_)*(HM-1)*w.len}hairG.setAttribute('aH',new T.BufferAttribute(aH,2))}")
r("q.vertexShader='varying vec2 vH;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvH=uv;')","q.vertexShader='attribute vec2 aH;varying vec2 vH,vA;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvH=uv;vA=aH;')")
r("q.fragmentShader='varying vec2 vH;\\n'","q.fragmentShader='varying vec2 vH,vA;\\n'")
r(" {float e=.80,c2=",""" {float x=vA.x,k1=abs(fract(x*.235+.30)*2.-1.),k2=abs(fract(x*.41+.05)*2.-1.),
  // tp: the wavy edge the shade starts at. bt: the edge it ends at, with long points between rounded gaps
  tp=3.7+.95*sin(x*1.05+.6)+.45*sin(x*2.3+1.),bt=6.3+4.4*k1*k1*k1+2.2*k2*k2*k2;
  if(vA.y>tp&&vA.y<bt)cSh=-3.;}
 {float e=.80,c2=""")
# ---- diving, coming up, setting off: her long hair goes with her instead of being left behind and folding over ----
# CARRY: share of her rise and fall the hair takes part in at once (0: it stays where it was in the water and folds; 1: stiff). It streams back while she swims exactly as before
r(" hairAcc=Math.min(.07,hairAcc+dt);"," {const y=headM.elements[13]-hY;if(!jump&&Math.abs(y)<2)for(const G of guides)for(let i=2;i<HM;i++){const c=y*CARRY;G.p[i].y+=c;G.o[i].y+=c}hY=headM.elements[13]}\n hairAcc=Math.min(.07,hairAcc+dt);")
# BEND: how far a length may turn from one bone to the next (cosine), so it always bends in a curve and can never fold. First entries: crown and nape
r("  backM.copy(body.matrixWorld).invert();for(const G of guides)","""  for(const G of guides){const P=G.p;let ax=P[1].x-P[0].x,ay=P[1].y-P[0].y,az=P[1].z-P[0].z,al=ax*ax+ay*ay+az*az;for(let i=2;i<HM;i++){const a=P[i-1],b=P[i],c=BEND[i<4?i:4];let x=b.x-a.x,y=b.y-a.y,z=b.z-a.z;const l=x*x+y*y+z*z,q=Math.sqrt(al*l)||1e-6,d=(x*ax+y*ay+z*az)/q;
   if(d<c&&d>-.9999){const L=Math.sqrt(l),k=L/Math.sqrt(al),f=Math.sqrt((1-c*c)/(1-d*d)),g=k*(c-d*f),o=G.o[i],X=x*f+ax*g,Y=y*f+ay*g,Z=z*f+az*g;o.x+=(X-x)*.9;o.y+=(Y-y)*.9;o.z+=(Z-z)*.9;b.set(a.x+X,a.y+Y,a.z+Z);x=X;y=Y;z=Z}ax=x;ay=y;az=z;al=l}}
  {const e=M.elements,s2=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];for(const G of guides)for(let i=2;i<5;i++){const p=G.p[i],o=G.o[i],q=G.rest[i].z+NAPE[i]-((p.x-e[12])*e[8]+(p.y-e[13])*e[9]+(p.z-e[14])*e[10])/s2;if(q<0){p.x+=e[8]*q;p.y+=e[9]*q;p.z+=e[10]*q;o.x+=e[8]*q*.9;o.y+=e[9]*q*.9;o.z+=e[10]*q*.9}}}
  backM.copy(body.matrixWorld).invert();for(const G of guides)""")
# lengths well behind her back need no push out of it: skip them before the full sum (same picture, less work)
r("for(const G of guides)for(let i=3;i<HM;i++){const p=hC.copy(G.p[i]).applyMatrix4(backM),","const bE=backM.elements;for(const G of guides)for(let i=3;i<HM;i++){const g_=G.p[i];if(bE[2]*g_.x+bE[6]*g_.y+bE[10]*g_.z+bE[14]<-.286)continue;const p=hC.copy(g_).applyMatrix4(backM),")
r("for(let i=1;i<HM;i++){const a=G.p[i-1],b=G.p[i];hB.subVectors(b,a);const d=hB.length()||.001,e=(d-G.seg)/d;if(i<2)continue;if(i===2)","for(let i=2;i<HM;i++){const a=G.p[i-1],b=G.p[i];hB.subVectors(b,a);const d=hB.length()||.001,e=(d-G.seg)/d;if(i===2)")
r("hB.subVectors(b,a);const d=hB.length()||.001,mn=G.seg*1.80;if(d<mn){","hB.subVectors(b,a);const mn=G.seg*1.80,d2=hB.lengthSq();if(d2<mn*mn){const d=Math.sqrt(d2)||.001;")
# the rest shape is as long as the hair itself. It used to be a quarter shorter, so every current that lifted the hair made it buckle into a zigzag
r("Math.max(0,i-1)*HSEG*l/1.35","Math.max(0,i-1)*HSEG*l/REST");r("const HG=11,","const REST=1.1,HG=11,")
# NAPE: how far the first lengths may come forward of where they rest behind her neck. Without it they sink into the neck as her head lifts in the stroke, and a ledge shows across the back of the head
r("const hP=new T.Vector3(),hQ=","const CARRY=.8,BEND=[0,0,-.35,.55,.85],NAPE=[0,0,.04,.05,.09];let hY=0;const hP=new T.Vector3(),hQ=")
# ---- scales on her tail, drawn like everything else on her: one crisp crescent of shade under each scale, nothing modelled. The first rows fade in below the hips ----
# SC: how many scales go round. SL: their length against their width. SK: how thick the crescent is (0 none). They keep their proportions as the tail narrows, because uv.y counts lengths of the way round
r("function links(p,len)","""{const uv=tail.geometry.attributes.uv,n=29;let y=0;for(let i=0;i<=TR;i++){if(i)y+=3.55/TR/(6.28319*.90*tailR((i-.5)/TR));for(let j=0;j<n;j++)uv.setY(i*n+j,y)}}
function links(p,len)""")
# hipB: how far the tail has swung under her hips; the lower edge of the suit swings along, so it lies on the tail like cloth instead of standing off it as a cut tube
r("const suitM=flat(","const hipB={value:new T.Vector3()};\nconst suitM=flat(")
r("{blink:faceU.blink,gaze:faceU.gaze,sing:faceU.sing});q.vertexShader='varying vec3 vL;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvL=position;')","{blink:faceU.blink,gaze:faceU.gaze,sing:faceU.sing,hipB});q.vertexShader='varying vec3 vL;uniform vec3 hipB;\\n'+q.vertexShader.replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>\\n{float h=clamp((-.02-position.y)/.31,0.,1.);objectNormal=mix(objectNormal,normalize(vec3(position.x,0.,(position.z+.01)*2.)),h*h*(3.-2.*h));objectNormal.y+=3.2*sqrt(h)*dot(hipB.xz,objectNormal.xz);}').replace('#include <begin_vertex>','#include <begin_vertex>\\nvL=position;{float h=max(0.,-.02-position.y)/.34;transformed.xz+=hipB.xz*h*sqrt(h);}')")
r(" tail.set((u,v)=>{const i=Math.round(u*TR)"," {const q=spine[5];hipB.value.set(q[0],q[1],q[2]).applyMatrix4(M).applyMatrix4(tM.copy(body.matrixWorld).invert());hipB.value.z+=.01}\n tail.set((u,v)=>{const i=Math.round(u*TR)")
r("C={skin:","""SCALES=q=>{q.vertexShader='varying vec2 vT;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvT=uv;');q.fragmentShader='varying vec2 vT;\\n'+q.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 {const float SC=11.,SL=1.2,SK=.15;vec2 p=vec2(vT.x*SC,vT.y*SC/SL);float w=fwidth(p.y)*.7+.001,k=floor(p.y*2.),f=p.y-k*.5,x=fract(p.x+.5*mod(k,2.))-.5,x2=.5-abs(x),s1=SK*clamp((k-3.)/4.,0.,1.),s2=SK*clamp((k-4.)/4.,0.,1.);
 // in a crescent: past the rim of the scale above, but not past the same rim moved down by SK
 float a=length(vec2(x,f)),b=length(vec2(x,f-s1)),c=length(vec2(x2,f+.5)),d=length(vec2(x2,f+.5-s2));
 float m=max(step(.001,s1)*smoothstep(.5-w,.5+w,a)*(1.-smoothstep(.5-w,.5+w,b)),step(.001,s2)*smoothstep(.5-w,.5+w,c)*(1.-smoothstep(.5-w,.5+w,d)));
 m*=(1.-smoothstep(.16,.34,w))*(1.-smoothstep(3.7,4.3,vT.y));
 diffuseColor.rgb*=mix(vec3(1.),vec3(.86,.76,.93),m);}`)},C={skin:""")
r("tail:flat(0xffffff,'vec3(.84,.78,.93)',{vertexColors:true})","tail:flat(0xffffff,'vec3(.70,.76,.93)',{vertexColors:true},SCALES,'tail')")
r("diffuseColor.rgb=mix(vec3(.373,.804,.988),vec3(.957,.69,.878),smoothstep(-w,w,e));\n cSh","if(vL.y<-.335)discard;diffuseColor.rgb=mix(vec3(.373,.804,.988),vec3(.957,.69,.878),smoothstep(-w,w,e));\n cSh")
# ---- the long hair holds together. The bend rule turned one length and left the next where it was, which stretched it, which made the next turn bigger: each stroke the ends were torn apart, and against a rock the hair burst across the whole screen ----
# now everything below a turned length moves along with it (qx,qy,qz), and no length can be drawn out further than STRETCH times its own size, whatever pushes her
r("const l=x*x+y*y+z*z,q=Math.sqrt(al*l)||1e-6,d=(x*ax+y*ay+z*az)/q;","let l=x*x+y*y+z*z;const mxl=G.seg*STRETCH;if(l>mxl*mxl){const f=mxl/Math.sqrt(l);move(G,i,x*(f-1),y*(f-1),z*(f-1));x*=f;y*=f;z*=f;l=mxl*mxl}const q=Math.sqrt(al*l)||1e-6,d=(x*ax+y*ay+z*az)/q;")
r("o.x+=(X-x)*.9;o.y+=(Y-y)*.9;o.z+=(Z-z)*.9;b.set(a.x+X,a.y+Y,a.z+Z);x=X;y=Y;z=Z}","move(G,i,X-x,Y-y,Z-z);x=X;y=Y;z=Z}")
r("L=Math.sqrt(l),k=L/Math.sqrt(al),f=Math.sqrt((1-c*c)/(1-d*d)),g=k*(c-d*f),o=G.o[i],","L=Math.sqrt(l),k=L/Math.sqrt(al),f=Math.sqrt((1-c*c)/(1-d*d)),g=k*(c-d*f),")
r("const CARRY=.8,","const STRETCH=1.12,move=(G,i,x,y,z)=>{for(;i<HM;i++){const p=G.p[i],o=G.o[i];p.x+=x;p.y+=y;p.z+=z;o.x+=x*.9;o.y+=y*.9;o.z+=z*.9}};\nconst CARRY=.8,")
# head, waist and tail push the hair out in a set direction: waist and tail toward her back, the head along each length's own way round (G.d). Pushed out to the nearest side instead, a kick of the tail or a nod split it down the middle
r("for(const[a,b,r]of caps){hB.subVectors(b,a);","for(const[a,b,r,n_]of caps){const n=n_||G.d;hB.subVectors(b,a);")
r("const d=hB.length()||.001;if(d<r)p.copy(hC).addScaledVector(hB,r/d)}}}","const d2=hB.lengthSq();if(d2<r*r){const c=hB.dot(n),e=Math.sqrt(c*c+r*r-d2)-c;p.addScaledVector(n,e);G.o[i].addScaledVector(n,e*.8)}}}}")
r(" hA.copy(guides[0].rest[0]).applyMatrix4(headM);const jump="," hO.setFromMatrixColumn(mer.matrixWorld,0).normalize();for(let i=1;i<3;i++){const c=caps[i],n=c[3]||(c[3]=new T.Vector3());n.subVectors(c[0],c[1]).cross(hO).normalize()}\n hO.setFromMatrixColumn(headM,0).normalize();hN.subVectors(caps[0][0],caps[0][1]).cross(hO).normalize();for(const G of guides)(G.d||(G.d=new T.Vector3())).copy(hO).multiplyScalar(Math.sin(G.a)).addScaledVector(hN,Math.cos(G.a));\n hA.copy(guides[0].rest[0]).applyMatrix4(headM);const jump=")
# HOME: how firmly the hair is drawn back over the middle of her back after a turn. SIDE: the least room between neighbouring lengths, counted across her back, so they lie side by side as one sheet and never bunch into a rope
r("m*=-.060*Math.min(1,i/6);for(const G of guides)G.p[i].addScaledVector(hO,m)}","m*=-HOME*Math.min(1,i/6);for(const G of guides)G.p[i].addScaledVector(hO,m);for(let g=1;g<HG;g++){const a=guides[g-1].p[i],b=guides[g].p[i],e=SIDE-((b.x-a.x)*hO.x+(b.y-a.y)*hO.y+(b.z-a.z)*hO.z);if(e>0){a.addScaledVector(hO,-e*.14);b.addScaledVector(hO,e*.14)}}}")
r("const STRETCH=1.12,","const STRETCH=1.12,HOME=.12,SIDE=.085,")
# slow frames: she moves far between two pictures, and the hair used to take all of it in one yank. Now her way across the water (hM) is spread evenly over the hair's own small steps, never more than .26 a step
# EASY: how much faster or slower than her a length may move, in one step. A rock or the edge of the sea stops her dead; without this limit her hair flew on over her head
r(" hairAcc=Math.min(.07,hairAcc+dt);while(hairAcc>=1/60){hairStep(1/60,t);hairAcc-=1/60}",""" hairAcc=Math.min(.07,hairAcc+dt);{const mx=mer.position.x,mz=mer.position.z;let x=jump?0:mx-hM.x,z=jump?0:mz-hM.y;hM.x=mx;hM.y=mz;if(jump)hM.z=hM.w=0;hM.z+=x;hM.w+=z;
  const n=Math.floor(hairAcc*60+1e-6);if(n){const f=Math.min(1/n,.26/(Math.hypot(hM.z,hM.w)||1));hM.z*=f;hM.w*=f}
  for(const G of guides)for(let i=2;i<HM;i++){const p=G.p[i],o=G.o[i];p.x+=x;p.z+=z;o.x+=x;o.z+=z}
  for(let k=0;k<n;k++){const X=hM.z,Z=hM.w;for(const G of guides)for(let i=2;i<HM;i++){const p=G.p[i],o=G.o[i],a=p.x-o.x-X,c=p.z-o.z-Z,l=Math.sqrt(a*a+c*c);p.x-=X;p.z-=Z;o.x-=X;o.z-=Z;if(l>EASY){const q=1-EASY/l;o.x+=a*q;o.z+=c*q}}hairStep(1/60,t);hairAcc-=1/60}
  if(n)hM.z=hM.w=0}""")
r("const STRETCH=1.12,","const hM=new T.Vector4(),EASY=.08,STRETCH=1.12,")
# ---- tail fins, drawn like the rest of her: one wide pale web instead of striped leaves. Her tail's pink runs out into it in long points, one along each fold, and a fine line follows the fold toward the edge ----
# FPT: where the pink ends between the folds and how much further its points reach (0 root, 1 edge)
i=s.index("const RN=44,FP=5");j=s.index("// ---------- Tail: a simulated spine")
s=s[:i]+"""const RN=34,FP=5,FW=.98,FE=.36,FS=.075,FB=.20,FR=.17,VS=[];for(let k=0;k<FP;k++)for(const f of[0,.03,.12,.29,.5,.71,.88,.97])VS.push((k+f)/FP);VS.push(1);
const ribs=[-1,1].map(s=>{const n=VS.length-1,o=sheet(RN,n,null,C.rib,fluke,null,VS),uv=o.geometry.attributes.uv;for(let i=0;i<uv.count;i++)uv.setX(i,VS[i%(n+1)]);return{s,o}});
"""+s[j:]
r("rib:flat(0xffffff,'vec3(.93,.88,.97)',{vertexColors:true})","rib:flat(0xf9d6ee,'vec3(.86,.80,.95)',{},WEB,'rib')")
r("const SCALES=q=>","""const WEB=q=>{q.vertexShader='varying vec2 vT;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvT=uv;');q.fragmentShader='varying vec2 vT;\\n'+q.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 {const vec2 FPT=vec2(.24,.34);float x=vT.x*5.,f=abs(fract(x+.5)-.5),e=min(x,5.-x),y=vT.y,w=fwidth(y)+.002,k=1.-smoothstep(0.,.5,f);
 float m=1.-smoothstep(-w,w,y-FPT.x-FPT.y*k*k);
 float t=.040*(1.-smoothstep(.45,.93,y)),wx=fwidth(x)+.002;m=max(m,(1.-smoothstep(t-wx*.7,t+wx*.7,f))*step(.5,e)*min(1.,t/wx*1.4));
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.957,.69,.878),m);}`)};
const SCALES=q=>""")
# ---- long hair: slim, close to skull, nape and back (Lauren: too much volume behind) ----
r("RX=[.04,.154,.197,.206,.212],RZ=[.04,.146,.204,.204,.200]","RX=[.04,.150,.182,.170,.158],RZ=[.04,.140,.182,.160,.146]")
r("lay:n%2?.044:.084,","lay:n%2?.020:.042,");r("SIDE=.085","SIDE=.056")
r("mx=.160-i*.002,mn=.100-i*.0015","mx=.112-i*.002,mn=.064-i*.0012")
r("hw=clamp(hw,.150+.03*u,.30)","hw=clamp(hw,.112+.012*u,.205)")
r("(.052+.070*Math.sin(u*5.4","(.026+.042*Math.sin(u*5.4")
r("new T.Vector3(),.335]","new T.Vector3(),.270]")
# rocks know their outline, so she stops at the stone and not inside it
r("const q={x,z,r,g};rocks.push(q);return q}","const q={x,z,r,g,w:new Float32Array(32)};{const p=g.children[0].geometry.attributes.position,c=Math.cos(g.rotation.y),s=Math.sin(g.rotation.y);for(let i=0;i<p.count;i++){const y=p.getY(i);if(y<-2.6||y>3)continue;const X=p.getX(i)*c+p.getZ(i)*s,Z=-p.getX(i)*s+p.getZ(i)*c,k=Math.round((Math.atan2(X,Z)/6.28319+1)*32)%32,d=Math.hypot(X,Z);for(const e of[-1,0,1]){const n=(k+e+32)%32;if(d>q.w[n])q.w[n]=d}}}rocks.push(q);return q}")

# ---- long hair colour: calm and even (Lauren: the texture on the back looked odd). Coloured as one sheet: every point is painted by where it
# lies across her back, not by which panel it belongs to, so crossing panels never show ragged seams. Four slim, tapering partings, nothing else
i=s.index(" {float x=vA.x,k1=abs(fract(");j=s.index("`)},'back')",i)
s=s[:i]+""" fW=1.;fQ=1.;fR=0.;
 {float x=vA.x,y=vA.y,w=fwidth(x)*.8+.0006,g=0.;
 for(int i=0;i<4;i++){float f=float(i),x0=(f-1.5)*.118+(mod(f,2.)-.5)*.022,wd=.0125*smoothstep(1.2+f*.35,4.5,y)*(1.-smoothstep(8.6+mod(f*2.,3.)*1.2,13.2,y));g=max(g,(1.-smoothstep(wd-w,wd+w,abs(x-x0-.018*sin(y*.55+f*1.9))))*step(.0012,wd));}
 diffuseColor.rgb*=mix(vec3(1.),vec3(.79,.91,.94),max(step(vH.x,-.001),g));}"""+s[j:]
r("k.set(w.top?(n%2?0x83f3e1:0x8dfde9):0x7be6de)","k.set(0x8dfde9)")
r("hairG.setAttribute('aH',new T.BufferAttribute(aH,2))","hairG.setAttribute('aH',new T.BufferAttribute(aH,2).setUsage(T.DynamicDrawUsage))")
i=s.index("const P=hp,L_=");s=s[:i]+"const hAt=hairG.attributes.aH,hU=hAt.array,mid=guides[5].s;let kh=0;"+s[i:]
r("P[k++]=X_;P[k++]=Y_;P[k++]=Z_}}}","if(!j){const e=Math.min(HM-1.001,s),i0=e|0,f0=e-i0,A0=mid[i0],B0=mid[i0+1];hB.set(A0.x+(B0.x-A0.x)*f0,A0.y+(B0.y-A0.y)*f0,A0.z+(B0.z-A0.z)*f0)}hU[kh++]=(X_-hB.x)*hW.x+(Y_-hB.y)*hW.y+(Z_-hB.z)*hW.z;hU[kh++]=s;P[k++]=X_;P[k++]=Y_;P[k++]=Z_}}}")
r("hairG.attributes.position.needsUpdate=true;","hairG.attributes.position.needsUpdate=true;hAt.needsUpdate=true;")

# ---- long hair ends: from the waist down the panels run together into one sheet, with one cut edge in a few broad, soft points, as in the show's drawing. ----
# Each panel used to twist, narrow and end by itself, so from the side and three-quarter the ends parted into a fringe of thin points.
# hem(): how long the hair is (1: full length) counted across her back, g from 0 to 10. ws: where the panels turn into the sheet
r("const at=(l,s,out)=>{const g=l.g|0","const hem=g=>.965-.0036*(g-5)*(g-5)+.016*Math.cos((g-4.4)*1.75),drift=(p,g,u,fw,sw_)=>p.addScaledVector(hN,(Math.sin(u*6.0-t*1.35+g*.38)*.095+Math.sin(u*10.5-t*2.0+g*.7)*.030)*Math.pow(u,1.1)*fw).addScaledVector(hW,sw_).addScaledVector(hO,(.026+.042*Math.sin(u*5.4-t*1.2+g*.34))*u*fw);\n const at=(l,s,out)=>{const g=l.g|0")
i=s.index("hA.addScaledVector(hO,w.lay*(.30");j=s.index("\n",i)
s=s[:i]+"""const sw_=(Math.sin(u*4.6-t*1.05)*.150+Math.sin(u*2.4-t*.62)*.060)*u*(.55+.45*fw),lay_=w.lay*(.30+.70*ease((s-.3)/1.9));drift(hA,w.g,u,fw,sw_).addScaledVector(hO,lay_);if(ws>0){drift(hE,w.g-gl,u,fw,sw_).addScaledVector(hO,lay_);drift(hF,w.g+gr,u,fw,sw_).addScaledVector(hO,lay_)}"""+s[j:]
r("*(1-.50*Math.pow(clamp((u-.80)/.20,0,1),2.2));",",ke=ease((u-.50)/.50)*(HM-1)*HSEG*.93;")
r("cut=-q*q*.17*ease((u-.80)/.20);","cut=ke*w.h[top?j:WR-1-j];")
r("if(wr>0){skull(w.g+q","if(ws>0){const W=w.k[top?j:WR-1-j],A=W[0],B=W[1],D=W[2],o_=top?.0055:-.0055,mx_=hw*W[3];X_+=(hE.x*A+hA.x*B+hF.x*D+hN.x*mx_+hO.x*o_+hT.x*cut-X_)*ws;Y_+=(hE.y*A+hA.y*B+hF.y*D+hN.y*mx_+hO.y*o_+hT.y*cut-Y_)*ws;Z_+=(hE.z*A+hA.z*B+hF.z*D+hN.z*mx_+hO.z*o_+hT.z*cut-Z_)*ws}if(wr>0){skull(w.g+q")
r("sp:1.02,","sp:1.36,");r("sp:1.05,","sp:1.36,");r("*.5*(2*w.sp/Math.max(.6,gl+gr))","*(1.03/Math.max(.6,gl+gr))")
# where the sheet has taken over completely the panel's own shape is not worked out at all
r("const S=(HM-1)*w.len;for(let r=0","w.h||(w.h=Array.from({length:WC},(_,j)=>hem(w.g+(j/(WC-1)*2-1)*1.36)-(w.top?0:.07)-w.len),w.k=w.h.map((_,j)=>{const e=(j/(WC-1)*2-1)*1.36,L=w.g-clamp(w.g-w.sp,0,HG-1.001),R=clamp(w.g+w.sp,0,HG-1.001)-w.g,a=clamp(e,-L,R);return[(a-R)*a/(L*(L+R)),(a+L)*(R-a)/(L*R),(a+L)*a/(R*(L+R)),(e-a)*.8]}));const S=(HM-1)*w.len;for(let r=0")
r("tw=u*(.46*Math.sin","tw=ws>=1?0:u*(.46*Math.sin");r("const fw=1-.45","const ws=ease((u-.13)/.24),fw=1-.45")
i=s.index("let X_=hA.x+hN.x*X");j=s.index("if(ws>0){const W=",i);s=s[:i]+"let X_=0,Y_=0,Z_=0;if(ws<1){"+s[i+4:j].rstrip().rstrip(';').replace(',Y_=',';Y_=').replace(',Z_=',';Z_=')+"}"+s[j:]
# same curve as before, written out per axis instead of looping over names: it runs 1,600 times a frame and pays for the sheet
i=s.index("for(const k of['x','y','z']){const a=A[a0][k]*w0");j=s.index("return out};",i)
s=s[:i]+"const f1=1-f,w0_=w0*f1,w1_=w1*f1,w2_=w2*f1,w3_=w3*f1,v0=w0*f,v1=w1*f,v2=w2*f,v3=w3*f,a=A[a0],b=A[i],c=A[i+1],d=A[a3],e=B[a0],p=B[i],q=B[i+1],r=B[a3];"+"".join("out.%s=a.%s*w0_+b.%s*w1_+c.%s*w2_+d.%s*w3_+e.%s*v0+p.%s*v1+q.%s*v2+r.%s*v3;"%((k,)*9) for k in"xyz")+s[j:]

# ---- long hair from the side: a slow S instead of a straight blade. The whole sheet curves away from her back and in again, and the curve travels down to the ends. ----
# WAVE: how far it stands off on average, how deep the curve is (treading water), curves per length, speed. All panels share it, so nothing opens between them and the hair gets no wider or thicker
r("const hem=g=>","const WAVE=[.15,.17,7.0,1.1],WT=new Float64Array(80),hem=g=>")
r("hW.setFromMatrixColumn(body.matrixWorld,0).normalize();const ax=","hW.setFromMatrixColumn(body.matrixWorld,0).normalize();hZ.setFromMatrixColumn(body.matrixWorld,2).normalize();const fz=1-.45*Math.min(1,me.v/9);for(let i=0;i<WT.length;i++){const v=i/64;WT[i]=v>.18?-ease((v-.18)/.40)*(.55+.75*v)*(WAVE[0]+WAVE[1]*Math.sin(v*WAVE[2]-t*WAVE[3]))*fz:0}const zx=hZ.x,zy=hZ.y,zz=hZ.z,kv=64/(HM-1),kc=kv/(HSEG*.93);const ax=")
r("backM=new T.Matrix4(),hW=new T.Vector3();","backM=new T.Matrix4(),hW=new T.Vector3(),hZ=new T.Vector3();")
# WT: the curve at 64 steps down the hair, worked out once a frame. Looked up per point, counted along the hair up to where the point really lies (cut included): taken per panel, the ends come apart into a fringe
r("if(wr>0){skull(w.g+q","{const v=s*kv+cut*kc;if(v>11){const i=v|0,e=WT[i]+(WT[i+1]-WT[i])*(v-i);X_+=zx*e;Y_+=zy*e;Z_+=zz*e}}if(wr>0){skull(w.g+q")

# ---- long hair ends, one surface: from the shoulders down every panel reads its points from one table (hsP), worked out once a frame. ----
# Each panel used to work out the sheet for itself, with its own sway, curve and straight extension, so the edges never quite met: splinters, nicks and dog-ears at the tip.
# Row: half a hair length each. Column: the guide strands. FIT: how far a row is pulled onto one plain curve across her back. LEAF: how much the sheet draws in toward the tip
r("hem=g=>.965-.0036*(g-5)*(g-5)+.016*Math.cos((g-4.4)*1.75),","hem=g=>.975-HEM*(g-5)*(g-5),")
r("const P=hp,L_={g:0},hE=new T.Vector3(),hF=new T.Vector3();",r"""const hE=new T.Vector3(),hF=new T.Vector3();{const L={g:0},D=HG*(HG*HG-1)/12,m2=(HG*HG-1)/12;let q2=0;for(let g=0;g<HG;g++){const y=(g-5)*(g-5)-m2;q2+=y*y}
  for(let i=2;i<hsR;i++){const s=i/2,v=s/(HM-1),o=i*HG*3,k=FIT*ease((v-.16)/.40);let ax_=0,ay_=0,az_=0,bx=0,by=0,bz=0,cx=0,cy=0,cz=0;
   for(let g=0;g<HG;g++){L.g=Math.min(g,HG-1.001);at0(L,s,hE);const j=o+g*3,x=g-5,y=x*x-m2;hsP[j]=hE.x;hsP[j+1]=hE.y;hsP[j+2]=hE.z;ax_+=hE.x;ay_+=hE.y;az_+=hE.z;bx+=hE.x*x;by+=hE.y*x;bz+=hE.z*x;cx+=hE.x*y;cy+=hE.y*y;cz+=hE.z*y}
   ax_/=HG;ay_/=HG;az_/=HG;bx/=D;by/=D;bz/=D;cx/=q2;cy/=q2;cz/=q2;
   hC.set(ax_-hsM.x,ay_-hsM.y,az_-hsM.z);if(i<3)hC.setFromMatrixColumn(headM,1).negate();hsM.set(ax_,ay_,az_);hC.normalize();hT.set(bx,by,bz);hT.addScaledVector(hC,-hT.dot(hC)).normalize();hB.crossVectors(hT,hC);
   if(i<3)hF.subVectors(hsM,ax);if(hB.dot(hF)<0)hB.negate();hF.copy(hB);hsN[i*3]=hB.x;hsN[i*3+1]=hB.y;hsN[i*3+2]=hB.z;hsT[i*3]=hT.x;hsT[i*3+1]=hT.y;hsT[i*3+2]=hT.z;
   const sw=(Math.sin(v*4.6-t*1.05)*.150+Math.sin(v*2.4-t*.62)*.060)*v*(.55+.45*fz),vp=Math.pow(v,1.1)*fz,e=WT[Math.min(79,Math.round(v*64))];
   for(let g=0;g<HG;g++){const j=o+g*3,x=g-5,y=x*x-m2,n=(Math.sin(v*6-t*1.35+1.9+x*SPAN)*.095+Math.sin(v*10.5-t*2+3.5+x*SPAN)*.030)*vp,u_=(.026+.042*Math.sin(v*5.4-t*1.2+1.7+x*SPAN))*v*fz;
    hsP[j]+=(ax_+bx*x+cx*y-hsP[j])*k+hT.x*n+hB.x*u_+hW.x*sw+hZ.x*e;hsP[j+1]+=(ay_+by*x+cy*y-hsP[j+1])*k+hT.y*n+hB.y*u_+hW.y*sw+hZ.y*e;hsP[j+2]+=(az_+bz*x+cz*y-hsP[j+2])*k+hT.z*n+hB.z*u_+hW.z*sw+hZ.z*e}}}
 const P=hp,L_={g:0};""")
r("const WAVE=[","const FIT=.9,LEAF=.20,HEM=.0022,SPAN=.10,WAVE=[")
r("const hP=new T.Vector3(),hQ","const hsR=2*HM-1,hsP=new Float64Array(hsR*HG*3),hsN=new Float64Array(hsR*3),hsT=new Float64Array(hsR*3),hsM=new T.Vector3();const hP=new T.Vector3(),hQ")
# rows that lie wholly in the sheet need nothing of their own
r("u=v_*(.52+.48*v_),s=u*S;at0(w.c||","u=v_*(.52+.48*v_),s=u*S,ws=ease((u-.13)/.24),ke=ease((u-.50)/.50)*(HM-1),lay_=w.lay*(.30+.70*ease((s-.3)/1.9))*(1-.6*ke/(HM-1));let hw=0,ct=1,st_=0,wr=0,wd=0,of=0;if(ws<1){at0(w.c||")
i=s.index("const ws=ease((u-.13)/.24),fw=1-.45");j=s.index("for(let j=0;j<WR;j++){const top=j<WC,q=",i)
s=s[:i]+"""const fw=fz,tw=u*(.46*Math.sin(t*1.15+w.g*.42-u*4.2)+.16*Math.sin(t*2.1-u*7+w.g*.8))*fw;ct=Math.cos(tw);st_=Math.sin(tw);drift(hA,w.g,u,fw,(Math.sin(u*4.6-t*1.05)*.150+Math.sin(u*2.4-t*.62)*.060)*u*(.55+.45*fw)).addScaledVector(hO,lay_);
   wr=1-ease((s-.6)/2.1);of=mix(-.004,.004+w.lay*.20,ease(s/.55))+w.lay*.45*ease((s-.8)/1.6);wd=hw*Math.min(1,.70+u*1.6)}
   """+s[j:]
r("let hw=hN.length()","hw=hN.length()")
r("cut=ke*w.h[top?j:WR-1-j];","c_=top?j:WR-1-j,cut=ke*w.h[c_];")
i=s.index("let X_=0,Y_=0,Z_=0;if(ws<1){");j=s.index("if(wr>0){skull(w.g+q",i)
s=s[:i]+"""let X_=0,Y_=0,Z_=0;if(ws<1){X_=hA.x+hN.x*X+hO.x*Y;Y_=hA.y+hN.y*X+hO.y*Y;Z_=hA.z+hN.z*X+hO.z*Y}
    if(ws>0){const y=clamp((s+cut)*2,2,hsR-1.001),i=y|0,f=y-i,v=y/2/(HM-1),e=(w.g+q*1.36-5)*(1-LEAF*ease((v-.62)/.36)),a=clamp(e+5,0,HG-1.001),g=a|0,h=a-g,A=(i*HG+g)*3,B=A+HG*3,m0=(1-f)*(1-h),m1=(1-f)*h,m2=f*(1-h),m3=f*h,m=(e+5-a)*(.09+.01*v),o=lay_+(top?.0055:-.0055),n=i*3;
     X_+=(hsP[A]*m0+hsP[A+3]*m1+hsP[B]*m2+hsP[B+3]*m3+hsT[n]*m+hsN[n]*o-X_)*ws;Y_+=(hsP[A+1]*m0+hsP[A+4]*m1+hsP[B+1]*m2+hsP[B+4]*m3+hsT[n+1]*m+hsN[n+1]*o-Y_)*ws;Z_+=(hsP[A+2]*m0+hsP[A+5]*m1+hsP[B+2]*m2+hsP[B+5]*m3+hsT[n+2]*m+hsN[n+2]*o-Z_)*ws}"""+s[j:]

# ---- long hair cups round her back and turns a little: hanging flat and square to her back it was a thin cord from exactly the side. A sheet that is only turned is a cord from some other angle; a cupped one is from none. ----
# CUP: how far the sheet bends round from edge to edge (radians), how far down that starts, over what length, how much more toward the ends. TURN: how far the whole sheet turns on its length, how much that comes and goes, turns per length, speed, how much of the turn it takes from her sway is taken out again (without: at some moments the two cancel and the tip is a cord)
# OFF: how far it steps away from her back for either, so that its edges stay clear of her. It gets no wider or thicker
r("const FIT=.9,","const CUP=[2.1,.16,.34,.4],TURN=[.28,.10,3.2,.8,.8],OFF=[.55,.7],FIT=.9,")
r("+hB.z*u_+hW.z*sw+hZ.z*e}}}","""+hB.z*u_+hW.z*sw+hZ.z*e}
   const gw=Math.sqrt(bx*bx+by*by+bz*bz),kr=ease((v-CUP[1])/CUP[2]);hsW[i]=gw;hsK[i*2]=hsK[i*2+1]=0;
   if(kr>0){const lo=ease((v-.5)/.5),tn=kr*((TURN[0]*(1+.4*lo)+TURN[1]*Math.sin(v*TURN[2]-t*TURN[3]))*fz*fz+Math.asin(clamp(hT.x*zx+hT.y*zy+hT.z*zz,-.7,.7))*TURN[4]),ka=CUP[0]*(1+CUP[3]*lo)*kr*fz/10,rr=gw/ka,sg=rr*(1-Math.cos(ka*5)),c=Math.cos(tn),q=Math.sin(tn),E_=-gw*5*q*OFF[1]-sg*OFF[0],n=i*3;
    let mx=0,my=0,mz=0;for(let j=o;j<o+HG*3;j+=3){mx+=hsP[j];my+=hsP[j+1];mz+=hsP[j+2]}mx/=HG;my/=HG;mz/=HG;
    for(let g=0;g<HG;g++){const j=o+g*3,x=g-5,X=hsP[j]-mx,Y=hsP[j+1]-my,Z=hsP[j+2]-mz,a0=X*hT.x+Y*hT.y+Z*hT.z,b0=X*hB.x+Y*hB.y+Z*hB.z,a=a0+rr*Math.sin(ka*x)-gw*x,b=b0*(1-kr)+rr*(Math.cos(ka*x)-1)+sg*.36,d=a*c-b*q-a0,f=a*q+b*c-b0;hsP[j]+=hT.x*d+hB.x*f+zx*E_;hsP[j+1]+=hT.y*d+hB.y*f+zy*E_;hsP[j+2]+=hT.z*d+hB.z*f+zz*E_}
    hsT[n]=hT.x*c+hB.x*q;hsT[n+1]=hT.y*c+hB.y*q;hsT[n+2]=hT.z*c+hB.z*q;hsN[n]=hB.x*c-hT.x*q;hsN[n+1]=hB.y*c-hT.y*q;hsN[n+2]=hB.z*c-hT.z*q;hsK[i*2]=ka;hsK[i*2+1]=kr}}}""")
r("hsM=new T.Vector3();","hsM=new T.Vector3(),hsW=new Float64Array(hsR),hsK=new Float64Array(hsR*2);")
# ---- the cup stands square to the hair as it really hangs. The frame of each row was measured before wave and sway were added, up to 25 degrees off, so at some moments the cup leaned along the hair, lay flat and the lower half was a cord again ----
r("const sw=(Math.sin(v*4.6-t*1.05)*.150+Math.sin(v*2.4-t*.62)*.060)*v*(.55+.45*fz),vp=Math.pow(v,1.1)*fz,e=WT[Math.min(79,Math.round(v*64))];","const vp=Math.pow(v,1.1)*fz;")
r("hC.set(ax_-hsM.x,ay_-hsM.y,az_-hsM.z);if(i<3)hC.setFromMatrixColumn(headM,1).negate();hsM.set(ax_,ay_,az_);","const sw=(Math.sin(v*4.6-t*1.05)*.150+Math.sin(v*2.4-t*.62)*.060)*v*(.55+.45*fz),e=WT[Math.min(79,Math.round(v*64))],qx=ax_+hW.x*sw+zx*e,qy=ay_+hW.y*sw+zy*e,qz=az_+hW.z*sw+zz*e;hC.set(qx-hsM.x,qy-hsM.y,qz-hsM.z);if(i<3)hC.setFromMatrixColumn(headM,1).negate();hsM.set(qx,qy,qz);")
# LEVEL: seen across her back the outer lengths ended up to a third of a unit higher than the middle ones, so together with the cut (HEM) the hair ran out in one long point. How much of that is taken back, from where on, over what length
r("const CUP=[2.1","const LEVEL=[.8,.35,.5],CUP=[2.1")
r("const gw=Math.sqrt(bx*bx+by*by+bz*bz)","const lv=(cx*hC.x+cy*hC.y+cz*hC.z)*k*LEVEL[0]*ease((v-LEVEL[1])/LEVEL[2]);if(lv!==0)for(let g=0;g<HG;g++){const j=o+g*3,y=((g-5)*(g-5)-m2)*lv;hsP[j]-=hC.x*y;hsP[j+1]-=hC.y*y;hsP[j+2]-=hC.z*y}\n   const gw=Math.sqrt(bx*bx+by*by+bz*bz)")
# its partings are painted by place across the sheet itself, so they bend and turn with it. The panels are layered along the bend (C_, S_): layered straight back, the dark lining broke through in scribbles
r("let X_=0,Y_=0,Z_=0;if(ws<1){","let X_=0,Y_=0,Z_=0,U_=0;if(ws<1){")
r("m=(e+5-a)*(.09+.01*v),o=lay_+(top?.0055:-.0055),n=i*3;","m_=(e+5-a)*(.09+.01*v),n=i*3,w_=hsK[i*2]*(a-5),C_=Math.cos(w_),S_=Math.sin(w_),o_=lay_+(top?.0055+.003*hsK[i*2+1]:-.0055-.003*hsK[i*2+1]),m=m_*C_+o_*S_,o=o_*C_-m_*S_;U_=(a-5)*hsW[i]+m_;")
r("hU[kh++]=(X_-hB.x)*hW.x+(Y_-hB.y)*hW.y+(Z_-hB.z)*hW.z;","hU[kh++]=ws<1?((X_-hB.x)*hW.x+(Y_-hB.y)*hW.y+(Z_-hB.z)*hW.z)*(1-ws)+U_*ws:U_;")

# ---- one line of shade from bodice over the hips into the tail. Bodice, hips and tail are three meshes, each with its own light, and at the belt and at the lower edge of the suit the shade jumped sideways in a step ----
# girth: how far a point of her waist or hips is turned to the light, from one plain column (GA half as wide, GB half as deep, GC its middle, front to back) that takes over the tail's own section and
# direction (tX, tZ: the ring of the tail that lies under the edge of the suit) on the way down. lB is her key light as seen from her hips, lC from her chest
# round_: the same for a point given by where it lies round her (x: side, y: front) and how high (y), which is all the tail needs
GIRTH=r"""uniform vec3 lB,tX,tZ;float low_(float y){return smoothstep(-.52,.25,-y);}
 float round_(vec2 q,float y,vec3 lc){float w=low_(y);vec3 n=q.x*mix(vec3(1.,0.,0.),tX,w)+q.y*mix(1.,1.54,w)*mix(vec3(0.,0.,1.),tZ,w);
 return .12+(dot(normalize(n),normalize(mix(lB,lc,smoothstep(.36,.62,y))))-.12)*4.;}
 float girth(vec3 p,vec3 lc){float k=smoothstep(-.05,.55,p.y),w=low_(p.y),
 GA=mix(.307,.158,smoothstep(-.02,.47,p.y))+.013*smoothstep(.52,.66,p.y)+.051*smoothstep(.66,.83,p.y),GB=mix(.200,.120,k),GC=mix(-.012,-.035,k);
 vec2 d=vec2(p.x,p.z-GC),q=vec2(dot(d,mix(vec2(1.,0.),tX.xz,w))/GA,dot(d,mix(vec2(0.,1.),tZ.xz,w))/GB);
 // above the belt: the same plain round column as the bodice over it (WAIST in model.js), told from how far to the side a point lies
 float s=clamp(p.x/GA,-.985,.985);return round_(mix(q,vec2(s*.9,sqrt(1.-s*s)*clamp((p.z+.045)/.045,-1.,1.)),k*smoothstep(.0,.12,p.z)),p.y,lc);}
"""
r("const hipB={value:new T.Vector3()};","const hipB={value:new T.Vector3()},hipL={lB:{value:new T.Vector3(-.5,.6,.62)},tX:{value:new T.Vector3(1,0,0)},tZ:{value:new T.Vector3(0,0,1)}},GIRTH=`"+GIRTH+"`;")
r("sing:faceU.sing,hipB});","sing:faceU.sing,hipB,lC:faceU.lC},hipL);")
r("q.fragmentShader='varying vec3 vL;uniform float blink,sing;","q.fragmentShader='varying vec3 vL;uniform vec3 lC;'+GIRTH+'uniform float blink,sing;")
r("if(vL.y<-.335)discard;","if(vL.y<-.335)discard;fQ=girth(vL,lC);fW=1.;fR=0.;")
r("lA:faceU.lA,rb:faceU.rb});q.fragmentShader='varying vec3 vL,vM;uniform vec3 lH,lC,lA[4];","lA:faceU.lA,rb:faceU.rb},hipL);q.fragmentShader='varying vec3 vL,vM;uniform vec3 lH,lC,lA[4];'+GIRTH+'")
r(" // Her arms: a plain round limb from"," {float wl=(1.-smoothstep(.58,.92,cy))*step(p.x,.26);if(wl>0.&&av<1.){float k=fW*(1.-wl);fQ=(fQ*k+min(girth(vL,lC),.45)*wl)/(k+wl);fW=k+wl;}}\n // Her arms: a plain round limb from")
r("bodyM.castShadow=true;","bodyM.castShadow=true;const bodyL=(r_,s_,c_)=>{const K=hipL.lB.value.set(-.50,.60,.62).transformDirection(c_.matrixWorld);faceU.lC.value.copy(K).transformDirection(tMb.copy(chestG.matrixWorld).invert());K.transformDirection(tMb.copy(body.matrixWorld).invert())};bodyM.onBeforeRender=bodyL;")
r("const hipB={","const tMb=new T.Matrix4(),hipB={")
# whichever of the three is drawn first sets the light for this very picture (set by one of them only, the others would be a picture behind)
r("faceU.lC.value.transformDirection(iM.copy(chestG.matrixWorld).invert());","bodyL(r_,s_,cam_);")
r("tail=sheet(TR,28,null,C.tail,mer);","tail=sheet(TR,28,null,C.tail,mer);tail.onBeforeRender=bodyL;")
# first and last point of each ring are the same place: one light for both, or the crisp edge breaks along the middle of her tail
r(" fluke.position.set(0,0,0);"," {const n=tail.geometry.attributes.normal.array;for(let i=0;i<=TR;i++){const a=i*87,b=a+84;for(let k=0;k<3;k++)n[a+k]=n[b+k]=n[a+k]+n[b+k]}}\n fluke.position.set(0,0,0);")
r(".applyMatrix4(tM.copy(body.matrixWorld).invert());hipB.value.z+=.01}",".applyMatrix4(tM.copy(body.matrixWorld).invert());hipB.value.z+=.01;const e=rings[5];hipL.tX.value.set(e[3],e[4],e[5]).transformDirection(M).transformDirection(tM);hipL.tZ.value.set(-e[6],-e[7],-e[8]).transformDirection(M).transformDirection(tM)}")
# her tail in the same flat colour with the same crisp edge, and no darker rim, so nothing changes at the edge of the suit
r("float w=fwidth(p.y)*.7+.001,k=floor(p.y*2.)","""float w=fwidth(p.y)*.7+.001;fR=0.;fW=1.;fQ=.12+(dot(normalize(vNormal)*(gl_FrontFacing?1.:-1.),vec3(-.50,.60,.62))-.12)*4.;
 // where it comes out of the suit it takes the suit's own light, and hands over to its own shape further down
 if(vT.y<.62)fQ=mix(round_(vec2(-sin(vT.x*6.28319),cos(vT.x*6.28319)),-.03-1.54*vT.y,lB),fQ,smoothstep(.22,.62,vT.y));float k=floor(p.y*2.)""")
r("const SCALES=q=>{q.vertexShader='varying vec2 vT;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvT=uv;');q.fragmentShader='varying vec2 vT;\\n'","const SCALES=q=>{Object.assign(q.uniforms,hipL);q.vertexShader='varying vec2 vT;\\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvT=uv;');q.fragmentShader='varying vec2 vT;\\n'+GIRTH")

# ---- scales up to the pearl belt. They used to start in the middle of her thighs, so belt and tail were parted by a blank pink sack: the tail now begins where the belt lies, on hips and bodice alike ----
# scl_: the scales themselves, for tail, hips and bodice. T: x how far round, y how far down, in lengths of the way round (0 where the tail starts inside the suit, less than 0 above it). k is the row, RISE the first row that shows and over how many they grow to full thickness
# hips_: a point of hips or bodice as such a place (the tail's own axes tX, tZ again, so the rows meet at the edge of the suit); 1.5 keeps the scales in proportion where her waist narrows. The last line is the line of the belt (BY, BA in model.js)
# the same, so that at the edge of the suit every scale goes on where the tail's own begins, however the tail swings: there the place is read off the ring of the tail that lies under it (hC its middle, tY along the tail in lengths of the way round, tK how it bends there, hV how far down it is; .653 how much flatter than wide)
# FLUSH: the last stretch of the suit is laid onto that ring too, a hair outside it, so there is no step and nothing shows past its edge from the side (hR: how wide the ring is)
SCL=r"""uniform vec3 hipB,hC,tY,tK;uniform float hV;
 float scl_(vec2 T){const float SC=11.,SL=1.2,SK=.15;const vec2 RISE=vec2(-6.,4.);vec2 p=vec2(T.x*SC,T.y*SC/SL);float w=fwidth(p.y)*.7+.001,k=floor(p.y*2.),f=p.y-k*.5,x=fract(p.x+.5*mod(k,2.))-.5,x2=.5-abs(x),
 s1=SK*clamp((k-RISE.x)/RISE.y,0.,1.),s2=SK*clamp((k-1.-RISE.x)/RISE.y,0.,1.);
 // in a crescent: past the rim of the scale above, but not past the same rim moved down by SK
 float a=length(vec2(x,f)),b=length(vec2(x,f-s1)),c=length(vec2(x2,f+.5)),d=length(vec2(x2,f+.5-s2));
 return max(step(.001,s1)*smoothstep(.5-w,.5+w,a)*(1.-smoothstep(.5-w,.5+w,b)),step(.001,s2)*smoothstep(.5-w,.5+w,c)*(1.-smoothstep(.5-w,.5+w,d)))*(1.-smoothstep(.16,.34,w));}
 float hips_(vec3 p){if(p.y>.50)return 0.;float w=low_(p.y),k=smoothstep(-.05,.55,p.y),GA=mix(.307,.158,smoothstep(-.02,.47,p.y)),GB=mix(.200,.120,k),h=p.y+.03;
 vec2 d=vec2(p.x,p.z-mix(-.012,-.035,k)),q=vec2(dot(d,mix(vec2(1.,0.),tX.xz,w))/GA,dot(d,mix(vec2(0.,1.),tZ.xz,w))/GB);
 float e=max(0.,-.02-p.y)/.34,W=smoothstep(-.12,.16,-p.y);vec3 P=vec3(p.x+hipB.x*e*sqrt(e),p.y,p.z+hipB.z*e*sqrt(e))-hC;
 q=mix(normalize(q),normalize(vec2(dot(P,tX),dot(P,tZ)/.653)),W);
 return scl_(vec2(atan(-q.x,q.y)/6.28319,mix(-(h+1.5*h*h*max(h,0.))/1.54,dot(P,tY)/max(1.-dot(P,tK),.5)+hV,W)))*step(p.y,.415-.050*cos(atan(p.x,p.z)-.62));}
"""
r("hipL={lB:","hipL={hipB,hC:{value:new T.Vector3()},tY:{value:new T.Vector3()},tK:{value:new T.Vector3()},hV:{value:0},lB:")
r("hipL.tZ.value.set(-e[6],-e[7],-e[8]).transformDirection(M).transformDirection(tM)}","hipL.tZ.value.set(-e[6],-e[7],-e[8]).transformDirection(M).transformDirection(tM);const at_=(i,o)=>o.set(rings[i][0],rings[i][1],rings[i][2]).applyMatrix4(M).applyMatrix4(tM),V_=i=>tail.geometry.attributes.uv.getY(i*29),Y_=at_(6,hipL.tY.value).sub(at_(4,tA));Y_.multiplyScalar((V_(6)-V_(4))/Y_.lengthSq());const d_=(i,o)=>o.set(rings[i][9],rings[i][10],rings[i][11]).transformDirection(M).transformDirection(tM),K_=d_(7,hipL.tK.value).sub(d_(3,tA));K_.divideScalar(at_(7,tA).distanceTo(at_(3,tB)));at_(5,hipL.hC.value);hipL.hV.value=V_(5)}")
r(",lc);}\n`;",",lc);}\n"+SCL+"`;")
r("transformed.xz+=hipB.xz*h*sqrt(h);}","transformed.xz+=hipB.xz*h*sqrt(h);float k=smoothstep(-.04,.31,-position.y);if(k>0.){vec3 P=transformed-hC;float a=dot(P,tX),b=dot(P,tZ);transformed+=(tX*a+tZ*b)*k*(hR*1.012/max(length(vec2(a,b/.653)),.01)-1.);}}")
r("varying vec3 vL;uniform vec3 hipB;","varying vec3 vL;uniform vec3 hipB,hC,tX,tZ;uniform float hR;")
r("hipL.hV.value=V_(5)}","hipL.hV.value=V_(5);{const w_=spine[5][4];hipL.hR.value=tA.set(e[0]+e[3]*w_,e[1]+e[4]*w_,e[2]+e[5]*w_).applyMatrix4(M).applyMatrix4(tM).distanceTo(hipL.hC.value)}}")
r("hV:{value:0},lB:","hV:{value:0},hR:{value:.32},lB:")
i=s.index("float k=floor(p.y*2.),f=p.y-k*.5,x=fract(");j=s.index(" diffuseColor.rgb*=mix(vec3(1.),vec3(.86,.76,.93),m);}",i)
s=s[:i]+"float m=scl_(vT)*(1.-smoothstep(3.7,4.3,vT.y));\n"+s[j:]
r("const float SC=11.,SL=1.2,SK=.15;vec2 p=vec2(vT.x*SC,vT.y*SC/SL);float w=fwidth(p.y)*.7+.001;fR=0.","fR=0.")
r("fQ=girth(vL,lC);fW=1.;fR=0.;","fQ=girth(vL,lC);fW=1.;fR=0.;float sm=hips_(vL);")
r("smoothstep(-w,w,e));\n cSh","smoothstep(-w,w,e));diffuseColor.rgb*=mix(vec3(1.),vec3(.86,.76,.93),sm);\n cSh")
r(" // Her arms: a plain round limb from"," if(cy<.50&&p.x<.26)diffuseColor.rgb*=mix(vec3(1.),vec3(.86,.76,.93),hips_(vL));\n // Her arms: a plain round limb from")

open('gfx.js','w').write(s)
g=open('g_v6.py').read()
def q(a,b):
    global g
    assert g.count(a)==1,(g.count(a),a); g=g.replace(a,b)
# phones that cap at 30 fps (low power mode) are not struggling: only step down when it is truly slow, and never go blurry
q("if(f>.027&&frames){if(PR>1.05){PR=Math.max(1,PR-.35);R.setPixelRatio(PR);size()}else if(f>.036&&key.castShadow)key.castShadow=false}","if(f>.040){if(key.castShadow)key.castShadow=false;else if(PR>1.6){PR=Math.max(1.6,PR-.3);R.setPixelRatio(PR);size()}}")
g=g.replace("open('index.html','w').write(s)",r"""
# a resting body leans on one hip: hips, ribs and head tilt against each other, and she slowly shifts from side to side
r("body.rotation.z=(Math.sin(t*.725)*.05+idle.hair*.05)*up;","const lean=clamp(1.15+1.9*Math.sin(t*.23+.9),-1,1);idle.lean=(idle.lean??lean)+(lean-(idle.lean??lean))*(1-Math.exp(-dt*1.6));const ln=idle.lean*(1-.7*me.sing);body.rotation.z=(ln*.105+Math.sin(t*.725)*.035+idle.hair*.05)*up;")
r("body.rotation.y=Math.sin(t*.5)*.07*up;","body.rotation.y=(Math.sin(t*.5)*.07+ln*.16)*up;")
r("(Math.sin(t*.725+.8)*.085-idle.hair*.10)*up","(Math.sin(t*.725+.8)*.05-ln*.215-idle.hair*.10)*up")
r("+idle.look*.16*Math.sin((idle.t-4)*1.45))*up","+idle.look*.16*Math.sin((idle.t-4)*1.45)-ln*.20)*up")
r("x_=(-.05*br","x_=(-.075-.05*br")
r("N_.z=(Math.sin(t*.57)*.05)*ti","N_.z=(Math.sin(t*.57)*.04+(idle.lean||0)*.15*(1-.6*me.sing))*ti")
r("N_.x=(.03*br","N_.x=(.05+.03*br")
r("dreamy=.34*me.sing","dreamy=.06")
# ears: up when she is alert, soft at rest, swept back by the water when she swims, and a flick now and then
r("bones[5].rotation.set(N_.x*.55,N_.y*.58,N_.z*.5)}","bones[5].rotation.set(N_.x*.55,N_.y*.58,N_.z*.5);ears.forEach((o,i)=>{const s=i?1:-1,fl=Math.exp(-Math.pow(((t+i*1.7)%7.3)-1,2)*90)*.22,d=(-.04-.035*br-.22*idle.hair-.20*idle.reach-.16*me.sing)*up-.20*(1-up)-.15*me.dive+fl;o.userData.d=(o.userData.d||0)+(d-(o.userData.d||0))*(1-Math.exp(-dt*9));o.rotation.set(0,s*(.55*(1-up)+.25*me.dive),s*o.userData.d)})}")
open('index.html','w').write(s)""")
assert g.count("linear-gradient(#07363f00 42%,#07363ff2 60%)")==1
g=g.replace("linear-gradient(#07363f00 42%,#07363ff2 60%)","linear-gradient(#07363f00 45%,#07363fb0 52%,#07363ff5 60%)")
g=g.replace("open('index.html','w').write(s)","r('title?(tall?-3.3:-1.3)','title?(tall?-3.75:-1.3)')\nopen('index.html','w').write(s)")
g=g.replace("open('index.html','w').write(s)",r"""
# sharpness fits the screen: full detail on phones, a sensible number of pixels on big displays
r("let PR=Math.min(devicePixelRatio||1,2.5); R.setPixelRatio(PR);","const DPR=devicePixelRatio||1,maxPR=()=>Math.min(DPR,2.5,Math.max(1,Math.sqrt(3.4e6/(innerWidth*innerHeight)))),minPR=()=>Math.min(DPR,(innerWidth<700?1.6:1)*(pace.low?.75:1));const pace={n:-25,t:0,was:0,undo:null,done:false,low:false};let qual=1,PR=maxPR();R.setPixelRatio(PR);")
i=s.index("if(dt>0){frames++;slow+=dt;");j=s.index("\n",i);s=s[:i]+"key.shadow.autoUpdate=false;if(key.castShadow&&(shT=!shT))key.shadow.needsUpdate=true;"+s[j:]
r("let slow=0,frames=0;","let shT=false;")
i=s.index("let last=0;const loop=n=>");j=s.index("requestAnimationFrame(loop)};",i)+len("requestAnimationFrame(loop)};")
s=s[:i]+'''// Speed: watch the real time between frames and give up a little sharpness, then shadows, only while that actually helps
let last=0;
function setQ(q){qual=q;PR=Math.max(minPR(),maxPR()*q);R.setPixelRatio(PR);R.setSize(innerWidth,innerHeight,false)}
function watchPace(ms){if(ms>1500)return;if(++pace.n<=0)return;pace.t+=ms;if(pace.n<40&&pace.t<2500)return;const a=pace.t/pace.n;pace.n=-4;pace.t=0;if(pace.done){if(a>50&&!pace.low)pace.done=false;else return}
 if(pace.undo&&a>pace.was*.93&&a<45){pace.undo();pace.done=true;return}   // no faster: the limit is the screen or battery saver, so put the detail back
 pace.undo=null;if(a<21)return;pace.was=a;
 if(PR>minPR()+.01){const q=qual;setQ(qual*(a>40?.68:.82));pace.undo=()=>setQ(q)}else if(key.castShadow){key.castShadow=false;pace.undo=()=>{key.castShadow=true}}else if(a>32&&!pace.low){pace.low=true;U.lo.value=1;setQ(qual*.75)}else pace.done=true}
const loop=n=>{const ms=last?n-last:0;last=n;if(!window.__stop&&ms)watchPace(ms);
 // slow frames move the game further instead of slowing it down
 let d=Math.min(.2,ms/1000);const k=Math.max(1,Math.ceil(d/.05-1e-6));for(let i=0;i<k;i++)step(d/k);draw(Math.min(.066,d));if(!window.__stop)requestAnimationFrame(loop)};'''+s[j:]
r("const size=()=>{R.setSize(","const size=()=>{PR=Math.max(minPR(),maxPR()*qual);R.setPixelRatio(PR);R.setSize(")
r("window.game={","window.game={guides,pace,setQ,watchPace,shadow:()=>key.castShadow,pr:()=>PR,")
open('index.html','w').write(s)""")
g=g.replace("open('index.html','w').write(s)",r"""
# ---- idle is treading water: no gestures, a steady scull and kick, water at her ribs; she rises out of it to sing
r("on=calm_&&idle.t>3;","on=false;")
r("clamp(1.15+1.9*Math.sin(t*.23+.9),-1,1)","(.34*Math.sin(t*.62)*(1-.5*me.sing))")
r("ph+=dt*(1.7*(1-mv)","ph+=dt*(3.3*(1-mv)")
r("(title?.5:.15+up*.12)","(title?-.84:.15+up*(-1.08+1.24*me.sing))")
r("body.rotation.x-=tl.rec*(.10*up+.05);","body.rotation.x-=tl.rec*(.10*up+.05);{const tr=up*(1-me.sing);body.rotation.x+=tr*(.035+.045*Math.sin(ph-.6));mer.position.y+=tr*(.045*Math.sin(t*5.1-.9)+.03*Math.sin(ph))}")
r("{ripT=t+1.15;ripple(me.x,me.z,1.7)}","{ripT=t+1.23;ripple(me.x,me.z,1.7);if(me.sing<.3)for(const h of hands){h.getWorldPosition(tmpV);ripple(tmpV.x,tmpV.z,.7)}}")
# smoothing edges doubles the work without a graphics chip, and dense screens on built-in graphics do not need it
r("const R=new T.WebGLRenderer({canvas:$('c'),antialias:true,","const gpu=(()=>{try{const g=document.createElement('canvas').getContext('webgl'),e=g&&g.getExtension('WEBGL_debug_renderer_info'),n=g?String(g.getParameter(e?e.UNMASKED_RENDERER_WEBGL:g.RENDERER)):'';g&&g.getExtension('WEBGL_lose_context')?.loseContext();return n}catch(_){return''}})(),softGL=/swiftshader|llvmpipe|software|basic render/i.test(gpu),weakGL=softGL||/intel/i.test(gpu)&&(devicePixelRatio||1)>=1.75;\nconst R=new T.WebGLRenderer({canvas:$('c'),antialias:!weakGL,")
r("done:false,low:false};let qual=1,","done:false,low:softGL};let qual=softGL?.8:1,")
r("U.rng.value)r.z+=dt*.62;","U.rng.value)r.z+=dt*.62;U.lo.value=pace.low?1:0;")
open('index.html','w').write(s)""")
g=g.replace("open('index.html','w').write(s)",r"""
# edges: smoothing is always on. Machines without a graphics chip get a one-pass filter instead, which costs a fraction as much
r("weakGL=softGL||/intel/i.test(gpu)&&(devicePixelRatio||1)>=1.75;","weakGL=softGL;")
r("(innerWidth<700?1.6:1)*(pace.low?.75:1)","(innerWidth<700?1.6:DPR>=1.75?1.35:1)*(pace.low?.8:1)")
r("let qual=softGL?.8:1,","let qual=softGL?.9:1,")
r("U.lo.value=pace.low?1:0;","U.lo.value=pace.low?1:0;")
assert s.count("R.render(scene,cam)")==2
s=s.replace("R.render(scene,cam)","present()")
r("function setQ(q){",'''const fx={rt:null};
function present(){if(!weakGL){R.render(scene,cam);return}
 const w=R.domElement.width,h=R.domElement.height;if(!fx.rt){fx.rt=new T.WebGLRenderTarget(w,h);fx.cam=new T.OrthographicCamera(-1,1,1,-1,0,1);fx.sc=new T.Scene();
  fx.u={m:{value:fx.rt.texture},p:{value:new T.Vector2(1/w,1/h)}};fx.sc.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:fx.u,depthTest:false,depthWrite:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:`varying vec2 v;uniform sampler2D m;uniform vec2 p;float L(vec3 c){return dot(c,vec3(.3,.59,.11));}
void main(){vec3 c=texture2D(m,v).rgb;float a=L(texture2D(m,v+vec2(-1.,-1.)*p).rgb),b=L(texture2D(m,v+vec2(1.,-1.)*p).rgb),d=L(texture2D(m,v+vec2(-1.,1.)*p).rgb),e=L(texture2D(m,v+p).rgb),o=L(c),lo=min(o,min(min(a,b),min(d,e))),hi=max(o,max(max(a,b),max(d,e)));
 if(hi-lo<max(.03,hi*.08)){gl_FragColor=vec4(c,1.);return;}
 vec2 r=vec2(-((a+b)-(d+e)),(a+d)-(b+e));float k=1./(min(abs(r.x),abs(r.y))+max((a+b+d+e)*.03125,.0078));r=clamp(r*k,-8.,8.)*p;
 vec3 A=.5*(texture2D(m,v-r/6.).rgb+texture2D(m,v+r/6.).rgb),B=A*.5+.25*(texture2D(m,v-r*.5).rgb+texture2D(m,v+r*.5).rgb);float q=L(B);gl_FragColor=vec4(q<lo||q>hi?A:B,1.);}`})))}
 if(fx.rt.width!==w||fx.rt.height!==h){fx.rt.setSize(w,h);fx.u.p.value.set(1/w,1/h)}
 R.setRenderTarget(fx.rt);R.render(scene,cam);R.setRenderTarget(null);const au=R.shadowMap.autoUpdate;R.render(fx.sc,fx.cam)}
function setQ(q){''')
open('index.html','w').write(s)""")
g=g.replace("open('index.html','w').write(s)",r"""
i=s.index("const bubble=spr({map:tex(64,64,g=>{");j=s.index(chr(10),i);k=s[i:j]
s=s[:i]+k.replace("tex(64,64,g=>{","tex(128,128,g=>{g.scale(2,2);").replace("g.strokeStyle='#2c2470';g.lineWidth=2.5;","g.strokeStyle='rgba(235,255,255,.85)';g.lineWidth=1.6;")+s[j:]
r("burst(me.x+rnd(-1.6,1.6),wave(me.x,me.z)+(title?rnd(.5,3):-1),me.z+rnd(-1,1),1,1.3,bubble,.2,1)","burst(me.x+(title?(Math.random()<.5?-1:1)*rnd(1.5,2.6):rnd(-1.6,1.6)),wave(me.x,me.z)+(title?rnd(-.4,1.6):-1),me.z+(title?rnd(.6,1.6):rnd(-1,1)),1,title?.7:1.3,bubble,.2,1)")
open('index.html','w').write(s)""")
g=g.replace("open('index.html','w').write(s)",r"""
# no bubbles, and no edge smoothing: without outlines it is not needed, and the time goes to speed (both at Lauren's request)
i=s.index(" if((me.dive>.4||title)&&Math.random()<dt*(title?1.6:7))burst(");j=s.index("bubble,.2,1);",i)+len("bubble,.2,1);");s=s[:i]+s[j:]
i=s.index("const bubble=spr(");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("antialias:!weakGL,","antialias:false,");r("function present(){if(!weakGL){","function present(){if(!SMOOTH){");r("const fx={rt:null};","const SMOOTH=false, fx={rt:null};")
open('index.html','w').write(s)""")
g=g.replace("open('index.html','w').write(s)",r"""
r("const HORIZON=0xfcd3c0;","const HORIZON=0x2f5478;")
r("soft('rgba(255,255,250,.95)','rgba(244,255,250,.6)')","soft('rgba(190,255,245,.95)','rgba(70,235,225,.55)')")
# warm lanterns so ships read against the night
r("g.userData.f=f;","g.userData.f=f;for(const[x,y,z,k]of[[0,3.1,-6.1,6.5],[0,3.4,5.6,4.2],[0,4.6,-3.4,4.6]]){const l=new T.Sprite(lampGlow);l.position.set(x,y,z);l.scale.setScalar(k);g.add(l)}")
r("function hull(l,w,h){","const lampGlow=new T.SpriteMaterial({map:soft('rgba(255,226,150,.95)','rgba(255,170,70,.28)'),blending:2,depthWrite:false,transparent:true,fog:false});\nfunction hull(l,w,h){")
open('index.html','w').write(s)""")
g=g.replace("open('index.html','w').write(s)",r"""
r("for(const r of rocks)push(me,r.x,r.z,r.r+1.1);","for(const r of rocks){const a=(Math.atan2(me.x-r.x,me.z-r.z)/6.28319+1)*32,k=Math.floor(a),f=a-k,w=r.w[k%32]*(1-f)+r.w[(k+1)%32]*f;push(me,r.x,r.z,Math.max(r.r+1.1,w+.95))}")
# the intro always finds open water: no rock, placed reef or beach near her or between her and the camera
r("function play(){","""+'"""'+r"""function clearSpot(){const ok=(x,z)=>{if(Math.hypot(x,z)<22||Math.hypot(x,z+6)<20)return false;for(const r of rocks){const w=Math.max(...r.w);if(Math.hypot(r.x-x,r.z-z)<w+5.5)return false;for(let k=1;k<=4;k++)if(Math.hypot(r.x-x,r.z-(z+k*1.7))<w+2.6)return false}return true};
 for(let d=0;d<70;d+=2)for(let i=0;i<(d?20:1);i++){const a=i/20*6.28319,x=-2+Math.sin(a)*d,z=-32+Math.cos(a)*d;if(Math.hypot(x,z)<112&&ok(x,z)){me.x=x;me.z=z;return}}}
function play(){"""+'"""'+r""")
r("Object.assign(me,{x:-2,z:-32,a:Math.PI,v:0});camYaw=Math.PI;","Object.assign(me,{x:-2,z:-32,a:Math.PI,v:0});clearSpot();camYaw=Math.PI;")
r(" restock();first();$('tags').hidden=true;"," clearSpot();restock();first();$('tags').hidden=true;")
r("window.game={","window.game={clearSpot,addRock,")
open('index.html','w').write(s)""")
g=g.replace("open('index.html','w').write(s)","exec(open('late.py').read())\nopen('index.html','w').write(s)")
open('g.py','w').write(g)
