// ---------- Scene ----------
const R=new T.WebGLRenderer({canvas:$('c'),antialias:true,powerPreference:'high-performance'}); let PR=Math.min(devicePixelRatio||1,2.5); R.setPixelRatio(PR);
R.shadowMap.enabled=true; R.shadowMap.type=T.PCFSoftShadowMap;
const scene=new T.Scene(), cam=new T.PerspectiveCamera(60,1,.5,700); scene.fog=new T.Fog(HORIZON,60,190);
const sunDir=new T.Vector3(.35,.24,-.88).normalize(), keyDir=new T.Vector3(-.72,.78,.5).normalize();
const sun=new T.DirectionalLight(0xffc27a,.55), key=new T.DirectionalLight(0xffe9c6,.82); sun.position.copy(sunDir);
key.castShadow=true; key.shadow.mapSize.set(2048,2048); key.shadow.normalBias=.09; key.shadow.bias=-.0006;
Object.assign(key.shadow.camera,{left:-42,right:42,top:42,bottom:-42,near:1,far:190});
scene.add(sun,key,key.target,new T.HemisphereLight(0xd8f1ee,0x3f8288,.62));

// Painted textures, made in code
function tex(w,h,f,rx=1,ry=1){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=1000;t.repeat.set(rx,ry);t.anisotropy=4;return t}
const plankT=tex(256,256,(g,w,h)=>{for(let i=0;i<8;i++){const l=78+(i*37%5)*4;g.fillStyle=`hsl(30 12% ${l}%)`;g.fillRect(0,i*32,w,32);for(let k=0;k<9;k++){g.strokeStyle=`rgba(60,30,10,${rnd(.05,.2)})`;g.beginPath();const y=i*32+rnd(4,28),x=rnd(-60,w);g.moveTo(x,y);g.quadraticCurveTo(x+60,y+rnd(-4,4),x+rnd(80,170),y);g.stroke()}g.fillStyle='rgba(30,14,6,.6)';g.fillRect(0,i*32,w,3);g.fillRect((i*97)%w,i*32,3,32);g.fillStyle='rgba(255,240,210,.22)';g.fillRect(0,i*32+3,w,2)}});
const sailT=skull=>tex(256,256,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);for(let i=0;i<26;i++){g.fillStyle=`rgba(150,110,60,${rnd(.02,.07)})`;g.beginPath();g.ellipse(rnd(0,w),rnd(0,h),rnd(10,50),rnd(8,40),0,0,7);g.fill()}g.strokeStyle='rgba(110,75,40,.4)';g.lineWidth=2;for(let x=32;x<w;x+=48){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}g.lineWidth=7;g.strokeRect(2,2,w-4,h-4);
 if(skull){g.fillStyle=skull;g.beginPath();g.arc(128,108,44,0,7);g.fill();g.fillRect(104,140,48,28);g.lineCap='round';g.strokeStyle=skull;g.lineWidth=13;g.beginPath();g.moveTo(62,178);g.lineTo(194,222);g.moveTo(194,178);g.lineTo(62,222);g.stroke();g.globalCompositeOperation='destination-out';for(const x of[111,145]){g.beginPath();g.ellipse(x,112,12,14,0,0,7);g.fill()}for(const x of[114,126,138])g.fillRect(x,152,4,16);g.globalCompositeOperation='destination-over';g.fillStyle='#fff';g.fillRect(0,0,w,h)}});
const scaleT=tex(128,128,(g,w,h)=>{g.fillStyle='#9fb7b4';g.fillRect(0,0,w,h);for(let r=9;r>=-1;r--)for(let i=-1;i<5;i++){const x=i*32+(r&1?16:0),y=r*16,q=g.createRadialGradient(x+16,y+2,2,x+16,y+6,20);q.addColorStop(0,'#c4d8d4');q.addColorStop(.75,'#fff');q.addColorStop(1,'#6f9490');g.fillStyle=q;g.beginPath();g.arc(x+16,y+4,17,0,Math.PI);g.fill()}},5,9);
const soft=(a,b)=>tex(64,64,g=>{const q=g.createRadialGradient(32,32,2,32,32,31);q.addColorStop(0,a);q.addColorStop(.45,b);q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,64,64)});

// Flat anime shading: every surface shows its plain colour in light and one cooler tone in shadow
const CEL='float cq=dot(reflectedLight.directDiffuse,vec3(1.))/max(.003,dot(diffuseColor.rgb,vec3(1.)));outgoingLight=diffuseColor.rgb*mix(SHADE,vec3(1.03,1.,.97),smoothstep(.27,.30,cq))+emissive*.35;\n#include <output_fragment>';
const cel=(m,shade='vec3(.62,.62,.80)',pre,key='')=>{m.onBeforeCompile=q=>{q.fragmentShader=q.fragmentShader.replace('#include <output_fragment>',CEL.replace('SHADE',shade));pre&&pre(q)};m.customProgramCacheKey=()=>'cel'+shade+key;return m};
const mat=(c,o={})=>cel(new T.MeshLambertMaterial({color:c,flatShading:true,...o})), gloss=(c,o={})=>{const{specular,shininess,...k}=o;return cel(new T.MeshLambertMaterial({color:c,...k}))};
const INK=0x2b2352, inkM=(w,at,pre,key='')=>{const m=new T.MeshBasicMaterial({color:INK,side:1});m.onBeforeCompile=q=>{q.vertexShader=(at==='normal'?'':'attribute vec3 '+at+';\n')+q.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+'+at+'*'+w+';');pre&&pre(q)};m.customProgramCacheKey=()=>'ink'+w+at+key;return m};
const M={rock:mat(0xffffff,{vertexColors:true}),moss:mat(0x6fa14e),wood:mat(0xa8632f,{map:plankT}),dark:mat(0x6a4024,{map:plankT}),deck:mat(0xdba566,{map:plankT}),sail:mat(0xfff0d2,{flatShading:false,side:2,map:sailT()}),mark:mat(0xfff0d2,{flatShading:false,side:2,map:sailT('#8e2f24')}),red:mat(0xd2442f,{side:2}),bsail:mat(0xc33a2b,{flatShading:false,side:2,map:sailT()}),bmark:mat(0xc33a2b,{flatShading:false,side:2,map:sailT('#1b1216')}),black:mat(0x2a2530,{side:2}),bhull:mat(0x4a4150,{map:plankT}),
 skin:gloss(0xf0b18a,{specular:0x332218,emissive:0x2a120a}),lip:gloss(0xd2504a),hair:gloss(0xe8432c,{specular:0xffa060,shininess:26,emissive:0x3a0a04}),coral:mat(0xff6b57),shell:gloss(0xff8f78,{flatShading:true}),pearl:gloss(0xfff3da,{emissive:0x8a7050,shininess:90,specular:0xffffff}),gold:gloss(0xffc548,{emissive:0x5a3600,shininess:80,specular:0xfff0b0,flatShading:true}),eye:gloss(0x12343a,{shininess:120,specular:0xffffff}),white:mat(0xffffff),
 tail:gloss(0xffffff,{vertexColors:true,map:scaleT,specular:0xaaffe0,shininess:55,emissive:0x04302c}),fin:gloss(0x7df0cf,{side:2,specular:0xffffff,emissive:0x0c5a50,transparent:true,opacity:.92}),iron:mat(0x33323a),lamp:new T.MeshBasicMaterial({color:0xffe08a}),leaf:mat(0x5fa348,{side:2}),leaf2:mat(0x86b84e,{side:2}),sand:mat(0xffffff,{vertexColors:true}),rope:mat(0x5a4330)};
const mesh=(g,m,x=0,y=0,z=0,p)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);p&&p.add(o);return o};
const box=(a,b,c)=>new T.BoxGeometry(a,b,c), cyl=(a,b,h,n=8)=>new T.CylinderGeometry(a,b,h,n);
const rod=(a,b,r,m,p,n=4)=>{const A=new T.Vector3(...a),d=new T.Vector3(...b).sub(A),o=mesh(cyl(r,r,d.length(),n),m,0,0,0,p);o.position.copy(A).addScaledVector(d,.5);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());return o};
const free=o=>{scene.remove(o);o.traverse(k=>k.geometry&&k.geometry.dispose())};
// Joins every mesh in a group that shares a material, so a whole ship costs a handful of draw calls
function merge(g){g.updateMatrixWorld(true);const by=new Map();g.traverse(o=>{if(!o.isMesh)return;let q=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();q.applyMatrix4(o.matrixWorld);by.has(o.material)||by.set(o.material,[]);by.get(o.material).push(q)});
 const out=new T.Group();for(const[m,l]of by){const n=l.reduce((s,q)=>s+q.attributes.position.count,0),G=new T.BufferGeometry();for(const[k,z]of[['position',3],['normal',3],['uv',2]]){const a=new Float32Array(n*z);let i=0;for(const q of l){const v=q.attributes[k];if(v)a.set(v.array,i);i+=q.attributes.position.count*z}G.setAttribute(k,new T.BufferAttribute(a,z))}
  const o=new T.Mesh(G,m);o.castShadow=m!==M.lamp;o.receiveShadow=true;out.add(o)}return out}
