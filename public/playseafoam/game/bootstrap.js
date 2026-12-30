// Application entry point. Load this last, after the other classic scripts.
// Owns browser event wiring, published stage initialization and URL-based launch.
// The 3D module initializes independently after the first player paint; painted scenery remains the fallback.
document.getElementById('logBtn').onclick=logView;
// Sound switch: its picture and label follow the saved setting.
const soundIcon=()=>{const b=document.getElementById('soundBtn');b.setAttribute('aria-pressed',String(Sound.on));b.setAttribute('aria-label',Sound.on?'Turn sound off':'Turn sound on');b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9z"/>'+(Sound.on?'<path class="w" d="M16 9q2.5 3 0 6M18.7 6.5q4.6 5.500 0 11"/>':'<path class="w" d="M17 9.500l5 5M22 9.500l-5 5"/>')+'</svg>'};
document.getElementById('soundBtn').onclick=()=>{Sound.toggle();soundIcon()};soundIcon();
document.getElementById('autoBtn').onclick=()=>{autoPlay=!autoPlay;document.getElementById('autoBtn').setAttribute('aria-pressed',String(autoPlay));document.getElementById('autoBtn').textContent=autoPlay?'Auto on':'Auto';render()};
document.addEventListener('keydown',e=>{if(view!=='story'||e.target.matches('input,textarea,select,button')||document.querySelector('dialog[open]'))return;if(e.code==='Space'||e.key==='Enter'){const next=document.querySelector('.vn-next');if(next){e.preventDefault();next.click()}}});

// Delay heavy module parsing and geometry construction until the menu can paint.
// A failed download or unavailable WebGL must never strand the visual novel.
function startWorld(){
  const failed=()=>{
    if(window.World?.ok)return;
    window.World={failed:true};
    document.body.dataset.world='off';
    dispatchEvent(new Event('worldchange'));
  };
  const deadline=setTimeout(()=>{if(!window.World)failed()},25000);
  import(new URL('world/world.js?v=12',document.baseURI).href)
    .catch(failed).finally(()=>clearTimeout(deadline));
}
addEventListener('worldchange',()=>{
  if(view==='menu')menu();
  else if(view==='roam')render();
  else if(view==='story'&&state?.node!=='prologue'&&(window.World?.failed||(!activeVoice&&!autoPlay)))render();
});

document.getElementById('homeBtn').onclick=menu;document.getElementById('galleryBtn').onclick=gallery;backBtn.onclick=back;

// Migrate older canonical-route saves without resetting player progress.
function migrate(){if(!state||state.scriptVersion===3)return;function fix(s){if(!s)return;if(OLD_SCENES[s.node])s.node=OLD_SCENES[s.node];s.beat=0;delete s.route;s.scriptVersion=3}fix(state);for(const entry of state.history||[])fix(entry);save()}

// Entry routes: boarding result, local studio, or normal title screen.
function launch(){migrate();let q=new URLSearchParams(location.search);if(q.has('boarded')){if(!state||state.node!=='prologue')state=fresh();state.games.boarding=q.get('boarded')==='1'?'complete':'skipped';history.replaceState(null,'',location.pathname);go('arrival')}else if(q.has('studio'))studio();else menu()}
// Load published stage defaults only when no local stage package exists.
async function init(){if(!load(STUDIO_KEY,null)){try{const res=await fetch('stage-data.json',{cache:'no-cache',signal:AbortSignal.timeout(3500)});if(res.ok){let published=await res.json();if(published.sprites&&published.backgrounds&&published.scenes)vnData=published}}catch{}}if(STUDIO_PUBLISHED?.assets){vnData.sprites={...STUDIO_PUBLISHED.assets.sprites,...vnData.sprites};vnData.backgrounds={...STUDIO_PUBLISHED.assets.backgrounds,...vnData.backgrounds}}launch();
  requestAnimationFrame(()=>setTimeout(startWorld,0));
}init();
