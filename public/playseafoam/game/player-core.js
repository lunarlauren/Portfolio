// Shared player state, assets, DOM helpers and navigation.
// This file owns save storage, the current view and story transitions.
// Keep storage keys, scriptVersion and snapshot format compatible with older saves.
// Other player files share this classic-script scope; bootstrap starts the app last.
const portraits={Alex:'alex',Yunoire:'yunoire',Jack:'jack',Charlotte:'charlotte',Apollo:'apollo'};
// Cut-out art: how tall each person stands next to Alex, and where the head sits across the picture (0 left, 1 right)
const figures={Alex:[1,.58],Jack:[1.04,.42],Apollo:[1.13,.55],Charlotte:[1.05,.42],Yunoire:[1.1,.46]};
// Whose card stands for each ending
const endCard={endSilence:'yunoire',endEarth:'alex',endSimulation:'alex',endYunoire:'yunoire',endApollo:'apollo',endDrift:'charlotte',endJack:'jack',endCanon:'jack',endTogether:'yunoire',endTruth:'alex'};
const ICON={moon:'<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#fff6a8" d="M30 6a19 19 0 1 0 12 29A17 17 0 0 1 30 6z"/></svg>',leaf:'<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#5fe0a8" d="M42 6C16 6 6 18 8 36c18 4 32-6 34-30z"/><path d="M6 42 30 18" stroke="#137a63" stroke-width="3" stroke-linecap="round"/></svg>',pearl:'<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="17" fill="#f3e6ff"/><path d="M12 30a13 13 0 0 0 22 4 17 17 0 0 0 6-14 17 17 0 0 1-28 10z" fill="#b48bff"/><circle cx="18" cy="17" r="4" fill="#fff"/></svg>'};
const main=document.getElementById('main'),backBtn=document.getElementById('backBtn');
// Persistent save keys: change only with a migration.
const key='seafoam-vn-v1',galKey='seafoam-vn-endings-v1';
const fresh=()=>({node:'prologue',jack:0,yunoire:0,truth:0,resolve:0,antidote:0,romance:'none',history:[],games:{},beat:0,scriptVersion:3});

// Storage may be disabled or full; fall back to the supplied default.
const load=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))||d}catch{return d}};
let state=load(key,null),unlocked=load(galKey,[]),view='menu';