const inkW=inkM('.055','inkn'), noInk=()=>[M.rope,M.sail,M.mark,M.bsail,M.bmark,M.lamp,M.leaf,M.leaf2];
function outline(g){const l=g.children.filter(o=>o.isMesh&&!noInk().includes(o.material)).map(o=>o.geometry),n=l.reduce((s,q)=>s+q.attributes.position.count,0),p=new Float32Array(n*3),k=new Float32Array(n*3);let i=0;for(const q of l){p.set(q.attributes.position.array,i);k.set(q.attributes.normal.array,i);i+=q.attributes.position.array.length}
 const by=new Map(),key=i=>Math.round(p[i]*200)*73856093^Math.round(p[i+1]*200)*19349663^Math.round(p[i+2]*200)*83492791;for(let i=0;i<p.length;i+=3){const h=key(i),v=by.get(h)||[0,0,0];v[0]+=k[i];v[1]+=k[i+1];v[2]+=k[i+2];by.set(h,v)}for(let i=0;i<p.length;i+=3){const v=by.get(key(i)),d=Math.hypot(...v)||1;for(let j=0;j<3;j++)k[i+j]=v[j]/d}
 const G=new T.BufferGeometry();G.setAttribute('position',new T.BufferAttribute(p,3));G.setAttribute('inkn',new T.BufferAttribute(k,3));g.add(new T.Mesh(G,inkW));return g}
function paint(g,f){const p=g.attributes.position,c=new Float32Array(p.count*3),a=new T.Vector3(),b=new T.Vector3(),d=new T.Vector3(),k=new T.Color();for(let i=0;i<p.count;i+=3){a.fromBufferAttribute(p,i);b.fromBufferAttribute(p,i+1);d.fromBufferAttribute(p,i+2);const x=(a.x+b.x+d.x)/3,y=(a.y+b.y+d.y)/3,z=(a.z+b.z+d.z)/3;b.sub(a);d.sub(a);b.cross(d).normalize();f(k,x,y,z,b.y);for(let j=0;j<3;j++)k.toArray(c,(i+j)*3)}g.setAttribute('color',new T.BufferAttribute(c,3))}

