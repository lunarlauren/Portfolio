// Exploration input, minimap, objectives and conversation hooks.
// ../world/overworld.js supplies room/goal data; ../world/world.js owns rendering.
// stopWalking removes input listeners and periodic save callbacks on view changes.
// ---------- Exploring in 3D ----------
// Alex walks to the next scene herself. GOALS in world/overworld.js says where each scene waits.
let stopWalking=()=>{};
function explore(id){
  const n=N[id],plan=OVERWORLD.GOALS[id];reset('roam');document.body.dataset.view='roam';
  const skip=()=>{state.roam=false;save();render()};
  if(!window.World?.ok){const w=el('section','game');w.append(el('h2','','Getting the ship ready…'),el('p','','The 3D world is loading.'));main.append(w,btn('Skip the walk',skip,'quiet'));return}
  const goals=(plan.hub||[plan]).map(g=>({...g})),first=goals[0],room=OVERWORLD.ROOMS[first.room];
  const frame=el('div','vn-frame roam'),pad=el('div','roam-pad'),where=el('div','vn-where'),place=el('div','vn-location'),knob=el('div','roam-stick'),use=btn('',()=>World.use(),'primary roam-use'),map=el('canvas','roam-map'),aim=el('div','roam-goal');
  knob.append(el('i'));use.hidden=true;knob.hidden=true;where.append(place,el('div','vn-episode','Episode '+n[0]));const goTo=plan.hub?'Look around the ship':plan.note||'Go to: '+(first.room==='deck'&&first.at[1]===16?'Helm':room.name);aim.append(el('i'),el('span','',goTo));where.append(aim);
  frame.append(pad,where,map,knob,use,btn('Skip the walk',skip,'quiet roam-skip'));main.append(frame);episodeCard(n[0]);
  if(!state.taught){const t=el('div','roam-help',matchMedia('(pointer:coarse)').matches?'Drag on the left to walk, on the right to look around':'WASD to walk, drag to look, E to use, Shift to run');frame.append(t)}
  const taught=()=>{if(!state.taught){state.taught=1;save()}setTimeout(()=>frame.querySelector('.roam-help')?.remove(),1500)};
  // touch: a stick appears under your left thumb, the right side turns the camera. Mouse: drag anywhere to look.
  const touches=new Map();
  pad.onpointerdown=e=>{pad.setPointerCapture(e.pointerId);const walk=e.pointerType!=='mouse'&&e.clientX<innerWidth*.5;touches.set(e.pointerId,{walk,x:e.clientX,y:e.clientY,ox:e.clientX,oy:e.clientY});if(walk){knob.hidden=false;knob.style.left=e.clientX+'px';knob.style.top=e.clientY+'px';knob.firstChild.style.transform=''}};
  pad.onpointermove=e=>{const t=touches.get(e.pointerId);if(!t)return;if(t.walk){let dx=(e.clientX-t.ox)/52,dy=(e.clientY-t.oy)/52;const m=Math.hypot(dx,dy);if(m>1){dx/=m;dy/=m}World.stick(dx,dy);knob.firstChild.style.transform=`translate(${dx*40}px,${dy*40}px)`;if(m>.4)taught()}else{const q=e.pointerType==='mouse'?.0042:.0062;World.turn((e.clientX-t.x)*q,(e.clientY-t.y)*q);t.x=e.clientX;t.y=e.clientY}};
  pad.onpointerup=pad.onpointercancel=pad.onlostpointercapture=e=>{const t=touches.get(e.pointerId);touches.delete(e.pointerId);if(t?.walk){knob.hidden=true;World.stick(0,0)}};
  const KEYS={KeyW:'f',ArrowUp:'f',KeyS:'b',ArrowDown:'b',KeyA:'l',ArrowLeft:'l',KeyD:'r',ArrowRight:'r',ShiftLeft:'run',ShiftRight:'run'};
  // A browser that takes the focus away can swallow the moment a key is let go, and Alex would walk on by herself.
  // So: let go of everything when that happens, and let go of a key that was repeating and has gone quiet.
  let last=null;const letGo=()=>{last=null;World.keys.clear();World.stick(0,0);touches.clear();knob.hidden=true},stuck=()=>{if(World.keys.size&&!document.hasFocus())letGo();else if(last&&last.again&&performance.now()-last.t>700){World.keys.delete(KEYS[last.code]);last=null}};
  const down=e=>{if(document.querySelector('dialog[open]')||e.metaKey||e.ctrlKey){letGo();return}const k=KEYS[e.code];last=k&&k!=='run'?{code:e.code,t:performance.now(),again:e.repeat}:null;if(k){World.keys.add(k);if(k!=='run')taught();e.preventDefault()}else if(['KeyE','Enter','Space'].includes(e.code)&&!e.repeat){if(e.target.closest?.('button')&&e.code!=='KeyE')return;e.preventDefault();const c=frame.querySelector('.roam-talk .vn-next,.roam-leave');c?c.click():World.use()}else if(e.code==='KeyM')openMap()};
  const up=e=>{World.keys.delete(KEYS[e.code]);if(last?.code===e.code)last=null;if(e.key==='Meta'||e.key==='Control'||e.key==='Alt')letGo()};const LEAVE=['blur','contextmenu','pagehide'];addEventListener('keydown',down);addEventListener('keyup',up);for(const n of LEAVE)addEventListener(n,letGo);document.addEventListener('visibilitychange',letGo);
  const mine=state,keep=()=>{const at=World.at();if(at&&state===mine&&state.node===id){state.at=at;state.walking=id}},timer=setInterval(()=>{keep();save()},2500);
  stopWalking=()=>{stopWalking=()=>{};clearInterval(timer);if(state?.roam)keep();World.rest?.(null);removeEventListener('keydown',down);removeEventListener('keyup',up);for(const n of LEAVE)removeEventListener(n,letGo);document.removeEventListener('visibilitychange',letGo)};
  // small map, north up: floor, doors, where to go, and you
  const g=map.getContext('2d'),S=132,dpr=Math.min(devicePixelRatio,2);map.width=map.height=S*dpr;let now=OVERWORLD.ROOMS[first.room];
  const draw=()=>{const me=World.at();if(!me)return;now=OVERWORLD.ROOMS[me.room];const big=!now.box,k=big?2.5:Math.min(9,112/Math.max(...now.floor.map(f=>Math.max(f.x[1]-f.x[0],f.z[1]-f.z[0])))),cx=big?me.x:(now.floor[0].x[0]+now.floor[0].x[1])/2,cz=big?me.z:(now.floor[0].z[0]+now.floor[0].z[1])/2,X=x=>S/2+(x-cx)*k,Y=z=>S/2+(z-cz)*k;g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,S,S);g.save();g.beginPath();g.arc(S/2,S/2,S/2-2,0,7);g.fillStyle='#07142cc9';g.fill();g.clip();
    for(const f of now.floor){const lvl=Math.min(Math.abs(f.y-me.y),f.y2==null?99:Math.abs(f.y2-me.y));g.fillStyle=lvl<1.2?'#5a4fc4':'#3a3687';if(f.round){g.beginPath();g.ellipse(X(f.round[0]),Y(f.round[1]),f.round[2]*k,f.round[3]*k,0,0,7);g.fill()}else{const hz=f.hull?7.4:0;g.fillRect(X(f.x[0]),Y(hz?-hz:f.z[0]),(f.x[1]-f.x[0])*k,(hz?hz*2:f.z[1]-f.z[0])*k)}}
    const pl=World.plan(me.room,me.y);g.imageSmoothingEnabled=false;g.drawImage(pl.canvas,X(pl.x),Y(pl.z),pl.w*k,pl.h*k);
    g.fillStyle='#ffd98a';for(const d of OVERWORLD.DOORS)if(d[0]===me.room&&Math.abs(d[1][1]-me.y)<2){g.beginPath();g.arc(X(d[1][0]),Y(d[1][2]),3.2,0,7);g.fill()}
    const p=World.goalAt;if(p){let x=X(p[0])-S/2,y=Y(p[2])-S/2;const m=Math.hypot(x,y),lim=S/2-11;if(m>lim){x*=lim/m;y*=lim/m}g.fillStyle='#3ff7e1';g.save();g.translate(S/2+x,S/2+y);g.rotate(Math.PI/4);g.fillRect(-4.5,-4.5,9,9);g.restore()}
    g.save();g.translate(X(me.x),Y(me.z));g.rotate(-me.yaw);g.fillStyle='#fff';g.beginPath();g.moveTo(0,8);g.lineTo(5.5,-5);g.lineTo(0,-2);g.lineTo(-5.5,-5);g.fill();g.restore();g.restore();g.strokeStyle='#bff9ff80';g.lineWidth=2;g.beginPath();g.arc(S/2,S/2,S/2-2,0,7);g.stroke()};
  // The minimap is a separate 2D canvas; 12 Hz is sufficient for navigation.
  let mapPaint=0;
  function openMap(){if(document.querySelector('dialog[open]')||!World.rooms().length)return;World.hold(true);const d=el('dialog','vn-log');d.append(el('h2','','Where to?'));const grid=el('div','roam-rooms');let to='';for(const r of World.rooms()){const b=btn(r.name,()=>{to=r.id;d.close()},r.goal?'primary':'quiet');b.disabled=r.here;if(r.here)b.append(el('small','',' You are here'));else if(r.goal)b.append(el('small','',plan.hub?' Someone is here':' Next scene'));grid.append(b)}d.append(grid,btn('Close',()=>d.close()));d.onclose=()=>{d.remove();World.hold(false);if(to)World.travel(to)};document.body.append(d);d.showModal()}
  document.getElementById('mapBtn').onclick=openMap;
  // Crew you can talk to repeat lines from scenes already played: their recorded lines, nothing new
  const said={};
  // Places to stop and look. The controls step aside until you're ready to go on
  function rest(v){World.rest(v);frame.classList.add('talking','resting');const b=btn('Step away',()=>{b.remove();frame.classList.remove('talking','resting');World.rest(null)},'primary roam-leave');frame.append(b)}
  function chat(who,says){const list=says.map(([sc,i])=>LINES[sc]?.[i]).filter(Boolean);if(!list.length)return;const line=list[(said[who]=(said[who]??-1)+1)%list.length];World.hold(true,who);frame.classList.add('talking');const box=el('div','roam-talk'),cast=el('div','vn-cast solo'),d=el('section','vn-dialogue');cast.append(actor(who,'neutral','right',who,'rise'));d.dataset.who=who;const end=()=>{box.remove();frame.classList.remove('talking');World.hold(false)};const row=el('div','vn-choices one');row.append(btn('Continue  ▸',end,'vn-next'));d.append(el('div','vn-speaker',who),el('p','vn-line',line.text.replace(/^\([^)]*\)\s*/,'')),row);box.append(cast,d);box.onclick=e=>{if(!e.target.closest('button'))end()};frame.append(box);Sound.talk()}
  const at=state.walking===id||(state.at&&state.at.room===state.lastRoom)?state.at:null;
  World.roam({goals,start:plan.start,at,ep:+n[0]||1,serpent:plan.serpent,seen:sc=>sc===id?false:(state.history||[]).some(h=>h.node===sc),
    room:r=>{place.textContent=OVERWORLD.ROOMS[r].name;if(!plan.hub&&r===first.room)aim.lastChild.textContent=first.who?'Find '+first.who:'Follow the lights';else if(!plan.hub)aim.lastChild.textContent=goTo;Sound.room(r)},focus:f=>{use.hidden=!f;if(f)use.textContent=f.label},frame:()=>{stuck();const now=performance.now();if(view==='roam'&&now-mapPaint>=83){mapPaint=now;draw()}},talk:chat,
    spot:sp=>{if(sp.vista)return rest(sp.vista);keep();side=sp;save();if(sp.game==='chart')return chart();const [title,note,theme,pl,run]=Minigames.ALL[sp.game],s2=sp,box=gameBase(title,note,()=>doneGame(sp.game,'',{},false),theme,pl);side=s2;run(box,{creature:sp.creature,has:k=>+state[k]||0,page:pageIn,done:r=>doneGame(sp.game,'',{},r.won!==false)})},
    goal:g=>{keep();state.roam=false;state.walking='';if(g.choice!=null){const c=n[3][g.choice];return go(c[1],c[2])}save();render()}});
}
