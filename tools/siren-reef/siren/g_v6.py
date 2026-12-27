s=open('v2.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("// ---------- Scene ----------"); j=s.index("function addShip(boss)")
s=s[:i]+open('gfx.js').read()+s[j:]
# particles
i=s.index("const bitG="); j=s.index("function dropLoot")
s=s[:i]+"""const bitG=box(1.5,.3,.6), ballG=new T.SphereGeometry(1,12,8), planks=M.wood;
const spr=o=>new T.SpriteMaterial({transparent:true,depthWrite:false,...o});
const white=spr({map:soft('rgba(255,255,250,.95)','rgba(244,255,250,.6)'),opacity:.85}), spark=spr({map:soft('rgba(255,244,205,1)','rgba(255,205,110,.35)'),blending:2});
const notes=['\\u266a','\\u266b'].map(c=>spr({map:tex(64,64,g=>{g.font='54px serif';g.textAlign='center';g.textBaseline='middle';g.shadowColor='#ffb14a';g.shadowBlur=9;g.fillStyle='#fff3cf';g.fillText(c,32,34)}),blending:2}));
function burst(x,y,z,n,pow,m=white,size=.4,up=0){for(let i=0;i<n&&bits.length<240;i++){const sp=m.isSpriteMaterial,o=sp?new T.Sprite(m):mesh(bitG,m);o.position.set(x,y,z);o.scale.setScalar(.01);scene.add(o);const a=rnd(0,6.28),v=rnd(.2,1)*pow;bits.push({o,x:Math.sin(a)*v*.6,y:rnd(.5,1)*pow,z:Math.cos(a)*v*.6,l:1,s:rnd(.5,1)*size*(sp?2.4:1),sp,up})}}
let crate;function makeCrate(){if(!crate){const g=new T.Group();mesh(box(1.4,1.4,1.4),M.deck,0,0,0,g);for(const s of[-1,1])for(const q of[-1,1]){mesh(box(1.56,.2,.2),M.dark,0,s*.68,q*.68,g);mesh(box(.2,1.56,.2),M.dark,s*.68,0,q*.68,g);mesh(box(.2,.2,1.56),M.dark,s*.68,q*.68,0,g)}mesh(box(.5,.5,1.5),M.gold,0,0,0,g);for(let i=0;i<6;i++)mesh(new T.IcosahedronGeometry(.24,0),i%3?M.gold:M.pearl,Math.sin(i)*.36,.78,Math.cos(i*2)*.36,g);crate=merge(g)}const g=new T.Group();for(const c of crate.children)g.add(c.clone());return g}
"""+s[j:]
i=s.index("const g=new T.Group();mesh(box(1.5,1.5,1.5)"); j=s.index("scene.add(g);",i)
s=s[:i]+"const g=makeCrate();"+s[j:]
r("o:mesh(bitG,M.iron,s.x,3,s.z,scene)","o:mesh(ballG,M.iron,s.x,3,s.z,scene)")
# draw
r("S.mode==='play')return;","S.mode==='play')return;") if False else None
r("function draw(dt){drawSea();const t=S.t;","""let slow=0,frames=0;const tmpV=new T.Vector3(),neckE={x:0,y:0,z:0};
function draw(dt){const t=S.t,title=S.mode==='start';hairU.value=t;
 // If the phone struggles, drop sharpness first, then shadows
 if(dt>0){frames++;slow+=dt;if(frames===50){const f=slow/50;if(f>.027&&frames){if(PR>1.05){PR=Math.max(1,PR-.35);R.setPixelRatio(PR);size()}else if(f>.036&&key.castShadow)key.castShadow=false}frames=slow=0}}
 for(const g of gulls){const a=t*g.v+g.p;g.g.position.set(Math.sin(a)*g.r,g.h+Math.sin(t*.7+g.p)*1.5,Math.cos(a)*g.r);g.g.rotation.set(0,a+Math.PI/2,-.3);const f=Math.sin(t*6+g.p)*(.25+.3*(Math.sin(t*.8+g.p)>0));g.w[0].rotation.z=-f;g.w[1].rotation.z=f}
 palms.forEach((p,i)=>{p.rotation.z=Math.sin(t*1.1+i)*.05;p.rotation.x=Math.sin(t*.8+i*2)*.04});
 for(const s of ships){const f=s.g.userData.f;if(f){const p=f.geometry.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,Math.sin(p.getX(i)*2.6-t*7)*.2*p.getX(i));p.needsUpdate=true}}
 if(me.sing>.3&&Math.random()<dt*5)burst(me.x+rnd(-.6,.6),wave(me.x,me.z)+3.4,me.z,1,2.4,notes[Math.random()*2|0],.62,1);
 for(const s of ships)if(s.lured&&!s.sink&&Math.random()<dt*9)burst(s.x+rnd(-2,2),rnd(3,7),s.z+rnd(-3,3),1,1.6,spark,.5,1);
 for(const l of loot)if(Math.random()<dt*2)burst(l.x,wave(l.x,l.z)+1.4,l.z,1,1.6,spark,.35,1);""")
r("b.l-=dt*.9;b.y-=dt*14;","b.l-=dt*(b.up?.55:.9);b.y-=dt*(b.up?.4:14);")
r("b.o.scale.setScalar(Math.max(.001,b.s*b.l));b.o.rotation.x+=dt*4;","b.o.scale.setScalar(Math.max(.001,b.s*(b.up?Math.min(1,(1-b.l)*6)*Math.min(1,b.l*3):b.sp?(1.5-b.l)*Math.min(1,b.l*2.5):b.l)));if(!b.sp)b.o.rotation.x+=dt*4;")
i=s.index(" const go=Math.min(1,me.v/TUNE.swim)"); j=s.index(" note.visible=",i)
s=s[:i]+""" const go=title?0:Math.min(1,me.v/TUNE.swim),sg=title?0:me.sing,upT=Math.max(sg*(1-go*.75),1-ease(go*1.25));upS+=(upT-upS)*(1-Math.exp(-dt*(upT>upS?2.6:3.2)));if(title)upS=1;const up=upS;
 // Idle: after a moment she settles, turns part way to face you, and cycles through small gestures. Any input ends it at once.
 {if(idle.wt&&!title){idle.k=1;idle.t=0}idle.wt=title;const calm_=title||S.mode==='play'&&me.v<.9&&me.sing<.08&&me.dive<.2&&!ships.some(s=>!s.sink&&(s.lured||s.alert>.35));idle.t=calm_?idle.t+dt:0;const e=1-Math.exp(-dt*(calm_?2:7)),T_=(idle.t-3)%22,on=calm_&&idle.t>3;
  idle.k+=((calm_&&!title&&idle.t>2.2?1:0)-idle.k)*(1-Math.exp(-dt*(calm_?1.3:6)));idle.look+=((on?bell(T_,1,6,.8):0)-idle.look)*e;idle.hair+=((on?bell(T_,7.5,12.6,.7):0)-idle.hair)*(calm_?1-Math.exp(-dt*4):e);idle.hu=clamp(((T_-8.3)%2.1)/1.7,0,1);idle.reach+=((on?bell(T_,15,19.5,1.1):0)-idle.reach)*e;
  // eyes: blinks at uneven intervals, a wandering glance, heavy lids while she sings
  blinkT-=dt;if(blinkT<0)blinkT=2.2+Math.random()*3.4;const bk=Math.max(0,1-Math.abs(blinkT-.10)/.10),dreamy=.34*me.sing+.42*idle.hair+.8*idle.reach;faceU.blink.value+=(Math.max(bk,dreamy)-faceU.blink.value)*(1-Math.exp(-dt*38));const gx=idle.look*.95*Math.sin((T_-1)*1.45+.35)+.45*Math.sin(t*.37)*Math.sin(t*.83),gy=-.7*idle.hair+.25*Math.sin(t*.51),gz=1-Math.exp(-dt*12);faceU.gaze.value.x+=(gx-faceU.gaze.value.x)*gz;faceU.gaze.value.y+=(gy-faceU.gaze.value.y)*gz;faceU.sing.value+=(me.sing*(.75+.25*Math.sin(t*5.2))-faceU.sing.value)*(1-Math.exp(-dt*10));
  const N_=neckE,ti=title?1:up*(1-me.sing*.5),br=Math.sin(t*1.45-.9);N_.y=(Math.sin(t*.43)*.13+idle.look*.62*Math.sin((T_-1)*1.45))*ti-idle.hair*.16-swayT*.9*(1-up);N_.x=(.03*br+.05*Math.sin(t*.6))*ti+idle.hair*.13-idle.reach*.28-(1-up)*.42+me.sing*-.12;N_.z=(Math.sin(t*.57)*.05)*ti+idle.hair*.17;bones[11].rotation.set(N_.x*.45,N_.y*.42,N_.z*.5);bones[5].rotation.set(N_.x*.55,N_.y*.58,N_.z*.5)}const mv=1-up,rate=(.30+.48*go)*mv,was=swP;swP=(swP+dt*rate)%1;kick=1.05*beat(swP,.84,.10)+.45*beat(swP,.36,.10);ph+=dt*(1.7*(1-mv)+12.566*rate);ph+=wrap(12.566*swP+2.57-ph)*Math.min(1,dt*3)*mv;const hit=c=>mv>.5&&me.dive<.45&&(was<c&&swP>=c||was>swP&&(c>was||c<=swP));
 if(hit(.46))for(const h of hands){h.getWorldPosition(tmpV);const y=wave(tmpV.x,tmpV.z);ripple(tmpV.x,tmpV.z,1.15);burst(tmpV.x,y+.05,tmpV.z,5,2.6,white,.16)}
 if(hit(.93)){const x=me.x+Math.sin(me.a)*2.7,z=me.z+Math.cos(me.a)*2.7;ripple(x,z,.8);burst(x,wave(x,z),z,4,2.2,white,.14)}
 if(hit(.86)&&tl.ok&&tl.f[0].p[4].y>tl.surf-1.3){const x=tl.f[0].p[4].x,z=tl.f[0].p[4].z;ripple(x,z,1.5);burst(x,wave(x,z),z,9,3.6,white,.24)}
 if(mv<.4&&me.dive<.3&&t>ripT){ripT=t+1.15;ripple(me.x,me.z,1.7)}for(const r of U.rng.value)r.z+=dt*.62;float(mer,me.x,me.z,title?camYaw+Math.PI+.42:me.a+wrap(camYaw+Math.PI+.75-me.a)*ease(idle.k),1.6,.9,(title?.5:.15+up*.12)-me.dive*2.9);{const f=.15*Math.sin(6.283*(swP-.65))*mv;mer.position.x+=Math.sin(me.a)*f;mer.position.z+=Math.cos(me.a)*f;mer.position.y+=(.17*beat(swP,.68,.15)-.12*beat(swP,.95,.17))*mv}mer.scale.setScalar(1.35);S.blink=Math.max(0,(S.blink||0)-dt);mer.visible=!(S.blink>0&&Math.sin(t*26)>.4);
 body.rotation.x=(1-up)*1.36+.05+(-.17*beat(swP,.68,.15)+.13*beat(swP,.92,.13))*mv;body.rotation.z=(Math.sin(t*.725)*.05+idle.hair*.05)*up;body.rotation.y=Math.sin(t*.5)*.07*up;body.rotation.x-=tl.rec*(.10*up+.05);body.rotation.x-=(idle.reach*.13-.02*Math.sin(t*1.45-.9))*up;{ // squash and stretch, and a spine that bends, twists and leans
  const br=Math.sin(t*1.45-.9),k=1+.028*br*up+.06*idle.reach+mv*(.085*beat(swP,.93,.13)-.07*beat(swP,.70,.13))+me.dive*.04,w=1/Math.sqrt(k);body.scale.set(w,k,w*(1+.012*br));
  const c=bones[6].rotation,sm=1-Math.exp(-dt*9),x_=(-.05*br-.20*idle.reach+.05*idle.hair)*up+mv*(-.10-.34*beat(swP,.68,.14)+.24*beat(swP,.92,.14)),y_=(Math.sin(t*.5+.6)*.11+idle.look*.16*Math.sin((idle.t-4)*1.45))*up+swayT*.55*mv,z_=(Math.sin(t*.725+.8)*.085-idle.hair*.10)*up-swayT*.5*mv;c.x+=(x_-c.x)*sm;c.y+=(y_-c.y)*sm;c.z+=(z_-c.z)*sm}mer.position.y+=(.075*Math.sin(t*1.45-.6)+.10*idle.reach)*up*(title?.6:1);
 {const sp=1-Math.exp(-dt*2.4);lagU.value.x+=(clamp(bank*.42,-.16,.16)-lagU.value.x)*sp;lagU.value.z+=(-.05*go-lagU.value.z)*sp}
 for(const a of arms)drawArm(a,t,mv,sg*(1-.75*go),swP,swayT);
 swayT+=(clamp(bank*.7,-.3,.3)-swayT)*(1-Math.exp(-dt*2));drawTail(dt,ph,up,go,swayT+up*(.10*Math.sin(t*.66)+.05*Math.sin(t*1.1)),kick);drawHair(dt,t);
"""+s[j:]
r("D=(tall?14.5:13)+me.sing*3","D=title?(tall?5.6:6.2):(tall?13.5:12.5)+me.sing*3")
r("Math.max(wave(cx,cz)+2.5,6.4+me.sing)","Math.max(wave(cx,cz)+(title?1.4:2.5),title?3.2:6+me.sing)")
r("S.mode==='start'?(tall?-5:1):2.2","title?(tall?-3.3:-1.3):2.2")
i=s.index(" sky.position.copy(cam.position);"); j=s.index("cam.updateMatrixWorld()",i)
s=s[:i]+""" sky.position.copy(cam.position);glow.position.copy(cam.position).addScaledVector(sunDir,300);far.position.set(cam.position.x,0,cam.position.z);
 {const fx=Math.round((me.x+Math.sin(camYaw)*20)/2)*2,fz=Math.round((me.z+Math.cos(camYaw)*20)/2)*2;key.target.position.set(fx,0,fz);key.position.copy(keyDir).multiplyScalar(90).add(key.target.position)}
 drawSea();"""+s[j:]
r('<div id="hurt"></div>','<div id="vig"></div><div id="hurt"></div>')
r("#hurt{position","#vig{position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,#07363f00 58%,#07363f66 115%)}\n#hurt{position")
r("Low-poly sea at golden hour with rolling waves.","Stylised low-poly art at golden hour: rolling reflective waves, painted clouds, detailed ships and real shadows.")

s=s.replace("x:0,z:-22,","x:-2,z:-32,")
# ---- camera: steady steering, right-thumb look, smoothed follow
r("let camYaw=Math.PI,","let camYaw=Math.PI, yawV=0, pitch=0, looked=0, bank=0, blinkT=2, swP=0, kick=0, ripT=0, swayT=0, ph=0, upS=1, cy0=null, ty0=0,")
r("if(m){const df=wrap(me.a-camYaw);if(Math.abs(df)<2.5)camYaw+=df*Math.min(1,dt*1.5)}",
"""// Push sideways and the view turns at a steady rate; pull back and it holds still. Looking by hand takes over for a moment.
 {const sx=clamp(ix,-1,1),e=Math.max(0,Math.abs(sx)-.18)/.82,back=clamp(1-Math.max(0,iy)*1.4,0,1);looked=Math.max(0,looked-dt);const want=m&&looked<=0&&look.id===null?-Math.sign(sx)*e*e*TUNE.turn*back:0;yawV+=(want-yawV)*(1-Math.exp(-dt*4.5));camYaw+=yawV*dt;if(looked<=0&&look.id===null&&m)pitch+=(0-pitch)*(1-Math.exp(-dt*.8))}""")
r("diveSwim:10,","diveSwim:10,turn:1.35,look:.0062,")
r("me.a+=wrap(want-me.a)*Math.min(1,dt*5)","const da=wrap(want-me.a)*(1-Math.exp(-dt*7));me.a+=da;bank+=(clamp(da/Math.max(dt,.001)*.16,-.5,.5)-bank)*(1-Math.exp(-dt*3.2))")
r("$('c').addEventListener('pointerdown',e=>{if(S.mode!=='play'||st.id!==null)return;","""const look={id:null,x:0,y:0};
$('c').addEventListener('pointerdown',e=>{if(S.mode!=='play')return;if(e.pointerType==='mouse'||e.clientX>innerWidth*.52||st.id!==null){if(look.id===null){look.id=e.pointerId;look.x=e.clientX;look.y=e.clientY;try{$('c').setPointerCapture(e.pointerId)}catch(_){}}return}""")
r("$('c').addEventListener('pointermove',e=>{","$('c').addEventListener('pointermove',e=>{if(e.pointerId===look.id){camYaw-=(e.clientX-look.x)*TUNE.look;pitch=clamp(pitch+(e.clientY-look.y)*.005,-.55,.9);look.x=e.clientX;look.y=e.clientY;yawV=0;looked=1.1;return}")
r("const lift=e=>{if(e&&","const lift=e=>{if(!e||e.pointerId===look.id)look.id=null;if(e&&")
i=s.index(" cam.position.set(cx+rnd"); j=s.index(" sky.position.copy(cam.position);glow",i)
s=s[:i]+""" // The camera height glides instead of bouncing with every wave, and rises early to clear rocks
 let hy=Math.max(wave(cx,cz)*.5+(title?2.2:3),(title?3.2:6+me.sing)+pitch*8);
 if(!title)for(const r of rocks){const q=Math.hypot(r.x-cx,r.z-cz);if(q<r.r+6)hy=Math.max(hy,6+(r.r*2.6-3.5)*clamp((r.r+6-q)/3.5,0,1))}
 {const q=Math.hypot(cx,cz);if(q<18&&!title)hy=Math.max(hy,6+8*clamp((18-q)/5,0,1))}
 const ty=title?(tall?-3.3:-1.3):2.2-me.dive*.8,ek=1-Math.exp(-dt*3.2);if(cy0===null||title){cy0=hy;ty0=ty}cy0+=(hy-cy0)*ek;ty0+=(ty-ty0)*ek;cy0=Math.max(cy0,wave(cx,cz)+1.2);
 cam.position.set(cx+rnd(-1,1)*shake*.4,cy0+rnd(-1,1)*shake*.4,cz);cam.lookAt(me.x+Math.sin(camYaw)*7,ty0,me.z+Math.cos(camYaw)*7);
"""+s[j:]
r("mer.scale.setScalar(1.35);S.blink","mer.rotation.z-=bank*(1-up)*.9;mer.scale.setScalar(1.35);S.blink")
r("Drag to swim toward the ship.","Left thumb swims, right thumb looks around. Go to the ship.")
r("Drag anywhere to swim. On a keyboard: WASD, Space to sing, Shift to dive.","Left thumb swims, right thumb looks around. On a computer: WASD, drag to look, Space to sing, Shift to dive.")
r("if(me.sing>.3&&","if((me.dive>.4||title)&&Math.random()<dt*(title?1.6:7))burst(me.x+rnd(-1.6,1.6),wave(me.x,me.z)+(title?rnd(.5,3):-1),me.z+rnd(-1,1),1,1.3,bubble,.2,1);\n if(me.sing>.3&&")
r("const notes=","""const bubble=spr({map:tex(64,64,g=>{const q=g.createRadialGradient(26,24,4,32,32,28);q.addColorStop(0,'rgba(225,255,255,.55)');q.addColorStop(.7,'rgba(110,215,250,.45)');q.addColorStop(1,'rgba(245,175,225,.95)');g.fillStyle=q;g.beginPath();g.arc(32,32,27,0,7);g.fill();g.strokeStyle='#2c2470';g.lineWidth=2.5;g.stroke();g.fillStyle='#fff';g.beginPath();g.ellipse(23,22,7,5,-.7,0,7);g.fill()})});
const notes=""")
s=s.replace("window.game={","window.game={idle,faceU,tl,arms,bones,head:()=>headG,sw:v=>{swP=v},cy:v=>{camYaw=v;cy0=null},yaw:()=>camYaw,hair:drawHair,hand:()=>hands[1],cam,look3:(x,y,z,tx,ty,tz)=>{cam.position.set(x,y,z);cam.lookAt(tx,ty,tz);cam.updateMatrixWorld();R.render(scene,cam)},body,mer,info:()=>JSON.stringify(R.info.render),")

r("#shop{background:","#start{background:linear-gradient(#07363f00 42%,#07363ff2 60%)}\n@media(min-width:800px) and (min-aspect-ratio:1/1){#start{padding:40px 56px;justify-content:center;background:linear-gradient(90deg,#07363ff2 24%,#07363f00 48%)}#start>*{max-width:min(380px,34vw)}}\n#shop{background:")
r("Stylised low-poly art at golden hour: rolling reflective waves, painted clouds, detailed ships and real shadows.","Flat anime-style colors with ink outlines: a blue-skinned mermaid with long flowing mint hair, rolling waves, crisp clouds and detailed ships.")
r("#sing{--v:100;","#sing,#dive{border:3px solid #2b2352}#sing{--v:100;")
r('<p id="intro">','<p id="who">Play as Yunoire from <a href="https://watchseafoam.com">Seafoam</a></p><p id="intro">')
r("#start{background:","#who{font-weight:700;margin:0 0 6px!important;color:#8dfde9}#who a{color:inherit}\\n#start{background:")
r("Sing until a pirate crew is spellbound, then swim behind the rocks. They will follow you straight onto them.","Hold Sing until a pirate crew is spellbound, then swim behind a rock. They will follow you straight onto it.")
r("<script>\n{\nconst $=i=>","""<script>
// Says plainly what went wrong if the game can't start
{const stop=t=>{const b=document.getElementById('go');b.disabled=true;b.textContent=t};let gl=null;try{const c=document.createElement('canvas');gl=c.getContext('webgl2')||c.getContext('webgl')}catch(e){}
 if(!window.THREE)stop('Could not load. Refresh to try again.');else if(!gl)stop('This browser cannot show 3D');else gl.getExtension('WEBGL_lose_context')?.loseContext()}
</script>
<script>
{
const $=i=>""")
s=s.replace("HORIZON=0xffcf94","HORIZON=0xfcd3c0")
r("(tall?13.5:12.5)+me.sing*3","(tall?13.5:12.5)+me.sing*3-ease(idle.k)*4.6")
r("6+me.sing)+pitch*8","6+me.sing-ease(idle.k)*2.5)+pitch*8")
r("if(cy0===null||title){cy0=hy;ty0=ty}","const lift_=title?mer.position.y-.5:0;if(cy0===null||title){cy0=hy+lift_;ty0=ty+lift_}")
r("cy0+=(hy-cy0)*ek;ty0+=(ty-ty0)*ek;","cy0+=(hy+lift_-cy0)*ek;ty0+=(ty+lift_-ty0)*ek;")
from ui import skin
s=skin(s)   # menus, buttons and display: ui.css, ui.py
open('index.html','w').write(s)