// ---------- Water: one height function drives the surface and everything that floats ----------
const W=[[.045,.028,.9,.95],[-.03,.075,1.25,.5],[.13,.06,1.7,.26],[-.12,.17,2.3,.14]], amp=calm?.45:1;
const wave=(x,z,t=S.t)=>{let h=0;for(const w of W)h+=Math.sin(x*w[0]+z*w[1]+t*w[2])*w[3];return h*amp};
const fl=n=>{const s=String(n);return /[.e]/.test(s)?s:s+'.'};
const SKY=`uniform vec3 s;vec3 skyCol(vec3 n){float h=clamp(n.y,0.,1.);float d=max(dot(n,s),0.);vec3 c=mix(vec3(1.,.80,.70),vec3(.99,.88,.80),smoothstep(0.,.10,h));c=mix(c,vec3(.66,.90,.86),smoothstep(.06,.30,h));c=mix(c,vec3(.36,.72,.88),smoothstep(.26,.75,h));return c+vec3(.9,.45,.2)*pow(d,9.)*.10;}`;
const NOISE=`float hs(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}`;
const NR=14,NS=6, U={s:{value:sunDir},t:{value:0},eye:{value:new T.Vector3()},rk:{value:Array.from({length:NR},()=>new T.Vector3(9999,9999,1))},sh:{value:Array.from({length:NS},()=>new T.Vector4(9999,9999,0,1))},sc:{value:new Float32Array(NS)}};
const wg=(()=>{const n=150,v=[],ix=[],f=u=>{u=u/n*2-1;return u*34+u*u*u*190};for(let j=0;j<=n;j++)for(let i=0;i<=n;i++)v.push(f(i),0,f(j));for(let j=0;j<n;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+n+1;ix.push(a,b,a+1,b,b+1,a+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);return g})();
const WV=`uniform float t;vec3 wv(vec2 p){float h=0.,a;vec2 g=vec2(0.);${W.map(w=>`a=p.x*${fl(w[0])}+p.y*${fl(w[1])}+t*${fl(w[2])};h+=sin(a)*${fl(w[3])};g+=cos(a)*${fl(w[3])}*vec2(${fl(w[0])},${fl(w[1])});`).join('')}return vec3(h,g)*${fl(amp)};}`;
const sea=new T.Mesh(wg,new T.ShaderMaterial({uniforms:U,transparent:true,
 vertexShader:`${WV}varying vec3 w;void main(){vec4 q=modelMatrix*vec4(position,1.);q.y=wv(q.xz).x;w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,
 fragmentShader:`precision highp float;varying vec3 w;uniform vec3 eye;uniform vec3 rk[${NR}];uniform vec4 sh[${NS}];uniform float sc[${NS}];${WV}${SKY}${NOISE}
void main(){vec2 p=w.xz;vec3 E=eye-w;float d=length(E);vec3 V=E/d;vec3 q=wv(p);float h=q.x/${fl(amp)};
 float n1=ns(p*.32+vec2(t*.22,-t*.15)),n2=ns(p*.85-vec2(t*.4,t*.23)),n3=ns(p*2.3+vec2(t*.5,t*.6));
 float near=1./(1.+d*.022);vec2 e=vec2(.35,0.);
 vec2 rp=vec2(ns((p+e.xy)*.85-vec2(t*.4,t*.23))-n2,ns((p+e.yx)*.85-vec2(t*.4,t*.23))-n2)*1.25+vec2(ns((p+e.xy*.4)*2.3+vec2(t*.5,t*.6))-n3,ns((p+e.yx*.4)*2.3+vec2(t*.5,t*.6))-n3)*.42;
 vec3 N=normalize(vec3(-q.y,1.,-q.z)+vec3(rp.x,0.,rp.y)*near*1.05);
 float fr=.03+.97*pow(1.-max(dot(N,V),0.),4.2);vec3 Rf=reflect(-V,N);Rf.y=abs(Rf.y)+.02;Rf=normalize(Rf);
 float tn=h*.55+(n1-.5)*1.9+(n2-.5)*.9*near;float aa=.03+d*.004;
 vec3 col=mix(vec3(.13,.52,.68),vec3(.20,.66,.76),smoothstep(-.28-aa,-.28+aa,tn));col=mix(col,vec3(.36,.80,.82),smoothstep(.62-aa,.62+aa,tn));
 {float ln=ns(p*.55+vec2(ns(p*.4+t*.12),ns(p*.4-t*.1))*2.2);float wd=.012+d*.0006;col=mix(col,vec3(.80,.97,.95),(1.-smoothstep(wd,wd+.012,abs(ln-.5)))*smoothstep(.45,.62,n1)*(1.-smoothstep(14.,48.,d))*.75);}
 float shallow=0.,foam=0.,shade=0.;
 for(int i=0;i<${NR};i++){float k=length(p-rk[i].xy)-rk[i].z;if(k<9.){float a=1.-smoothstep(0.,8.,k);shallow=max(shallow,a);float edge=1.-smoothstep(.0,1.5+n2*1.7,k);float ring=smoothstep(.72,.95,sin(k*1.9-t*1.5+n1*5.))*(1.-smoothstep(1.,6.5,k))*smoothstep(.32,.6,n2);foam=max(foam,max(edge,ring*.8));}}
 for(int i=0;i<${NS};i++){float z=sc[i];if(z>0.){vec2 r=p-sh[i].xy;float a=sh[i].z,b=sh[i].w;float lx=(r.x*b-r.y*a)/z,lz=(r.x*a+r.y*b)/z;if(abs(lx)<12.&&lz<9.&&lz>-32.){
  float hull=length(vec2(lx/2.5,lz/6.4));foam=max(foam,(1.-smoothstep(.86,1.02+n2*.3,hull))*.95*step(.6,z));
  float back=max(0.,3.-lz);float arm=1.-smoothstep(0.,.35+back*.035,abs(abs(lx)-(1.1+back*.23)));float mid=(1.-smoothstep(0.,1.7+back*.03,abs(lx)))*step(lz,-3.);foam=max(foam,max(arm,mid*.75*step(.6,z))*(1.-smoothstep(4.,30.,back))*smoothstep(.28,.62,n2*.6+n3*.4)*step(lz,4.));
  if(z>.6){vec2 o=vec2(lx,lz)-vec2(.72*b+.5*a,.72*a-.5*b)*3.2;shade=max(shade,1.-smoothstep(.6,1.25,length(vec2(o.x/3.6,o.y/6.6))));}}}}
 col=mix(col,vec3(.50,.90,.84),smoothstep(.34,.38,shallow+(n2-.5)*.25)*.75);col*=mix(vec3(1.),vec3(.62,.62,.80),smoothstep(.45,.50,shade));
 float gl=dot(normalize(vec3(Rf.x,Rf.y*.55,Rf.z)),s);float ga=.02+d*.0004;col=mix(col,vec3(1.,.97,.88),smoothstep(.984-ga*.4,.984+ga*.4,gl+(n3-.5)*.03)*.9*(1.-step(.5,shade)));
 col=mix(col,skyCol(normalize(vec3(Rf.x,.18,Rf.z))),smoothstep(45.,150.,d)*.45);
 float cap=smoothstep(1.6,2.2,h+(n2-.5)*1.1+(n3-.5)*.5)*smoothstep(.45,.75,n1);foam=smoothstep(.40,.46,max(foam*(.35+n3*.55+n2*.45),cap*.8));
 col=mix(col,vec3(1.,.985,.95),foam*.96);
 float fog=smoothstep(55.,195.,d);vec3 hz=skyCol(normalize(vec3(-V.x,.015,-V.z)));col=mix(col,hz,fog);
 float al=mix(.42,.97,smoothstep(9.,42.,d));gl_FragColor=vec4(col,max(max(al,foam),fog));}`}));
sea.frustumCulled=false;sea.renderOrder=1;scene.add(sea);
const bed=mesh(new T.CircleGeometry(400,24).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:0x2a7f9e}),0,-9,0,scene);
function drawSea(){sea.position.set(me.x,0,me.z);bed.position.x=me.x;bed.position.z=me.z;U.t.value=S.t;U.eye.value.copy(cam.position);
 const l=rocks.map(r=>[Math.hypot(r.x-me.x,r.z-me.z),r]).sort((a,b)=>a[0]-b[0]);for(let i=0;i<NR;i++){const r=i?l[i-1]&&l[i-1][1]:{x:0,z:0,r:9.4};r?U.rk.value[i].set(r.x,r.z,r.r):U.rk.value[i].set(9999,9999,1)}
 for(let i=0;i<NS;i++){const s=i?ships[i-1]:null,z=i?(s&&!(s.sink>3)?(s.boss?1.45:1):0):(me.dive<.5&&S.mode==='play'?.3*Math.min(1,me.v/6):0);U.sc.value[i]=z;const o=i?s:me;if(o)U.sh.value[i].set(o.x,o.z,Math.sin(o.a),Math.cos(o.a))}}
// Rides the swell: height from the centre, tilt from four points around the hull
function float(o,x,z,a,len,wid,sink=0){const s=Math.sin(a),c=Math.cos(a),f=wave(x+s*len,z+c*len),b=wave(x-s*len,z-c*len),l=wave(x+c*wid,z-s*wid),r=wave(x-c*wid,z+s*wid);
 o.position.set(x,(f+b+l+r)/4+sink,z);o.rotation.order='YXZ';o.rotation.y=a;o.rotation.x=Math.atan2(b-f,2*len);o.rotation.z=Math.atan2(l-r,2*wid)}

// ---------- Sky: painted clouds, sun, far islands, gulls ----------
const sky=new T.Mesh(new T.SphereGeometry(400,32,20),new T.ShaderMaterial({side:1,depthWrite:false,fog:false,uniforms:{s:U.s,t:U.t},
 vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:`precision highp float;varying vec3 p;uniform float t;${SKY}${NOISE}
float fb(vec2 q){float a=.5,r=0.;for(int i=0;i<5;i++){r+=a*ns(q);q=q*2.07+7.3;a*=.5;}return r;}
void main(){vec3 n=normalize(p);vec3 c=skyCol(n);float d=max(dot(n,s),0.);
 vec3 tx=normalize(cross(s,vec3(0.,1.,0.)));vec2 rd=normalize(vec2(dot(n,tx),n.y-s.y)+1e-5);c+=vec3(1.,.72,.4)*pow(d,5.)*.16*smoothstep(.35,.8,ns(rd*3.2+t*.04));
 if(n.y>.0){vec2 q=n.xz/(n.y+.13)*1.05+vec2(t*.006,0.);float f=fb(q),g=fb(q+normalize(s.xz)*.16);float m=smoothstep(.505,.520,f-(1.-smoothstep(.02,.12,n.y))*.4);vec3 lit=mix(vec3(.96,.78,.80),vec3(1.,.975,.94),smoothstep(-.012,.0,f-g));c=mix(c,lit,m*.92);}
 c=mix(c,vec3(1.,.985,.90),smoothstep(.9935,.9945,dot(n,s)));gl_FragColor=vec4(c,1.);}`}));sky.renderOrder=-2;scene.add(sky);
const glow=new T.Sprite(new T.SpriteMaterial({map:soft('rgba(255,236,190,.6)','rgba(255,190,110,.12)'),blending:2,depthWrite:false,depthTest:true,fog:false,transparent:true}));glow.scale.setScalar(130);scene.add(glow);
const far=new T.Group();scene.add(far);
for(let i=0;i<9;i++){const a=i*.7+.2,m=new T.MeshBasicMaterial({color:new T.Color(0xf6cbbd).lerp(new T.Color(0x86b9cc),.35+(i%3)*.17),fog:false});for(let k=0;k<4;k++){const o=mesh(new T.IcosahedronGeometry(1,1),m,Math.sin(a+k*.07)*290,-2,Math.cos(a+k*.07)*290,far);o.scale.set(16+k*4,(9+(i*5+k*7)%17),14)}}
const gulls=[];for(let i=0;i<7;i++){const g=new T.Group();mesh(new T.ConeGeometry(.16,1.1,5).rotateX(Math.PI/2),M.white,0,0,0,g);const w=[-1,1].map(s=>{const q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute([0,0,.3,0,0,-.3,s*1,.18,.05, 0,0,-.3,s*1,.18,-.15,s*1,.18,.05, s*1,.18,.05,s*1,.18,-.15,s*2,0,-.35],3));q.computeVertexNormals();return mesh(q,M.sail.clone(),0,0,0,g)});w.forEach(o=>o.material.map=null);scene.add(g);gulls.push({g,w,r:rnd(14,34),h:rnd(13,22),p:i*2.1,v:rnd(.16,.28)})}

// ---------- Rocks and grotto ----------
const rocks=[];
function lump(r,d=4,k=1){const g=new T.IcosahedronGeometry(r,d),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)/r,y=p.getY(i)/r,z=p.getZ(i)/r,o=r*5.3,q=1+k*(.15*Math.sin(x*3.1+y*4.3+z*3.7+o)+.09*Math.sin(x*7.3-y*3.1+z*6.1+o*2)+.05*Math.sin(x*13+y*17-z*11+o));p.setXYZ(i,x*r*q,Math.round(y*r*q/(r*.14)*1.6)/1.6*r*.14*.35+y*r*q*.65,z*r*q)}return g}
const rockTone=(k,x,y,z,ny,r)=>{const v=.5+.5*Math.sin(x*2.3+z*1.7+y*3);k.set(0xa58d8c);if(ny>.45)k.set(0xd8b999);if(ny>.62&&y>r*.75)k.set(0x86c46a);if(y<1.5)k.set(0x5d6b86)};
function addRock(x,z,r,rise=0){const b=new T.Group(),o=1+(x*7.7%1+1)%1*.35;
 mesh(lump(r),M.rock,0,r*.1,0,b).scale.y=1.25*o; mesh(lump(r*.62),M.rock,r*.3,r*1.15*o,-r*.15,b).scale.y=1.95*o; mesh(lump(r*.5),M.rock,-r*.75,r*.1,r*.4,b).scale.y=1.7; mesh(lump(r*.34,2),M.rock,r*.85,r*.05,r*.55,b).scale.y=1.2;mesh(lump(r*.3,2),M.rock,-r*.2,r*1.2,r*.35,b).scale.y=1.5;
 const g=merge(b);paint(g.children[0].geometry,(k,a,y,c,n)=>rockTone(k,a,y,c,n,r));outline(g);
 const tuft=new T.Group();for(let i=0;i<4;i++){const c=mesh(new T.ConeGeometry(.16,1.1+i*.15,4),i%2?M.leaf:M.leaf2,-r*.2+i*.25,r*1.75,r*.35+(i%2)*.3,tuft);c.rotation.z=(i-1.5)*.25}g.add(...merge(tuft).children);
 g.position.set(x,-rise,z);g.rotation.y=x*3;scene.add(g);const q={x,z,r,g};rocks.push(q);return q}
for(let i=0;i<16;i++){const a=i*2.4+.5,d=36+i*4.6;addRock(Math.sin(a)*d,Math.cos(a)*d,2.8+(i*7%5)*.5)}
const home=new T.Group();scene.add(home);
{const b=new T.Group(),g=lump(10.4,7,.55);g.scale(1,.3,1);g.translate(0,-1,0);paint(g,(k,x,y,z,n)=>{const q=Math.hypot(x,z);k.set(y<.55?0xcfa468:0xf2d49c);if(y>1.35&&Math.sin(x*1.3)+Math.cos(z*1.1+x*.4)>-.5)k.set(0x93cf72)});const s=mesh(g,M.sand,0,0,0,home);s.receiveShadow=true;
 for(let i=0;i<7;i++){const a=i/7*5+.65+Math.PI,q=mesh(lump(3.2),M.rock,Math.sin(a)*-7,2,Math.cos(a)*-7,b);q.scale.y=1.5+i%3*.45}const m=merge(b);paint(m.children[0].geometry,(k,x,y,z,n)=>rockTone(k,x,y,z,n,5));outline(m);home.add(m)}
function frond(l){const v=[],n=7;let y=0,x=0;const P=[];for(let i=0;i<=n;i++){const u=i/n,w=Math.sin(Math.min(1,u*1.15+.12)*Math.PI)*.62+.03;P.push([x,y,w]);x+=l/n*Math.cos(u*1.5-.45);y-=l/n*Math.sin(u*1.5-.45)}for(let i=0;i<n;i++)for(const s of[-1,1]){const[a,b,c]=P[i],[d,e,f]=P[i+1];v.push(a,b,0,d,e,0,a+.1,b-.22,s*c, d,e,0,d+.1,e-.22,s*f*(i%2?.72:1),a+.1,b-.22,s*c)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.computeVertexNormals();return g}
const palms=[];
for(const[x,z,h,b]of[[2,1.5,8.5,1],[-3.2,-.6,6.6,-1],[4.6,-2,5.4,1.3]]){const t=new T.Group(),c=new T.Group();for(let i=0;i<9;i++){const u=i/9,q=mesh(cyl(.24-u*.08,.33-u*.08,h/9+.12,7),i%2?M.dark:M.wood,b*u*u*1.9,h*(u+.055),0,t);q.rotation.z=-b*u*.42}for(let i=0;i<11;i++){const l=mesh(frond(3.6+i%3*.5),i%3?M.leaf:M.leaf2,0,i%2*.15,0,c);l.rotation.y=i*.571}for(let i=0;i<4;i++)mesh(new T.IcosahedronGeometry(.24,1),M.dark,Math.sin(i*1.6)*.32,-.3,Math.cos(i*1.6)*.32,c);const g=outline(merge(t)),k=merge(c);k.position.set(b*1.9,h+.1,0);g.add(k);g.position.set(x,1.2,z);home.add(g);palms.push(k)}
const decor=new T.Group();home.add(decor);
function decorate(){while(decor.children.length)decor.remove(decor.children[0]);const b=new T.Group();
 const branch=(p,l,d,q)=>{const o=new T.Group();mesh(cyl(l*.08,l*.13,l,6),q,0,l/2,0,o);mesh(new T.IcosahedronGeometry(l*.1,0),q,0,l,0,o);p.add(o);if(d)for(let i=0;i<3;i++){const c=branch(o,l*.62,d-1,q);c.position.y=l*(.55+i*.18);c.rotation.set(Math.sin(i*2.1+l)*.8,i*2.1,Math.cos(i*2.1)*.75)}return o};
 for(let i=0;i<S.up.horn*3;i++){const a=i*1.3,o=branch(b,1.5+i%3*.3,2,i%2?M.coral:M.shell);o.position.set(Math.sin(a)*6.6,.7,Math.cos(a)*6.6)}
 for(let i=0;i<S.up.pearl*3;i++){const a=i*1.7+.6,x=Math.sin(a)*7.6,z=Math.cos(a)*7.6;for(const s of[0,1]){const h=mesh(new T.SphereGeometry(1,10,5,0,6.29,0,1.4),M.shell,x,.95,z,b);h.scale.y=.45;h.rotation.set(s?-.9:Math.PI,a,0)}mesh(new T.IcosahedronGeometry(.45,2),M.pearl,x,1.25,z,b)}
 if(b.children.length)decor.add(...merge(b).children)}

// ---------- Mermaid ----------
const mer=new T.Group(), body=new T.Group(); scene.add(mer); mer.add(body);
const hairU={value:0}, lagU={value:new T.Vector3()};
// Soft shading with a glowing rim, so curves read clearly against the sea
const SW='#include <begin_vertex>\nfloat hk=max(0.,1.46-position.y);float h2=hk*hk;transformed.x+=lag.x*h2+(sin(ht*1.25-hk*2.1+position.x*1.6)*.075+sin(ht*.8-hk*1.3+position.z*3.)*.05)*hk;transformed.z+=lag.z*h2+sin(ht*1.05-hk*1.9+position.x*2.4)*.07*hk;';
const sway=q=>{q.uniforms.ht=hairU;q.uniforms.lag=lagU;q.vertexShader='uniform float ht;uniform vec3 lag;\n'+(q.vertexShader.includes('vec3 transformed=position')?q.vertexShader.replace(/(vec3 transformed=position[^;]*;)/,'$1'+SW.slice(SW.indexOf('float hk'))):q.vertexShader.replace('#include <begin_vertex>',SW))};
const flat=(c,shade,o={},pre,key)=>{const m=cel(new T.MeshLambertMaterial({color:c,side:2,...o}),shade,pre,key),f=m.onBeforeCompile;m.onBeforeCompile=q=>{f(q);q.fragmentShader=q.fragmentShader.replace('smoothstep(.27,.30,cq)','smoothstep(.17,.19,cq)')};m.customProgramCacheKey=()=>'skin'+shade+(key||'');return m};
const C={skin:flat(0x5fcdfc,'vec3(.74,.76,.90)'),suit:flat(0xf4b0e0,'vec3(.86,.78,.92)'),hair:flat(0xffffff,'vec3(.78,.82,.90)',{vertexColors:true},sway,'h'),tail:flat(0xffffff,'vec3(.84,.78,.93)',{vertexColors:true}),rib:flat(0xffffff,'vec3(.93,.88,.97)',{vertexColors:true})};
const inkB=inkM('.0125','normal'), inkF=inkM('.007','normal'), inkH=inkM('.0075','normal',sway,'h');
// A smooth grid surface: f(u,v) gives a point; call set() again to reshape it
function sheet(nu,nv,f,m,p,line=inkB,vs){const g=new T.BufferGeometry(),a=new Float32Array((nu+1)*(nv+1)*3),uv=[],ix=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){uv.push(j/nv,i/nu);if(i<nu&&j<nv){const q=i*(nv+1)+j,b=q+nv+1;ix.push(q,q+1,b,b,q+1,b+1)}}
 g.setAttribute('position',new T.BufferAttribute(a,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);const o=new T.Mesh(g,m);o.castShadow=true;o.frustumCulled=false;p.add(o);
 o.set=f=>{let k=0;for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){const q=f(i/nu,vs?vs[j]:j/nv);a[k++]=q[0];a[k++]=q[1];a[k++]=q[2]}if(!o.ok){o.ok=1;let v=0;const e=g.index.array;for(let i=0;i<e.length;i+=3){const[x,y,z]=[e[i]*3,e[i+1]*3,e[i+2]*3];v+=a[x]*(a[y+1]*a[z+2]-a[y+2]*a[z+1])-a[x+1]*(a[y]*a[z+2]-a[y+2]*a[z])+a[x+2]*(a[y]*a[z+1]-a[y+1]*a[z])}if(v<0){for(let i=0;i<e.length;i+=3){const t=e[i];e[i]=e[i+1];e[i+1]=t}g.index.needsUpdate=true}if(line){const l=new T.Mesh(g,line);l.frustumCulled=false;p.add(l)}}g.attributes.position.needsUpdate=true;g.computeVertexNormals()};
 o.tint=f=>{const c=[],k=new T.Color();for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){f(k,i/nu,j/nv);c.push(k.r,k.g,k.b)}g.setAttribute('color',new T.Float32BufferAttribute(c,3))};if(f)o.set(f);return o}
const ease=x=>{x=clamp(x,0,1);return x*x*(3-2*x)}, mix=(a,b,k)=>a+(b-a)*k;
// Body, built from real proportions. One head-height H is the ruler (a 7.5-head adult figure):
// chin 1H below the crown, shoulders 1.45H, bust 2H, waist 2.7H, widest hips 3.75H; shoulders 1.8H across, hips 1.5H, head 0.67H;
// upper arm 1.33H, forearm 1.07H, hand 0.72H. The forms (ribcage, pelvis, collarbones, neck muscles) are blended like clay.
const HH=.46, V=(x,y,z)=>[x,y,z], len3=(x,y,z)=>Math.sqrt(x*x+y*y+z*z);
const ell=(p,c,r)=>{const x=(p[0]-c[0])/r[0],y=(p[1]-c[1])/r[1],z=(p[2]-c[2])/r[2],k=len3(x,y,z),g=len3(x/r[0],y/r[1],z/r[2]);return g<1e-6?-Math.min(...r):k*(k-1)/g};
const bone=(p,a,b,ra,rb)=>{const x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],u=clamp(((p[0]-a[0])*x+(p[1]-a[1])*y+(p[2]-a[2])*z)/(x*x+y*y+z*z),0,1);return len3(p[0]-a[0]-x*u,p[1]-a[1]-y*u,p[2]-a[2]-z*u)-(ra+(rb-ra)*u)};
const smin=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k*.25}, smax=(a,b,k)=>-smin(-a,-b,k);
function torsoField(X,y,z){const p=[Math.abs(X),y,z];
 let d=ell(p,V(0,.83,-.035),V(.238,.315,.165));                                   // ribcage
 d=smin(d,ell(p,V(0,.49,.010),V(.158,.32,.116)),.13);                            // waist
 d=smin(d,ell(p,V(0,.03,-.02),V(.345,.315,.200)),.17);                            // pelvis
 d=smin(d,ell(p,V(0,-.15,-.02),V(.340,.29,.205)),.10);                           // upper thighs, running into the tail
 d=smin(d,ell(p,V(.125,-.03,-.115),V(.145,.17,.125)),.09);                       // glutes
 d=smin(d,bone(p,V(.12,.965,-.03),V(.328,1.022,-.03),.088,.062),.09);            // shoulder girdle
 d=smin(d,bone(p,V(.165,.95,.045),V(.126,.805,.100),.046,.100),.05);              // bust, sloping from the collar
 d=smin(d,bone(p,V(.03,1.26,-.06),V(.20,1.065,-.05),.040,.030),.08);            // trapezius
 d=smin(d,bone(p,V(0,1.45,-.025),V(0,1.06,-.062),.068,.082),.06);                 // neck, leaning forward
 d=smin(d,bone(p,V(.062,1.44,-.03),V(.018,1.10,.012),.017,.013),.035);          // neck muscle to the collar notch
 d=smin(d,bone(p,V(.035,1.092,.022),V(.27,1.075,-.012),.013,.013),.032);         // collarbone
 p[1]-=.045; // a long neck lifts the head
 let h=ell(p,V(0,1.548,-.022),V(.148,.172,.180));                                // skull
 h=smin(h,ell(p,V(0,1.435,.040),V(.098,.155,.106)),.075);                         // face and jaw
 h=smin(h,ell(p,V(0,1.292,.090),V(.030,.040,.034)),.085);                         // chin
 return smin(d,h,.028)}
function handField(x,y,z){const p=[x,y,z];let d=ell(p,V(0,-.080,0),V(.053,.100,.022));d=smin(d,bone(p,V(0,.03,0),V(0,-.04,0),.030,.030),.04);d=smin(d,bone(p,V(-.030,-.12,0),V(.030,-.12,0),.015,.015),.03);
 [[-.040,.118,.0102],[-.0135,.150,.0112],[.0135,.160,.0116],[.039,.142,.0112]].forEach(([fx,l,r],i)=>{const a=V(fx*.9,-.14,.0),b=V(fx*1.0,-.14-l*.5,.012+i*.002),c=V(fx*.92,-.14-l,.040-i*.004);d=smin(d,Math.min(bone(p,a,b,r,r*.93),bone(p,b,c,r*.93,r*.72)),.010)});
 d=smin(d,Math.min(bone(p,V(.040,-.045,.008),V(.082,-.100,.026),.021,.015),bone(p,V(.082,-.100,.026),V(.094,-.150,.036),.015,.011)),.018);return d}
// Turns a clay field into a smooth mesh (surface nets)
function sculpt(F,lo,hi,s){const n=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/s)+1),[nx,ny,nz]=n,v=new Float32Array(nx*ny*nz),id=(i,j,k)=>i+nx*(j+ny*k);for(let k=0;k<nz;k++)for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)v[id(i,j,k)]=F(lo[0]+i*s,lo[1]+j*s,lo[2]+k*s);
 const at=new Int32Array(nx*ny*nz).fill(-1),P=[],Nn=[],ix=[],E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];
 for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const c=[];let m=0;for(let q=0;q<8;q++){const w=v[id(i+(q&1),j+(q>>1&1),k+(q>>2))];c.push(w);if(w<0)m++}if(!m||m===8)continue;let x=0,y=0,z=0,t=0;for(const[a,b]of E)if(c[a]<0!==c[b]<0){const u=c[a]/(c[a]-c[b]);x+=(a&1)+((b&1)-(a&1))*u;y+=(a>>1&1)+((b>>1&1)-(a>>1&1))*u;z+=(a>>2)+((b>>2)-(a>>2))*u;t++}
  let X=lo[0]+(i+x/t)*s,Y=lo[1]+(j+y/t)*s,Z=lo[2]+(k+z/t)*s,g;const e=s*.4;for(let r=0;r<2;r++){g=[F(X+e,Y,Z)-F(X-e,Y,Z),F(X,Y+e,Z)-F(X,Y-e,Z),F(X,Y,Z+e)-F(X,Y,Z-e)];const l=len3(...g)||1;g=g.map(q=>q/l);const d=clamp(F(X,Y,Z),-s,s);X-=g[0]*d;Y-=g[1]*d;Z-=g[2]*d}at[id(i,j,k)]=P.length/3;P.push(X,Y,Z);Nn.push(...g)}
 const st=[1,nx,nx*ny];for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const o=id(i,j,k);for(let a=0;a<3;a++){const A=v[o]<0,B=v[o+st[a]]<0;if(A===B)continue;const u=st[(a+1)%3],w=st[(a+2)%3],q=[at[o],at[o-u],at[o-u-w],at[o-w]];if(q.some(x=>x<0))continue;A?ix.push(q[0],q[1],q[2],q[0],q[2],q[3]):ix.push(q[0],q[2],q[1],q[0],q[3],q[2])}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(Nn,3));g.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(P.length/3*2),2));g.setIndex(ix);return g}
// The suit is painted on in the shader, so its scalloped edge and ink line stay crisp at any size
const paintSuit=(edge,key)=>flat(0xffffff,'vec3(.84,.78,.93)',{},q=>{q.vertexShader='varying vec3 vL;varying vec2 vU;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvL=position;vU=uv;');q.fragmentShader='varying vec3 vL;varying vec2 vU;\n'+q.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 {float e=${edge};float w=fwidth(e)*.7+.0004;diffuseColor.rgb=mix(vec3(.373,.804,.988),vec3(.957,.69,.878),smoothstep(-w,w,e));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.169,.137,.322),1.-smoothstep(.0035,.0035+w,abs(e)));}`)},key);
{const m=paintSuit('(.905+.022*abs(sin(atan(vL.x,vL.z+.03)*13.))-.02*smoothstep(.0,.2,-vL.z))-vL.y','torso'),g=sculpt(torsoField,[-.46,-.47,-.30],[.46,1.80,.26],.0175),o=new T.Mesh(g,m);o.castShadow=true;o.frustumCulled=false;body.add(o);const l=new T.Mesh(g,inkM('.0085','normal'));l.frustumCulled=false;body.add(l);
 // fin ears: a long blade and a small second point
 for(const s of[-1,1])for(const[l,w,dy,lift,by]of[[.36,.050,.10,.10,.0],[.15,.030,-.03,-.03,-.045]])sheet(20,12,(u,v)=>{const a=v*6.28319,k=Math.pow(1-u,.75)*(1+.75*Math.sin(u*2.5))*w+.001;return[s*(.125+u*l),1.545+by+dy*u*u+lift*u+Math.cos(a)*k,-.02-u*u*.13-u*.04+Math.sin(a)*k*.26]},C.skin,body,inkF)
 const b=new T.Group(),out=(a,y)=>{let k=.05;while(k<.5&&torsoField(Math.sin(a)*k,y,Math.cos(a)*k)<.008)k+=.003;return[Math.sin(a)*k,y,Math.cos(a)*k]};for(let i=0;i<46;i++){const a=i/46*6.28319;mesh(new T.IcosahedronGeometry(i%5?.0165:.022,2),M.pearl,...out(a,.40-.085*Math.cos(a-.75)),b)}for(let i=1;i<8;i++)mesh(new T.IcosahedronGeometry(i===7?.026:.0165,2),M.pearl,...out(.95+i*.012,.318-i*.042),b);
 const G=merge(b).children[0];G.frustumCulled=false;body.add(G);const pl=new T.Mesh(G.geometry,inkM('.0055','normal'));pl.frustumCulled=false;body.add(pl)}
// Hair: many fine tapered locks, dark at the root and pale at the tip, joined into one flowing mesh
{const hg=new T.Group(),hm=C.hair,hv3=new T.Vector3();const lock=(pts,w,flat=.5)=>{const c=new T.CatmullRomCurve3(pts.map(q=>new T.Vector3(...q))),n=26,g=new T.TubeGeometry(c,n,w,7),p=g.attributes.position,o=new T.Vector3();for(let r=0;r<=n;r++){const u=r/n;c.getPointAt(u,o);const k=Math.max(.01,Math.min(1,.45+u*2.2)*Math.pow(1-u,.62)*1.25);for(let j=0;j<=7;j++){const q=r*8+j;p.setXYZ(q,o.x+(p.getX(q)-o.x)*k,o.y+(p.getY(q)-o.y)*k,o.z+(p.getZ(q)-o.z)*k);hv3.set(o.x,Math.max(0,o.y-1.58),o.z+.028).normalize();const d=((p.getX(q)-o.x)*hv3.x+(p.getY(q)-o.y)*hv3.y+(p.getZ(q)-o.z)*hv3.z)*(1-flat);p.setXYZ(q,p.getX(q)-hv3.x*d,p.getY(q)-hv3.y*d,p.getZ(q)-hv3.z*d)}}g.computeVertexNormals();mesh(g,hm,0,0,0,hg)};
 const cap=mesh(new T.SphereGeometry(1,40,22,0,6.2832,0,1.62),hm,0,1.603,-.028,hg);cap.rotation.x=-.52;cap.scale.set(.168,.196,.204);
 const fit=q=>[q[0]*.60,1.603+(q[1]-1.925)*.58,q[2]*.66-.012];
 // swept parting
 for(let i=0;i<3;i++){const k=i*.075;lock(([[.07,2.25,.06-k],[-.08-k,2.215,.2-k],[-.215-k*.4,2.07,.215-k],[-.285,1.88,.12-k],[-.315,1.6,.05-k],[-.35,1.28-i*.07,.04-k]]).map(fit),.052,.3);lock(([[.07,2.25,.06-k],[.15+k,2.2,.16-k],[.24+k*.3,2.05,.17-k],[.29,1.86,.08-k],[.325,1.55,.03-k],[.36,1.18-i*.08,.02-k]]).map(fit),.05,.3)}
 const h=merge(hg).children[0],p=h.geometry.attributes.position,c=new Float32Array(p.count*3),k=new T.Color(),A=new T.Color(0x35b5b4),B=new T.Color(0x74efdc),D=new T.Color(0xc4fff1);for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);const y=p.getY(i),an=Math.atan2(x,z+.02);k.set(Math.sin(an*15)>.6?0x79e0dd:0x8dfde9);if(Math.abs(y-1.713-.012*Math.sin(an*22))<.014)k.set(0xe2fffa);k.toArray(c,i*3)}h.geometry.setAttribute('color',new T.BufferAttribute(c,3));h.frustumCulled=false;body.add(h);const l=new T.Mesh(h.geometry,inkH);l.frustumCulled=false;body.add(l)}