// Preserve retired prototype endings in the F.A.T.E. archive.
const archiveKey='seafoam-fate-archive-v1';let archived=load(archiveKey,[]);if(!Array.isArray(unlocked))unlocked=[];if(!Array.isArray(archived))archived=[];const archiveTitles={endSilence:'A Quiet Sea',endDrift:'Sea Glass',endTogether:'Two Against the Tide',endTruth:'Anomaly (prototype)'};if(!load('seafoam-endings-v2',false)){for(const id of unlocked)if(archiveTitles[id]&&!archived.includes(archiveTitles[id]))archived.push(archiveTitles[id]);if(state?.node==='endTruth'){state.node='verdict';state.beat=0;}unlocked=unlocked.filter(id=>E[id]&&id!=='endTruth');try{localStorage.setItem(archiveKey,JSON.stringify(archived));localStorage.setItem(galKey,JSON.stringify(unlocked));localStorage.setItem('seafoam-endings-v2','true');if(state)localStorage.setItem(key,JSON.stringify(state))}catch{}}const previousRun=()=>unlocked.length>0||archived.length>0;
// Save the timeline, unlocks and archive together.
const save=()=>{try{localStorage.setItem(key,JSON.stringify(state));localStorage.setItem(galKey,JSON.stringify(unlocked));localStorage.setItem(archiveKey,JSON.stringify(archived))}catch{}};
const el=(tag,cl,txt)=>{const e=document.createElement(tag);if(cl)e.className=cl;if(txt!=null)e.textContent=txt;return e};
function btn(label,fn,cl){const b=el('button',cl,label);b.onclick=fn;return b}// A question over the page, in place of the browser's own pop-up
function ask(text,yes,fn){const d=el('dialog','vn-log ask');d.append(el('p','',text));const row=el('div','ask-row');row.append(btn('Cancel',()=>d.close(),'quiet'),btn(yes,()=>{d.close();fn()},'primary'));d.append(row);d.addEventListener('close',()=>d.remove());document.body.append(d);d.showModal()}
function backdrop(theme,place){Sound.room(roomOf(place)||roomOf(GAME_PLACE[theme]||'')||'deck');if(window.World?.ok&&World.stage({place:GAME_PLACE[theme]&&!OVERWORLD.SHOTS[place]?GAME_PLACE[theme]:place,wide:true}))return;const b=el('div','backdrop');b.innerHTML=Scenery(theme,place);main.append(b)}
// Keep preload, menu and dialogue URLs identical so they share the image cache.
function spriteUrl(src){const versions={alex:'lauren-redraw-1',yunoire:'neutral-v2'};return 'art/'+src+'.webp'+(versions[src]?'?v='+versions[src]:'')}
function picture(src,cl,alt=''){const i=el('img',cl);i.decoding='async';i.src=spriteUrl(src);i.alt=alt;return i}
let lastCast='';
// 3D rooms: which one a story place belongs to, and what stands behind a minigame that names no place
const roomOf=place=>{let s=OVERWORLD.SHOTS[place];if(typeof s==='string')s=OVERWORLD.SHOTS[s];return s?.room||''};
const GAME_PLACE={port:'Port',storm:'Dark ocean',lab:'Simulation room',island:'Island beach'};
// Stop dialogue audio when switching views.
let activeVoice=null;
function stopVoice(){if(activeVoice){activeVoice.pause();activeVoice=null}}

// Tear down the previous view before mounting its replacement.
function reset(v){stopVoice();view=v;if(v!=='game')side=null;document.getElementById('mapBtn').hidden=v!=='roam';if(window.World?.ok&&!['story','roam','game','menu'].includes(v))World.mode='off';stopWalking();if(v!=='story')lastCast='';main.replaceChildren();document.body.dataset.view=v;backBtn.hidden=!(["story","roam"].includes(v)&&(state?.history?.length||state?.beat));document.getElementById("logBtn").hidden=v!=="story";document.getElementById("autoBtn").hidden=v!=="story";clearTimeout(vnTimer);window.scrollTo(0,0)}

// Snapshot first, apply choice effects, then advance and save.
function go(id,delta={},record=true){if(record){let snap=JSON.parse(JSON.stringify({...state,history:undefined}));state.history.push(snap)}for(const [k,v] of Object.entries(delta||{}))state[k]=typeof v==='number'?(state[k]||0)+v:v;if(id==='resist'&&!state.antidote)id='noAntidote';state.lastRoom=N[state.node]?roomOf(beats(state.node).at(-1).place):state.lastRoom;state.node=id;state.beat=0;state.roam=!!OVERWORLD.GOALS[id];state.walking='';save();render()}

// Rewind a beat first, otherwise restore the previous scene snapshot.
function back(){if(state?.beat>0){state.beat--;save();render();return}if(!state?.history?.length)return;const h=state.history,s=h.pop();state={...s,history:h};save();render()}

// Route the current node to the correct screen or minigame.
function render(){if(!state)return menu();let id=state.node;if(state.roam&&N[id]&&OVERWORLD.GOALS[id]&&!window.World?.failed)return explore(id);if(ENDING_LEGACY[id]){state.node=ENDING_LEGACY[id];state.beat=0;save();return render()}if(id==='prologue')return prologue();if(id==='@chart')return chart();if(id==='@mix')return mix();if(id==='@sketch'||PLAY[id])return playGame(id);if(E[id])return finish(id);if(N[id])return scene(N[id]);state=fresh();save();prologue()}