// Arms: two bones of fixed length with a real elbow, wrapped in muscle (deltoid, forearm, narrow wrist)
const ARM1=1.33*HH,ARM2=1.07*HH,armR=[[0,.030,.030],[.022,.060,.064],[.07,.077,.082],[.16,.074,.080],[.30,.066,.074],[.46,.056,.060],[.555,.053,.053],[.65,.061,.057],[.74,.055,.050],[.86,.041,.036],[.95,.034,.028],[1,.032,.027]];
const armAt=(u,k)=>{let i=0;while(i<armR.length-2&&armR[i+1][0]<u)i++;const a=armR[i],b=armR[i+1];return mix(a[k],b[k],ease((u-a[0])/(b[0]-a[0])))};
const handG=[-1,1].map(s=>sculpt((x,y,z)=>handField(x*s,y,z),[-.12,-.33,-.05],[.12,.07,.085],.0085)), sleeve=paintSuit('min(vU.y-(.125-.012*abs(sin(vU.x*25.13))),(.945+.012*abs(sin(vU.x*18.85)))-vU.y)*1.1','arm');
const arms=[-1,1].map((s,i)=>{const g=new T.Group();body.add(g);const hand=new T.Group();g.add(hand);const h=new T.Mesh(handG[i],C.skin);h.castShadow=true;hand.add(h,new T.Mesh(handG[i],inkF));for(const o of hand.children)o.frustumCulled=false;return{s,hand,skin:sheet(52,20,null,sleeve,g,inkM('.0085','normal'))}});
const aS=new T.Vector3(),aH=new T.Vector3(),aD=new T.Vector3(),aP=new T.Vector3(),aE=new T.Vector3(),aX=new T.Vector3(),aT=new T.Vector3(),aN=new T.Vector3(),aC=new T.Vector3(),aM=new T.Matrix4();
function drawArm(A,t,go,sg,ph){const s=A.s,lag=s>0?.22:0,wi=(1-go)*(1-sg),ws=go*(1-sg),b=Math.sin(t*.9+s*.5),b2=Math.sin(t*.9+s*.5-.8),f=1.55+1.12*Math.sin(ph*.5-lag);
 aS.set(s*.338,1.012,-.03);
 aH.set(s*((.30+.02*b2)*wi+(.80*Math.sin(f)+.05)*ws+(.80+.03*b2)*sg),(-.93+.03*b)*wi+.98*Math.cos(f)*ws+(-.20+.07*b2)*sg,(.26+.03*b)*wi+(.10+.10*Math.sin(f*2))*ws+(.40+.03*b)*sg);
 aP.set(s*(.55*wi+.55*ws+.25*sg),-.15*wi-.1*ws-.8*sg,-.8*wi-.65*ws-.6*sg);
 let d=aH.length();const mx=(ARM1+ARM2)*.985;if(d>mx){aH.multiplyScalar(mx/d);d=mx}aD.copy(aH).divideScalar(d);aP.addScaledVector(aD,-aP.dot(aD)).normalize();
 const a=(ARM1*ARM1-ARM2*ARM2+d*d)/(2*d),h=Math.sqrt(Math.max(0,ARM1*ARM1-a*a));aE.copy(aS).addScaledVector(aD,a).addScaledVector(aP,h);aH.add(aS);aX.crossVectors(aD,aP).normalize();
 const U=aE.clone().sub(aS).normalize(),W=aH.clone().sub(aE).normalize(),ke=ARM1/(ARM1+ARM2),r=.055,LT=ARM1+ARM2,row=[];
 for(let i=0;i<=52;i++){const u=i/52,l=(u-ke)*LT;if(l<-r){aC.copy(aE).addScaledVector(U,l);aT.copy(U)}else if(l>r){aC.copy(aE).addScaledVector(W,l);aT.copy(W)}else{const q=(l+r)/(2*r);aC.copy(aE).addScaledVector(U,-r*(1-q)*(1-q)).addScaledVector(W,r*q*q);aT.copy(U).multiplyScalar(1-q).addScaledVector(W,q).normalize()}aN.crossVectors(aT,aX).normalize();row.push([aC.x,aC.y,aC.z,aN.x,aN.y,aN.z,armAt(u,1)*.88,armAt(u,2)*.88])}
 A.skin.set((u,v)=>{const q=row[Math.round(u*52)],k=v*6.28319,c=Math.cos(k)*q[6],e=Math.sin(k)*q[7];return[q[0]+aX.x*c+q[3]*e,q[1]+aX.y*c+q[4]*e,q[2]+aX.z*c+q[5]*e]});
 // the hand follows the forearm, with a relaxed wrist
 const tw=s*(1.15*wi+.15*ws+1.9*sg);aT.copy(W).negate();aN.copy(aX).multiplyScalar(s).applyAxisAngle(aT,tw);aC.crossVectors(aN,aT);aM.makeBasis(aN,aT,aC);A.hand.quaternion.setFromRotationMatrix(aM);A.hand.scale.setScalar(.92);A.hand.rotateX(-.16-.12*sg-.10*b2*(1-ws)-.12*ws*Math.cos(ph*.5));A.hand.position.copy(aH).addScaledVector(W,-.004)}
// Tail: one smooth skin rebuilt along a moving spine every frame
const TR=54,tail=sheet(TR,28,null,C.tail,mer);
tail.tint(k=>k.set(0xf4b0e0));
const spine=Array.from({length:TR+1},()=>[0,0,0,0]);
// Tail fins: two long ribbons, each point trailing the one before
const fluke=new T.Group();mer.add(fluke);
const RN=44,FP=5,FW=.98,VS=[0,.022],FT=[-1,-1];for(let k=0;k<FP;k++)for(const f of[k?.0:.115,.13,.3,.5,.7,.87,k<FP-1?1:.885]){VS.push((k+f)/FP);FT.push(k)}VS.push(.978,1);FT.push(-1,-1);
const ribs=[-1,1].map(s=>{const n=VS.length-1,o=sheet(RN,n,null,C.rib,fluke,null,VS);o.tint((k,u,v)=>{const p=FT[Math.round(v*n)];k.set(p<0||u>.985?INK:p%2?0xf6c6e8:0xfcdcf2)});return{s,o}});
const tailR=u=>{const P=[[0,.20],[.045,.322],[.09,.352],[.17,.338],[.30,.272],[.46,.195],[.58,.165],[.68,.142],[.82,.085],[.94,.045],[1,.034]];let i=0;while(i<P.length-2&&P[i+1][0]<u)i++;const a=P[i],b=P[i+1],m=j=>{const p=P[Math.max(0,j-1)],q=P[Math.min(P.length-1,j+1)];return(q[1]-p[1])/(q[0]-p[0])},d=b[0]-a[0],q=(u-a[0])/d,q2=q*q,q3=q2*q;return a[1]*(2*q3-3*q2+1)+m(i)*d*(q3-2*q2+q)+b[1]*(3*q2-2*q3)+m(i+1)*d*(q3-q2)};
function drawTail(ph,up,go,turn){let y=-.03,z=0,x=0;const L=3.9,ds=L/TR,k=(.13+go*.2)*(.72+.28*Math.sin(ph*.31));for(let i=0;i<=TR;i++){const u=i/TR,th=-up*1.42*(1-ease(u*1.05)*.92)+Math.sin(ph-u*3.7)*k*(.1+u*1.55),r=tailR(u);spine[i]=[x,y,z,th,r];y+=Math.sin(th)*ds;z-=Math.cos(th)*ds;x+=turn*u*ds*1.1}
 tail.set((u,v)=>{const q=spine[Math.round(u*TR)],a=v*6.28319+Math.PI,c=Math.cos(a)*q[4]*mix(.66,.86,clamp(u*2.5,0,1)),s=Math.sin(a)*q[4];return[q[0]+s,q[1]+Math.cos(q[3])*c,q[2]+Math.sin(q[3])*c]});
 const e=spine[TR-1];fluke.position.set(e[0],e[1],e[2]);fluke.rotation.x=up*.1-Math.sin(ph-3.9)*k*.6;
 for(const{s,o}of ribs)o.set((u,v)=>{const w=(.05+.43*Math.pow(Math.sin(Math.min(1,u*1.75)*1.571),1.4))*Math.pow(1-ease((u-.45)/.55),.8)+.004,q=v-.5,cx=s*(.95*Math.sin(Math.min(1,u*1.5)*1.571)+.30*u-.22*Math.sin(u*5.6-.4)*u)+turn*u*u*2.2,wy=Math.sin(ph-4.3-u*3.9+s*.4)*(.12+go*.16)*u*1.7+Math.sin(ph*.6-u*6+s)*.07*u;return[cx+s*q*w*1.05,wy+Math.cos(q*3.14)*w*.13+q*w*.25*Math.sin(ph-u*3),-u*3.3+q*w*.7]})}
mer.scale.setScalar(1.35);
// Hair physics: guide strands simulated in the world (weight, water drag, currents, collisions with her body), with fine locks drawn between them
const HG=11,HM=15,HL=44,HR=22,HS=6,HSEG=.285, hairD=flat(0xffffff,'vec3(.78,.82,.90)',{vertexColors:true}), hairI=inkM('.0085','normal');
const guides=Array.from({length:HG},(_,g)=>{const a=(g/(HG-1)-.5)*3.5,x=Math.sin(a),z=-Math.cos(a),l=1-.16*Math.pow(Math.abs(g/(HG-1)-.5)*2,2);return{a,seg:HSEG*l,rest:Array.from({length:HM},(_,i)=>{const s=i*HSEG*l/1.35,q=Math.min(1,s/.5);return new T.Vector3(x*(i?.152+.085*q+.17*s+.03*Math.sin(s*3.2):.045),i?1.745-s:1.787,z*(i?.175+.05*q:.05)-.032-.05*s-.05*Math.sin(s*2.6))}),p:Array.from({length:HM},()=>new T.Vector3()),o:Array.from({length:HM},()=>new T.Vector3())}});
const locks=Array.from({length:HL},(_,i)=>{const h=n=>{const v=Math.sin(i*127.1+n*311.7)*43758.5;return v-Math.floor(v)};return{g:clamp(i/(HL-1)*(HG-1)+(h(1)-.5)*.5,0,HG-1.001),off:(i%3-1)*.034+(h(2)-.5)*.02,len:.70+.3*h(3)-(i%3===0?.1:0),w:.066+.05*h(4),ph:Math.floor(i/4)*1.35+h(5)*.7,c:i%4===1?1:0}});
const hv=(HR+1)*(HS+1)*HL,hp=new Float32Array(hv*3),hn=new Float32Array(hv*3),hairG=new T.BufferGeometry();
{const c=new Float32Array(hv*3),ix=[],k=new T.Color();locks.forEach((l,n)=>{for(let r=0;r<=HR;r++)for(let j=0;j<=HS;j++){const v=(n*(HR+1)+r)*(HS+1)+j;k.set(l.c?0x79e0dd:0x8dfde9);k.toArray(c,v*3);if(r<HR&&j<HS){const b=v+HS+1;ix.push(v,b,v+1,b,b+1,v+1)}}});hairG.setAttribute('position',new T.BufferAttribute(hp,3));hairG.setAttribute('normal',new T.BufferAttribute(hn,3));hairG.setAttribute('color',new T.BufferAttribute(c,3));hairG.setIndex(ix)}
const hairM=new T.Mesh(hairG,hairD),hairL=new T.Mesh(hairG,hairI);hairM.castShadow=true;for(const o of[hairM,hairL]){o.frustumCulled=false;scene.add(o)}
const hA=new T.Vector3(),hB=new T.Vector3(),hC=new T.Vector3(),hT=new T.Vector3(),hO=new T.Vector3(),hN=new T.Vector3(),caps=[[new T.Vector3(),new T.Vector3(),.262],[new T.Vector3(),new T.Vector3(),.335],[new T.Vector3(),new T.Vector3(),.42]];let hairReady=false,hairAcc=0;
function hairStep(h,t){const M=body.matrixWorld;for(let g=0;g<HG;g++){const G=guides[g];for(let i=0;i<HM;i++){const p=G.p[i],o=G.o[i];hA.copy(G.rest[i]).applyMatrix4(M);if(i<2){p.copy(hA);o.copy(p);continue}
   const wet=p.y<U.surf,dr=wet?.925:.972,vx=(p.x-o.x)*dr,vy=(p.y-o.y)*dr,vz=(p.z-o.z)*dr;o.copy(p);const u=i/HM,f=wet?2.6:1.1;
   p.x+=vx+(Math.sin(t*.9+p.z*.8+i*.35)+.6*Math.sin(t*1.7-i*.5+g*.4))*f*u*h*h;p.z+=vz+(Math.cos(t*.8+p.x*.7-i*.3)+.5*Math.sin(t*1.4+i*.45+g*.7))*f*u*h*h;p.y+=vy+(wet?clamp((U.surf-.25-p.y)*1.6,-1.5,2.2)+Math.sin(t*1.1-i*.55+g*.5)*1.6*u:-7.5)*h*h;
   p.lerp(hA,.05*Math.pow(1-u,2.2)+.0022)}}
  for(let k=0;k<5;k++)for(let g=0;g<HG;g++){const G=guides[g];for(let i=1;i<HM;i++){const a=G.p[i-1],b=G.p[i];hB.subVectors(b,a);const d=hB.length()||.001,e=(d-G.seg)/d;if(i<2)continue;if(i===2)b.addScaledVector(hB,-e);else{a.addScaledVector(hB,e*.5);b.addScaledVector(hB,-e*.5)}}
   if(g)for(let i=3;i<HM;i++){const a=guides[g-1].p[i],b=G.p[i];hB.subVectors(b,a);const d=hB.length()||.001,mx=.2+i*.034,mn=.07+i*.013,e=d>mx?(d-mx)/d*.22:d<mn?(d-mn)/d*.25:0;if(e){a.addScaledVector(hB,e*.5);b.addScaledVector(hB,-e*.5)}}
   if(k>2)for(let i=2;i<HM;i++){const p=G.p[i];for(const[a,b,r]of caps){hB.subVectors(b,a);const u=clamp(hC.subVectors(p,a).dot(hB)/hB.lengthSq(),0,1);hC.copy(a).addScaledVector(hB,u);hB.subVectors(p,hC);const d=hB.length()||.001;if(d<r)p.copy(hC).addScaledVector(hB,r/d)}}}}
function drawHair(dt,t){mer.updateMatrixWorld(true);const M=body.matrixWorld;U.surf=wave(me.x,me.z);
 caps[0][0].set(0,1.625,-.03).applyMatrix4(M);caps[0][1].set(0,1.465,-.02).applyMatrix4(M);caps[1][0].set(0,.98,-.02).applyMatrix4(M);caps[1][1].set(0,.1,0).applyMatrix4(M);const q=spine[16];caps[2][0].set(0,.0,-.02).applyMatrix4(mer.matrixWorld);caps[2][1].set(q[0],q[1],q[2]).applyMatrix4(mer.matrixWorld);
 hA.copy(guides[0].rest[0]).applyMatrix4(M);const jump=!hairReady||hA.distanceTo(guides[0].p[0])>4;if(jump){for(const G of guides)G.rest.forEach((r,i)=>{G.p[i].copy(r).applyMatrix4(M);G.o[i].copy(G.p[i])});hairReady=true;for(let i=0;i<40;i++)hairStep(1/60,t)}
 hairAcc=Math.min(.07,hairAcc+dt);while(hairAcc>=1/60){hairStep(1/60,t);hairAcc-=1/60}
 const at=(l,s,out)=>{const g=l.g|0,f=l.g-g,A=guides[g].p,B=guides[g+1].p,i=Math.min(HM-2,s|0),u=s-i,a0=Math.max(0,i-1),a3=Math.min(HM-1,i+2),u2=u*u,u3=u2*u,w0=(-u3+2*u2-u)/2,w1=(3*u3-5*u2+2)/2,w2=(-3*u3+4*u2+u)/2,w3=(u3-u2)/2;for(const k of['x','y','z']){const a=A[a0][k]*w0+A[i][k]*w1+A[i+1][k]*w2+A[a3][k]*w3,b=B[a0][k]*w0+B[i][k]*w1+B[i+1][k]*w2+B[a3][k]*w3;out[k]=a+(b-a)*f}return out};
 const ax=caps[0][1],ay=caps[1][1];let k=0;for(const l of locks){const S=(HM-1)*l.len;for(let r=0;r<=HR;r++){const u=r/HR,s=u*S;at(l,s,hA);at(l,Math.min(HM-1,s+.4),hB);at(l,Math.max(0,s-.4),hC);hT.subVectors(hB,hC).normalize();hO.copy(ax).lerp(ay,clamp(u*1.3,0,1));hO.subVectors(hA,hO);hO.addScaledVector(hT,-hO.dot(hT)).normalize();hN.crossVectors(hT,hO);
   const ed=Math.min(1,.25+u*4.5),wd=l.w*ed*Math.pow(1-u,.55)*1.35+.0015,wv=(Math.sin(u*11+l.ph+t*.6)*.085+Math.sin(u*19+l.ph*2.-t*.5)*.02)*Math.min(1,u*2.2);hA.addScaledVector(hO,l.off*ed+.02).addScaledVector(hN,wv);
   for(let j=0;j<=HS;j++){const a=j/HS*6.28319,c=Math.cos(a),d=Math.sin(a);hp[k]=hA.x+(hN.x*c+hO.x*d*.36)*wd;hp[k+1]=hA.y+(hN.y*c+hO.y*d*.36)*wd;hp[k+2]=hA.z+(hN.z*c+hO.z*d*.36)*wd;const m=Math.hypot(c*.36,d);hn[k]=(hN.x*c*.36+hO.x*d)/m;hn[k+1]=(hN.y*c*.36+hO.y*d)/m;hn[k+2]=(hN.z*c*.36+hO.z*d)/m;k+=3}}}
 hairG.attributes.position.needsUpdate=hairG.attributes.normal.needsUpdate=true;hairM.visible=hairL.visible=mer.visible}

const note=new T.Mesh(new T.RingGeometry(.975,1,96,1).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:0xffe6ae,transparent:true,opacity:.5,side:2,depthTest:false,blending:2}));note.renderOrder=2;scene.add(note);

// ---------- Ships ----------
function hull(l,w,h){const g=new T.BoxGeometry(w,h,l,4,5,14),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const f=z/l*2,v=y/h+.5;if(Math.abs(Math.abs(x)-w/2)<.01)u.setXY(i,z*.16,v*1);x*=(f>0?1-Math.pow(f,2.6)*.95:1-f*f*.22)*(.38+.62*Math.pow(v,.55));y+=f*f*h*(f<0?.42:.3)*v;p.setXYZ(i,x,y,z+(f>0?v*f*1.2:-v*f*f*-.0))}g.computeVertexNormals();return g}
function sailGeo(w,h){const g=new T.PlaneGeometry(w,h,8,6),p=g.attributes.position;for(let i=0;i<p.count;i++){const u=p.getX(i)/w*2,v=p.getY(i)/h*2;p.setXYZ(i,p.getX(i)*(1-.1*v),p.getY(i)-(v<-.9?(1-u*u)*-.25:0),(1-u*u*.75)*(1-v*v*.8)*1.15)}g.computeVertexNormals();return g}
const shipBase={};
function buildShip(boss){const in_=new T.Group(),HM=boss?M.bhull:M.wood,TR_=boss?M.red:M.dark;
 mesh(hull(11,4.3,3),HM,0,.6,0,in_);mesh(box(3.5,.12,7),M.deck,0,1.95,-.3,in_);mesh(box(3.5,1.5,2.5),HM,0,2.75,-4.15,in_);mesh(box(3.7,.16,2.8),M.deck,0,3.55,-4.15,in_);mesh(box(1.7,.1,1.6),M.deck,0,2.32,4.4,in_);
 mesh(box(3.6,.2,.12),M.gold,0,3.1,-5.42,in_);mesh(box(3.6,.2,.12),M.gold,0,2.25,-5.42,in_);for(let i=-1;i<2;i++){mesh(box(.62,.6,.08),M.gold,i*1.05,2.68,-5.42,in_);mesh(box(.46,.44,.1),M.lamp,i*1.05,2.68,-5.44,in_)}mesh(box(.14,2.4,1),M.dark,0,.2,-5.7,in_);
 for(const s of[-1,1]){mesh(box(.13,.2,7.9),M.gold,s*2.08,1.72,-1.1,in_);mesh(box(.1,.14,7.2),TR_,s*2.02,2.6,-.2,in_);for(let k=0;k<9;k++)mesh(box(.09,.6,.09),TR_,s*2.02,2.3,-3.5+k*.86,in_);
  mesh(box(.1,.12,2.9),M.gold,s*1.8,4.15,-4.15,in_);for(let k=0;k<4;k++)mesh(box(.08,.55,.08),TR_,s*1.8,3.88,-5.3+k*.8,in_);
  for(let k=0;k<4;k++){mesh(box(.1,.58,.62),boss?M.red:M.black,s*2.04,1.18,-3.2+k*1.75,in_);mesh(cyl(.13,.17,.75),M.iron,s*2.25,1.18,-3.2+k*1.75,in_).rotation.z=Math.PI/2}}
 rod([0,2.5,4.9],[0,4.6,9],.13,M.dark,in_,6);mesh(new T.SphereGeometry(.26,8,6),M.gold,0,2.35,6.6,in_).scale.z=1.6;
 for(const[z,h,big]of[[1.9,8.4,0],[-2.1,10.2,1]]){mesh(cyl(.12,.22,h),M.dark,0,1.9+h/2,z,in_);const a=boss?M.bsail:M.sail,b=boss?M.bmark:M.mark;mesh(sailGeo(5,3.5),big?b:a,0,1.9+h*.42,z+.16,in_);mesh(sailGeo(3.8,2.3),a,0,1.9+h*.77,z+.16,in_);
  for(const[y,w]of[[.63,5.2],[.23,5],[.9,4],[.66,4.1]])mesh(cyl(.07,.07,w),M.dark,0,1.9+h*y,z+.12,in_).rotation.z=Math.PI/2;
  mesh(cyl(.55,.4,.55,9),M.dark,0,1.9+h*.68,z,in_);
  for(const s of[-1,1]){for(let k=0;k<3;k++)rod([s*2.05,2.5,z-1+k*.8],[s*.12,1.9+h*.68,z],.025,M.rope,in_,3);for(let k=1;k<7;k++){const u=k/8;rod([s*(2.05-1.93*u),2.5+(h*.68-.6)*u,z-1*(1-u)],[s*(2.05-1.93*u),2.5+(h*.68-.6)*u,z+.6*(1-u)],.02,M.rope,in_,3)}}}
 rod([0,10.2,1.9],[0,4.5,8.8],.025,M.rope,in_,3);rod([0,12,-2.1],[0,10.2,1.9],.025,M.rope,in_,3);rod([0,11.6,-2.1],[0,4,-5.3],.025,M.rope,in_,3);
 for(const s of[-1,1]){rod([s*1.7,3.6,-5.4],[s*1.7,4.5,-5.7],.05,M.iron,in_);mesh(box(.32,.44,.32),M.lamp,s*1.7,4.65,-5.7,in_);mesh(new T.ConeGeometry(.28,.22,4),M.iron,s*1.7,4.98,-5.7,in_)}
 const wh=mesh(new T.TorusGeometry(.45,.06,5,12),M.dark,0,4.35,-3.5,in_);for(let i=0;i<3;i++)mesh(box(.05,1.2,.05),M.dark,0,4.35,-3.5,in_).rotation.z=i*1.05;
 for(const[x,z]of[[1.2,3.2],[-1.3,-.5],[1.3,-1.9]]){mesh(cyl(.3,.3,.75,9),M.wood,x,2.4,z,in_);mesh(cyl(.33,.33,.1,9),M.iron,x,2.5,z,in_)}
 const coat=[M.red,M.sail,M.black,M.coral,M.moss],hat=M.black;for(let i=0;i<6;i++){const c=new T.Group();for(const s of[-1,1]){mesh(cyl(.09,.08,.4,6),M.black,s*.11,.2,0,c);const a=mesh(cyl(.07,.06,.55,6),coat[i%5],s*.3,.72,.05,c);a.rotation.z=s*(i%2?.4:2.4)}mesh(cyl(.19,.25,.6,8),coat[i%5],0,.68,0,c);mesh(cyl(.26,.26,.08,8),M.gold,0,.5,0,c);mesh(new T.IcosahedronGeometry(.2,1),M.skin,0,1.14,0,c);if(i%3===1)mesh(cyl(.16,.21,.16,8),M.red,0,1.3,0,c);else{mesh(cyl(.4,.33,.09,3),hat,0,1.28,0,c);mesh(cyl(.13,.18,.18,7),hat,0,1.36,0,c)}
  c.position.set([1,-1,1.1,-1.2,0,.9][i],i>3?3.62:2,[2.6,1.2,-.2,-1.6,-4.1,-4.6][i]);c.rotation.y=i*1.7;in_.add(c)}
 return outline(merge(in_))}
function makeShip(boss){const b=shipBase[+boss]||(shipBase[+boss]=buildShip(boss)),g=new T.Group();for(const c of b.children){const o=c.clone();g.add(o)}
 const f=mesh(new T.PlaneGeometry(2.3,1.35,9,3).translate(1.15,0,0),M.black,0,12.6,-2.1,g);f.rotation.y=Math.PI*1.5-.4;g.userData.f=f;
 if(boss)g.scale.setScalar(1.45);scene.add(g);return g}
