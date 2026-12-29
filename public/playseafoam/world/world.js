// The 3D side of the game: draws every place, moves the camera behind conversations, and runs the walking-about parts.
// What goes where is in overworld.js. index.html talks to this file only through window.World.
import * as THREE from 'three';
import { buildShip, swimTo, halfW, CARDS } from './ship.js';
import { buildPlaces } from './places.js';
import { person } from './people.js';
const O = window.OVERWORLD, $ = id => document.getElementById(id), V = (x, y, z) => new THREE.Vector3(x, y, z), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, t) => a + (b - a) * t;
const still = matchMedia('(prefers-reduced-motion:reduce)').matches, phone = matchMedia('(pointer:coarse)').matches, turn = a => Math.atan2(Math.sin(a), Math.cos(a));
const W = window.World = { ok: false, failed: false, mode: 'off' };
let done; W.ready = new Promise(r => done = r);
const fail = e => { console.warn('3D world unavailable, using the painted backdrops.', e); W.failed = true; W.ok = false; document.body.dataset.world = 'off'; done(false); };

try {
  const canvas = $('world'), renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  // Bound the drawing buffer independently of high-density phone displays.
  let quality = 1, ratio = 0, sizedW = 0, sizedH = 0;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.shadowMap.autoUpdate = false;
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); fail('context lost'); window.dispatchEvent(new Event('worldchange')); });
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(50, 1, .1, 1600);

  /* ---------- sky and sea ---------- */
  const U = { t: { value: 0 }, storm: { value: 0 }, flash: { value: 0 } };
  const sky = new THREE.Mesh(new THREE.SphereGeometry(700, 32, 24), new THREE.ShaderMaterial({ uniforms: U, side: THREE.BackSide, depthWrite: false, vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `uniform float t,storm,flash;varying vec3 d;float h(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}
    void main(){vec3 n=normalize(d);float y=n.y;float w=.6+.4*dot(normalize(n.xz),normalize(vec2(-1.,-.35)));
    vec3 c=mix(vec3(.075,.045,.17),vec3(.022,.025,.095),smoothstep(.0,.34,y));c=mix(c,vec3(.006,.009,.035),smoothstep(.25,.8,y));
    c=mix(c,vec3(.24,.065,.19),w*(1.-smoothstep(.0,.17,y))*.55);c=mix(c,vec3(.36,.14,.18),w*w*(1.-smoothstep(.0,.06,y))*.46);
    float cl=sin(n.x*7.+t*.012+sin(n.z*5.)*1.3)+sin(n.z*9.-t*.009+n.y*30.);c=mix(c,vec3(.11,.055,.20),smoothstep(1.,1.15,cl)*smoothstep(.02,.1,y)*(1.-smoothstep(.12,.34,y))*.48);
    vec3 g=floor(n*130.);float s=h(g);vec3 f=fract(n*130.)-.5;c+=step(.994,s)*smoothstep(.32,.0,length(f))*smoothstep(.1,.4,y)*(.65+.35*sin(t*1.6+s*900.))*vec3(.9,.95,1.);
    vec3 m1=normalize(vec3(-.62,.36,-.7)),m2=normalize(vec3(-.36,.52,-.77));float a=dot(n,m1),b=dot(n,m2);
    c=mix(c,vec3(1.,.9,.93),smoothstep(.9945,.9949,a));c=mix(c,vec3(.86,.72,.95),smoothstep(.9945,.9949,a)*step(.9962,dot(n,normalize(m1+vec3(.035,-.03,0.)))));c=mix(c,vec3(.75,.96,1.),smoothstep(.9987,.9989,b));
    vec3 q=mix(vec3(.16,.22,.42),vec3(.03,.045,.13),smoothstep(-.05,.5,y+.08*sin(n.x*8.+t*.4)+.06*sin(n.z*13.-t*.5)));c=mix(c,q+flash*vec3(.5,.55,.7),storm);
    gl_FragColor=vec4(c,1.);
    #include <colorspace_fragment>
    }` })); scene.add(sky);
  const sea = new THREE.Mesh(new THREE.PlaneGeometry(1300, 1300).rotateX(-Math.PI / 2), new THREE.ShaderMaterial({ uniforms: U, vertexShader: 'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
    fragmentShader: `uniform float t;varying vec3 w;void main(){float hull=8.2*(1.-pow(min(1.,abs(w.x+1.)/43.),2.6));if(abs(w.z)<hull-.9&&abs(w.x)<44.)discard;
    float r=length(w-cameraPosition),fade=smoothstep(330.,40.,r);float a=sin(w.x*.16+t*.7+sin(w.z*.11+t*.3)*1.6)+sin(w.z*.23-t*.5+sin(w.x*.07)*2.);float b=sin(w.x*.5+w.z*.21+t)+sin(w.z*.62-w.x*.13-t*.8);
    vec3 c=vec3(.035,.13,.33);c=mix(c,vec3(.05,.2,.44),step(.25,a)*fade);c=mix(c,vec3(.1,.36,.58),step(1.35,a)*fade);c=mix(c,vec3(.38,.20,.43),step(1.72,b)*step(.2,a)*fade*.6);
    float foam=abs(w.z)-hull;c=mix(c,vec3(.75,.97,1.),step(foam,.55+.35*sin(w.x*.9+t*1.4))*step(abs(w.x+1.),45.)*.85);
    float isl=length((w.xz-vec2(0.,96.))/vec2(50.,33.));isl=isl>4.?9.:isl;c=mix(c,vec3(.45,.9,.95),step(isl,1.06+.025*sin(t*.9+w.x*.3))*uIsl(w.x)*.7);
    c=mix(c,vec3(.095,.052,.15),smoothstep(120.,640.,r));gl_FragColor=vec4(c,1.);
    #include <colorspace_fragment>
    }`.replace('void main()', 'uniform float isle;float uIsl(float x){return isle;}void main()') })); U.isle = { value: 0 }; sea.material.uniforms = U; scene.add(sea);
  // big rolling waves for the storm
  const swell = new THREE.Mesh(new THREE.PlaneGeometry(260, 260, 90, 90).rotateX(-Math.PI / 2).toNonIndexed(), new THREE.ShaderMaterial({ uniforms: U, vertexShader: `uniform float t;varying float k;varying vec3 w;void main(){vec3 p=position;float a=sin(p.x*.09+t*1.1)*1.7+sin(p.z*.13-t*1.3+p.x*.03)*1.5+sin((p.x+p.z)*.21+t*1.9)*.6;p.y+=a;k=a;w=(modelMatrix*vec4(p,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,
    fragmentShader: `uniform float flash;varying float k;varying vec3 w;void main(){vec3 n=normalize(cross(dFdx(w),dFdy(w)));float l=dot(n,normalize(vec3(.4,.8,.3)));vec3 c=mix(vec3(.04,.12,.3),vec3(.08,.27,.5),step(.72,l));c=mix(c,vec3(.13,.42,.62),step(.86,l)*step(.6,k));c=mix(c,vec3(.8,.97,1.),step(3.05,k));c=mix(c,vec3(.1,.15,.32),smoothstep(50.,125.,length(w.xz-cameraPosition.xz)));gl_FragColor=vec4(c+flash*.25,1.);
    #include <colorspace_fragment>
    }` })); swell.position.set(0, 0, 195); swell.visible = false; scene.add(swell);
  const rain = (() => { const n = 420, p = new Float32Array(n * 6); for (let i = 0; i < n; i++) { const x = Math.random() * 40 - 20, y = Math.random() * 24, z = Math.random() * 40 - 20; p.set([x, y, z, x - .25, y + 1.1, z], i * 6); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); const m = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: '#bfeaff', transparent: true, opacity: .45 })); m.visible = false; m.frustumCulled = false; scene.add(m); return m; })();
  // dust in the lamplight, embers and fireflies outside
  const motes = (() => { const n = 90, p = new Float32Array(n * 3); for (let i = 0; i < n * 3; i++) p[i] = Math.random(); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); const m = new THREE.Points(g, new THREE.PointsMaterial({ color: '#ffe9b8', size: .035, transparent: true, opacity: .75, depthWrite: false })); m.frustumCulled = false; m.userData.seed = p; scene.add(m); return m; })();

  /* ---------- flat anime shading ---------- */
  const ramp = new THREE.DataTexture(new Uint8Array([120, 185, 255]), 3, 1, THREE.RedFormat); ramp.needsUpdate = true;
  const mats = { flat: new THREE.MeshToonMaterial({ vertexColors: true, gradientMap: ramp, side: 2 }), glow: new THREE.MeshBasicMaterial({ vertexColors: true, side: 2 }), glass: new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: .3, depthWrite: false }),
    ink: new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xyz+=n*(.0045+.0011*min(12.,-p.z));gl_Position=projectionMatrix*p;}', fragmentShader: 'void main(){gl_FragColor=vec4(.045,.03,.1,1.);}' }) };
  scene.add(new THREE.HemisphereLight('#c9bcff', '#6a4a9a', 1.9));
  const sun = new THREE.DirectionalLight('#ffd0c4', 2.3); sun.castShadow = true; Object.assign(sun.shadow.camera, { left: -70, right: 70, top: 55, bottom: -45, near: 1, far: 220 }); sun.shadow.mapSize.set(phone ? 1024 : 2048, phone ? 1024 : 2048); sun.shadow.normalBias = .12; sun.shadow.bias = -.0016; scene.add(sun, sun.target);
  const lamps = Array.from({ length: 5 }, () => { const l = new THREE.PointLight('#ffe2cc', 0, 26, 1.5); scene.add(l); return l; });

  let ship, places, school = [], sails = [], groups = {}, room = null, R = null, clock = 0, last = 0, slow = 0, frames = 0, lastBudgetMode = '';
  const OUTSIDE = ['Hull', 'Decks', 'Deckhouse', 'Masts', 'Rigging', 'ControlRopes', 'Sails', 'Figurehead', 'Lifeboats'], WINDOW = ['Hull', 'Decks', 'Masts', 'Rigging'];

  async function build() {
    await new Promise(r => setTimeout(r, 30));
    const art = new THREE.TextureLoader(), cards = Object.fromEntries(CARDS.map(n => { const t = art.load(new URL(`cards/${n}.webp`, import.meta.url)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = Math.min(phone ? 2 : 8, renderer.capabilities.getMaxAnisotropy()); return [n, t]; }));
    ship = buildShip({ cards }); const toon = {};
    ship.traverse(o => { if (!o.isMesh) return; const part = o.parent.name, s = o.material, k = s.name + (s.map ? o.name : ''); toon[k] ||= new THREE.MeshToonMaterial({ color: s.color, gradientMap: ramp, emissive: s.emissive, emissiveIntensity: s.emissive.getHex() ? .75 : 1, vertexColors: s.vertexColors, side: 2, map: s.map, alphaTest: s.alphaTest, transparent: s.transparent, opacity: s.opacity, depthWrite: s.depthWrite });
      if (s.map) { toon[k].emissive.set('#ffffff'); toon[k].emissiveMap = s.map; toon[k].emissiveIntensity = .35; } if (s.name === 'fish') toon[k].emissive.set('#3a3a4a'); if (s.name === 'sail') toon[k].emissive.set('#5a2040');
      o.material = toon[k]; const clear = ['glass', 'tankWater', 'fish'].includes(s.name); o.castShadow = !clear && s.name !== 'rope' && part !== 'ControlRopes'; o.receiveShadow = !clear && !['Lifeboats', 'Deckhouse'].includes(part); });
    // sails breathe with the wind
    toon.sail.onBeforeCompile = s => { s.uniforms.t = U.t; s.vertexShader = 'uniform float t;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed.x+=sin(t*1.3+position.z*.35+position.y*.4)*.16;transformed.z+=sin(t*1.1+position.y*.5+position.x*.2)*.07;'); };
    scene.add(ship); school = ship.getObjectByName('AquariumFish').children; ship.children.forEach(g => groups[g.name] = g);
    await new Promise(r => setTimeout(r, 10)); places = buildPlaces(mats); for (const n of ['Port', 'Island', 'Lab', 'Home', 'Dream', 'Serpent']) { groups[n] = places[n]; places[n].visible = false; scene.add(places[n]); }
    mark = marker(); W.ok = true; document.body.dataset.world = 'on'; done(true); window.dispatchEvent(new Event('worldchange')); requestAnimationFrame(loop);
  }

  // Show one room and light it
  function enter(name) {
    if (room === name) return; room = name; R = O.ROOMS[name]; const on = new Set(R.show.flatMap(s => s === 'outside' ? OUTSIDE : s === 'window' ? WINDOW : s === 'port' ? ['Hull'] : [s])); for (const n in groups) groups[n].visible = on.has(n);
    lamps.forEach((l, i) => { const p = R.lamps[i]; l.intensity = p ? R.power || 24 : 0; l.userData.base = l.intensity; if (p) { l.position.set(p[0], p[1], p[2]); l.color.set(p[3] || '#ffe2cc'); } });
    sea.visible = !R.storm && !R.indoor; swell.visible = rain.visible = !!R.storm; U.storm.value = R.storm ? 1 : 0; U.isle.value = name === 'island' ? 1 : 0; canvas.style.filter = R.grey ? 'grayscale(1) brightness(1.5) contrast(1.08)' : '';
    const c = R.sun || (R.indoor ? [R.lamps[0]?.[0] || 640, 0, 0] : [4, 12, 0]); sun.position.set(c[0] + 31, c[1] + 50, c[2] + 70 * (name === 'port' || name === 'island' ? -1 : 1)); sun.target.position.set(...c); sun.target.updateMatrixWorld(); sun.intensity = R.indoor ? .8 : R.storm ? .7 : 2.3; renderer.shadowMap.needsUpdate = true;
    crowd(name);
  }

  /* ---------- people ---------- */
  let figures = [], hidden = new Set();
  const seat = (g, p) => { g.position.set(p[0], p[1], p[2]); return g; };
  // Character meshes own their geometry; outline meshes share it. Shared materials
  // belong to the world and must never be disposed during a room change.
  function removePerson(f) {
    scene.remove(f.g);
    const geometries = new Set();
    f.g.traverse(o => { if (o.geometry) geometries.add(o.geometry); });
    for (const geometry of geometries) geometry.dispose();
  }
  function clearPeople() { for (const f of figures) removePerson(f); figures = []; }
  function add(name, at, face, extra = {}) { const g = seat(person(name, mats, extra.seed || 0), at); g.rotation.y = face || 0; scene.add(g); const f = { name, g, home: at, face: face || 0, ...extra }; figures.push(f); return f; }
  function crowd(name) { clearPeople(); (O.CROWD[name] || []).forEach((c, i) => { if (c.skip) return; const at = c.path ? c.path[0] : c.at, f = add('crew', at, c.face, { path: c.path, leg: 1, wait: 1 + i, sit: c.sit, seed: i + name.length * 3 }); if (c.sit) f.g.position.y += c.sit - .82 * f.g.scale.y; }); if (W.mode === 'roam') cast(); }
  function movePeople(dt) { for (const f of figures) { if (f.path && !(f.wait > 0)) { const t = f.path[f.leg], dx = t[0] - f.g.position.x, dz = t[2] - f.g.position.z, d = Math.hypot(dx, dz), near = me && Math.hypot(me.x - f.g.position.x, me.z - f.g.position.z) < 1; if (d < .1) { f.leg = 1 - f.leg; f.wait = 2 + Math.random() * 4; } else if (!near) { f.g.position.x += dx / d * dt * 1.15; f.g.position.z += dz / d * dt * 1.15; f.g.rotation.y += turn(Math.atan2(dx, dz) - f.g.rotation.y) * Math.min(1, dt * 6); f.g.userData.pose(dt, 1.15, clock); continue; } } else f.wait -= dt;
      if (f.talks && me) { const a = Math.atan2(me.x - f.g.position.x, me.z - f.g.position.z), close = Math.hypot(me.x - f.g.position.x, me.z - f.g.position.z) < 2.6; f.g.rotation.y += turn((close ? a : f.face) - f.g.rotation.y) * Math.min(1, dt * 5); } f.g.userData.pose(dt, 0, clock, f.sit); } }

  /* ---------- conversations: a camera that never quite sits still ---------- */
  const eye = V(0, 0, 0), aim = V(0, 0, 0), eyeTo = V(0, 0, 0), aimTo = V(0, 0, 0), shotDirection = V(0, 0, 0); let shotKey = '', born = 0;
  const shotFor = place => { let s = O.SHOTS[place]; if (typeof s === 'string') s = O.SHOTS[s]; return s || O.SHOTS.Deck; };
  W.stage = ({ place, scene: id, beat = 0, side = 0, wide = false }) => {
    if (!W.ok) return false; W.mode = 'talk'; let s = shotFor(place), own = O.SCENE_SHOTS[id]; if (own?.shot) s = shotFor(own.shot); const mine = own && beat >= (own.after || 0) && own.cams, cams = mine || s.cams; enter(s.room); me = null; if (avatar) avatar.visible = false; if (mark) mark.visible = false; for (const f of figures) f.g.visible = f.name === 'crew';
    const n = wide || cams.length === 1 ? 0 : 1 + ((id || '').length + Math.floor(beat / 6)) % (cams.length - 1), c = cams[n], key = s.room + JSON.stringify(c); eyeTo.set(...c[0]); aimTo.set(...c[1]); const d = aimTo.clone().sub(eyeTo), across = V(-d.z, 0, d.x).normalize(); aimTo.addScaledVector(across, side * d.length() * .045); eyeTo.addScaledVector(across, side * .12);
    if (key !== shotKey) { shotKey = key; born = clock; eye.copy(eyeTo); aim.copy(aimTo); }
    const sp = mine && own.serpent || s.serpent; serpent(sp); sun.intensity = s.dim ? 1.2 : R.indoor ? .8 : R.storm ? .7 : 2.3; size(); return true;
  };
  function serpent(p) { const g = groups.Serpent; g.visible = !!p; if (p) { g.position.set(p[0], p[1], p[2]); g.rotation.y = p[3]; g.scale.setScalar(1.35); g.userData.y = p[1]; } }
  W.title = () => { if (!W.ok) return false; W.mode = 'title'; me = null; enter('open'); if (avatar) avatar.visible = false; if (mark) mark.visible = false; serpent(); size(); return true; };

  /* ---------- walking about ---------- */
  let me = null, avatar = null, mark = null, hooks = {}, goals = [], look = { yaw: 0, pitch: -.18 }, focus = null, busy = 0, keys = new Set(), stick = { x: 0, y: 0 }, ep = 1, seen = () => false, targets = [], dist = 4;
  function marker() { const g = new THREE.Group(), gem = new THREE.Mesh(new THREE.OctahedronGeometry(.17), new THREE.MeshBasicMaterial({ color: '#3ff7e1' })), ring = new THREE.Mesh(new THREE.RingGeometry(.42, .55, 28).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#3ff7e1', transparent: true, opacity: .8, side: 2, depthWrite: false })), beam = new THREE.Mesh(new THREE.CylinderGeometry(.42, .42, 2.4, 20, 1, true).translate(0, 1.2, 0), new THREE.MeshBasicMaterial({ color: '#3ff7e1', transparent: true, opacity: .13, side: 2, depthWrite: false })); gem.scale.y = 1.6; ring.position.y = .04; g.add(gem, ring, beam); g.visible = false; g.userData = { gem, ring }; scene.add(g); return g; }
  const ground = (r, x, z, y, step = .36) => { let best = null; for (const f of r.floor) { if (x < f.x[0] || x > f.x[1] || z < f.z[0] || z > f.z[1]) continue; const h = f.y2 == null ? f.y : lerp(f.y, f.y2, (x - f.x[0]) / (f.x[1] - f.x[0])); if (h - y > step || y - h > Math.max(step, .8)) continue; if (f.hull && Math.abs(z) > halfW(x, f.y + .5) - f.hull) continue; if (f.round && ((x - f.round[0]) / f.round[2]) ** 2 + ((z - f.round[1]) / f.round[3]) ** 2 > 1) continue; if (best === null || h > best) best = h; } return best; };
  const solid = (r, x, z, y, pad = .22) => r.solid.some(s => x > s[0] - pad && x < s[1] + pad && z > s[2] - pad && z < s[3] + pad && (s[4] == null || (y + 1 > s[4] && y + .1 < s[5])));
  const people = (x, z) => figures.some(f => f.g.visible && !f.path && Math.abs(f.g.position.y - me.y) < 1.6 && Math.hypot(f.g.position.x - x, f.g.position.z - z) < .42);
  W.free = (n, x, y, z) => { const r = O.ROOMS[n], h = ground(r, x, z, y); return h !== null && !solid(r, x, z, h) ? h : null; };
  // The authored room graph is static: reuse shortest routes instead of running
  // breadth-first search every frame while drawing the objective marker.
  const routes = new Map();
  W.route = (from, to) => {
    if (from === to) return [];
    const cacheKey = from + '|' + to;
    if (routes.has(cacheKey)) return routes.get(cacheKey);
    const q = [[from, []]], been = new Set([from]);
    while (q.length) {
      const [r, path] = q.shift();
      for (const d of O.DOORS) if (d[0] === r && !been.has(d[2])) {
        const p = [...path, d];
        if (d[2] === to) { routes.set(cacheKey, p); return p; }
        been.add(d[2]); q.push([d[2], p]);
      }
    }
    routes.set(cacheKey, null); return null;
  };
  function cast() { if (W.mode !== 'roam') return; figures = figures.filter(f => f.name === 'crew' || (removePerson(f), false)); figures.forEach(f => f.g.visible = true); const waiting = new Set(goals.map(g => g.who).filter(Boolean));
    for (const g of goals) if (g.room === room && g.who) add(g.who, g.stand || g.at, g.face, { talks: true });
    for (const n in O.CREW) { const c = O.CREW[n]; if (c.room !== room || waiting.has(n) || ep < c.from || ep > c.to || (c.after && !seen(c.after)) || (hooks.area && hooks.area !== R.area)) continue; const says = c.says.filter(s => seen(s[0])); add(n, c.at, c.face, { talks: true, says }); }
    targets = [...goals.filter(g => g.room === room).map(g => ({ kind: 'goal', goal: g, p: g.at, r: 1.5, label: g.label || (g.who ? 'Talk to ' + g.who : 'Continue') })), ...figures.filter(f => f.says?.length).map(f => ({ kind: 'talk', who: f.name, says: f.says, p: f.home, r: 1.9, label: 'Talk to ' + f.name })), ...O.SPOTS.filter(s => s.room === room && ep >= s.from).map(s => ({ kind: 'spot', spot: s, p: s.at, r: 1.3, label: s.label })), ...O.DOORS.filter(d => d[0] === room).map(d => ({ kind: 'door', door: d, p: d[1], r: 1.15, label: O.ROOMS[d[2]].name }))]; hooks.changed?.(); }
  function place(r, at, yaw) { enter(r); const h = ground(R, at[0], at[2], at[1], 1.2); me = { x: at[0], y: h ?? at[1], z: at[2], yaw, v: 0 }; look.yaw = yaw; look.pitch = -.16; dist = R.dist || 4; if (!avatar) { avatar = person('Alex', mats); scene.add(avatar); } avatar.visible = true; cast(); follow(1); hooks.room?.(r); }
  // Start exploring. goals: where the story continues. hooks: what the page does when something is used.
  W.roam = o => { if (!W.ok) return false; W.mode = 'roam'; hooks = o; goals = o.goals; ep = o.ep; seen = o.seen; keys.clear(); stick.x = stick.y = 0; serpent(o.serpent && [10, -1.5, -30, 3.4]); const area = O.ROOMS[goals[0].room].area, s = o.at && O.ROOMS[o.at.room]?.area === area && W.free(o.at.room, o.at.x, o.at.y, o.at.z) !== null ? [o.at.room, [o.at.x, o.at.y, o.at.z], o.at.yaw] : o.start; room = null; place(s[0], s[1], s[2]); size(); return true; };
  W.at = () => me && { room, x: me.x, y: me.y, z: me.z, yaw: me.yaw };
  W.travel = r => { const d = O.DOORS.find(d => d[2] === r); if (d) fade(() => place(r, d[3], d[4])); };
  W.rooms = () => R ? Object.entries(O.ROOMS).filter(([k, r]) => r.area === R.area && O.DOORS.some(d => d[2] === k)).map(([k, r]) => ({ id: k, name: r.name, here: k === room, goal: goals.some(g => g.room === k) })) : [];
  function fade(fn) { if (busy) return; busy = 1; const v = $('veil'); v.classList.add('on'); setTimeout(() => { fn(); setTimeout(() => { v.classList.remove('on'); busy = 0; }, 90); }, still ? 30 : 230); }
  W.use = () => { if (busy || W.mode !== 'roam' || !focus) return; const f = focus; if (f.kind === 'door') return fade(() => place(f.door[2], f.door[3], f.door[4])); keys.clear(); stick.x = stick.y = 0; if (f.kind === 'goal') return fade(() => hooks.goal(f.goal)); if (f.kind === 'spot') return fade(() => hooks.spot(f.spot)); if (f.kind === 'talk') hooks.talk(f.who, f.says); };
  let chatting = false;
  W.hold = (on, who) => { busy = on ? 1 : 0; chatting = !!(on && who); for (const f of figures) if (f.name !== 'crew') f.g.visible = !(on && f.name === who); keys.clear(); stick.x = stick.y = 0; };
  W.stick = (x, y) => { stick.x = x; stick.y = y; }; W.turn = (dx, dy) => { look.yaw -= dx; look.pitch = clamp(look.pitch - dy, -.95, .5); }; W.keys = keys; W.lookYaw = () => look.yaw;
  function walk(dt) {
    let f = (keys.has('f') ? 1 : 0) - (keys.has('b') ? 1 : 0) - stick.y, s = (keys.has('r') ? 1 : 0) - (keys.has('l') ? 1 : 0) + stick.x; if (busy) f = s = 0; const m = Math.min(1, Math.hypot(f, s)), run = keys.has('run') || (Math.hypot(stick.x, stick.y) > .86), top = m < .12 ? 0 : m * (run ? 5.6 : 3) * (R.dist < 3 ? .72 : 1); me.v = lerp(me.v, top, Math.min(1, dt * 9));
    if (top) { const a = look.yaw + Math.atan2(-s, f); me.yaw += turn(a - me.yaw) * Math.min(1, dt * 11); const dx = Math.sin(a) * me.v * dt, dz = Math.cos(a) * me.v * dt; const go = (x, z) => { const h = ground(R, x, z, me.y); if (h === null || (solid(R, x, z, h) && !solid(R, me.x, me.z, me.y)) || (people(x, z) && !people(me.x, me.z))) return false; me.x = x; me.z = z; me.y = h; return true; }; if (!go(me.x + dx, me.z + dz)) { const a = go(me.x + dx, me.z), b = go(me.x, me.z + dz); if (!a && !b) me.v *= .5; } if (Math.abs(s) > .3 && m) look.yaw += turn(me.yaw - look.yaw) * dt * .55 * (keys.has('look') ? 0 : 1); }
    avatar.position.x = me.x; avatar.position.z = me.z; avatar.position.y = lerp(avatar.position.y, me.y, Math.min(1, dt * 14)); if (Math.abs(avatar.position.y - me.y) > 1.2) avatar.position.y = me.y; avatar.rotation.y = me.yaw; avatar.userData.pose(dt, top ? me.v : 0, clock);
    // nearest thing to use
    let best = null, bd = 9; for (const t of targets) { if (Math.abs(t.p[1] - me.y) > 1.4) continue; const d = Math.hypot(t.p[0] - me.x, t.p[2] - me.z); if (d < t.r && d - (t.kind === 'goal' ? 9 : 0) < bd) { bd = d - (t.kind === 'goal' ? 9 : 0); best = t; } } if (best !== focus) { focus = best; hooks.focus?.(best); }
    // the marker stands on the goal, or on the door that leads there
    let g = goals.find(g => g.room === room), p = g?.at; if (!p) { const r = goals.map(g => W.route(room, g.room)).filter(Boolean).sort((a, b) => a.length - b.length)[0]; const near = r?.[0] && O.DOORS.filter(d => d[0] === room && d[2] === r[0][2]).sort((a, b) => Math.hypot(a[1][0] - me.x, a[1][2] - me.z) - Math.hypot(b[1][0] - me.x, b[1][2] - me.z))[0]; p = near?.[1]; } mark.visible = !!p; if (p) { mark.position.set(p[0], p[1], p[2]); mark.userData.gem.position.y = 2.25 + Math.sin(clock * 2.2) * .09; mark.userData.gem.rotation.y = clock * 1.6; mark.userData.ring.scale.setScalar(1 + Math.sin(clock * 3) * .06); } W.goalAt = p;
    follow(Math.min(1, dt * 10));
  }
  const ray = (o, d, b, max) => { let lo = 0, hi = max; for (const k of ['x', 'y', 'z']) { const i = 'xyz'.indexOf(k), inv = 1 / (d[k] || 1e-9), a = (b[0][i] - .25 - o[k]) * inv, c = (b[1][i] + .25 - o[k]) * inv; lo = Math.max(lo, Math.min(a, c)); hi = Math.min(hi, Math.max(a, c)); } return hi >= lo && lo > .02 ? lo : max; };
  const head = V(0, 0, 0), dir = V(0, 0, 0);
  function follow(k) { const inside = !!R.box; head.set(me.x, avatar.position.y + (inside ? 1.5 : 1.6), me.z); dir.set(-Math.sin(look.yaw) * Math.cos(look.pitch), -Math.sin(look.pitch) + .02, -Math.cos(look.yaw) * Math.cos(look.pitch)).normalize(); let d = R.dist * (camera.aspect < 1 && !inside ? 1.12 : 1);
    if (R.box) { const b = R.box; for (const [i, a, lo, hi] of [['x', head.x, b[0], b[1]], ['y', head.y, b[2], b[3]], ['z', head.z, b[4], b[5]]]) { if (dir[i] > .001) d = Math.min(d, Math.max(.7, (hi - a) / dir[i])); if (dir[i] < -.001) d = Math.min(d, Math.max(.7, (lo - a) / dir[i])); } } for (const b of R.block || []) d = Math.min(d, ray(head, dir, b, d)); const low = me.y + .35; if (dir.y < 0 && head.y + dir.y * d < low) d = Math.min(d, Math.max(.9, (low - head.y) / dir.y));
    dist = d < dist ? lerp(dist, d, Math.min(1, k * 2.2)) : lerp(dist, d, k * .35); if (k === 1) dist = d; camera.position.copy(head).addScaledVector(dir, Math.max(.75, dist)); camera.lookAt(head.x, head.y + .12, head.z); avatar.visible = dist > .85 && !chatting; if (mark?.visible && camera.position.distanceTo(mark.position) < 2.9) mark.visible = false; }

  /* ---------- every frame ---------- */
  function size() {
    const w = Math.max(1, innerWidth), h = Math.max(1, innerHeight), tall = w < h;
    const budget = phone ? 850000 : 3200000;
    const nextRatio = Math.min(devicePixelRatio || 1, phone ? 1.4 : 2, Math.sqrt(budget / (w * h))) * quality;
    // setSize reallocates buffers. A new dialogue beat should not do that.
    if (Math.abs(nextRatio - ratio) > .001) { ratio = nextRatio; renderer.setPixelRatio(ratio); }
    if (w !== sizedW || h !== sizedH) { sizedW = w; sizedH = h; renderer.setSize(w, h, false); }
    const fov = W.mode === 'roam' ? (R?.box ? (tall ? 74 : 62) : tall ? 66 : 56) : W.mode === 'title' ? (tall ? 62 : 44) : tall ? 72 : 52;
    if (camera.aspect !== w / h || camera.fov !== fov) { camera.aspect = w / h; camera.fov = fov; camera.updateProjectionMatrix(); }
  }
  addEventListener('resize', size);
  W.step = dt => {
    clock += dt; if (!still) U.t.value += dt; if (!room) return; const drift = still ? 0 : 1, atSea = R.area === 'ship' || R.area === 'open' ? 1 : R.area === 'storm' ? 4 : 0;
    if (W.mode === 'roam' && me) walk(dt);
    else if (W.mode === 'title') { const a = .75 + Math.sin(clock * .035) * .55 * drift, tall = camera.aspect < 1, r = tall ? 128 : 96; camera.position.set(8 + Math.cos(a) * r, 15 + Math.sin(clock * .11) * 2.2 * drift, Math.sin(a) * r); camera.lookAt(tall ? 4 : -22, tall ? 6 : 19, 0); }
    else { const k = Math.min(1, dt * 1.6); eye.lerp(eyeTo, k); aim.lerp(aimTo, k); const T = clock, push = Math.min(1, (T - born) / 40) * .35 * drift, f = shotDirection.subVectors(aim, eye).normalize(); camera.position.copy(eye).addScaledVector(f, push); camera.position.x += Math.sin(T * .31) * .09 * drift; camera.position.y += Math.sin(T * .43 + 1) * .05 * drift; camera.position.z += Math.sin(T * .27 + 2) * .09 * drift; if (R.storm) camera.position.y += Math.sin(T * 1.1) * .9 * drift; camera.lookAt(aim.x + Math.sin(T * .19) * .12 * drift, aim.y + Math.sin(T * .37) * .07 * drift, aim.z); }
    if (atSea && drift) camera.rotateZ(Math.sin(clock * .55) * .006 * atSea * (W.mode === 'roam' ? .5 : 1)); // the ship rolls a little
    if (drift) { for (const f of school) if (f.parent.visible) swimTo(f, U.t.value); if (groups.Lab.visible) { places.orb.rotation.y = clock * .5; places.orb.rotation.x = Math.sin(clock * .3) * .3; places.orb.position.y = 2.1 + Math.sin(clock * .9) * .07; } const s = groups.Serpent; if (s.visible) { s.position.y = s.userData.y + Math.sin(clock * .8) * .5; s.rotation.z = Math.sin(clock * .5) * .035; } lamps.forEach((l, i) => l.intensity = l.userData.base * (1 + Math.sin(clock * 2.3 + i * 2) * .035 + (R.fire && !i ? Math.sin(clock * 11) * .12 + Math.sin(clock * 17) * .08 : 0))); }
    if (rain.visible) { rain.position.set(camera.position.x, camera.position.y - 12 - (clock * 26 % 12), camera.position.z); U.flash.value = still ? 0 : .34 * Math.max(0, Math.sin(Math.min(1, (clock % 11) / 1.6) * Math.PI)) ** 2; /* one slow glow of lightning every 11 seconds, never a strobe */ }
    const mp = motes.geometry.attributes.position.array, ms = motes.userData.seed, inside = !!R.box || R.indoor, sz = inside ? 5 : 14; motes.visible = !R.storm; if (motes.visible) { motes.material.color.set(R.fire ? '#ffb870' : inside ? '#ffe9b8' : '#ffd0ee'); motes.material.size = inside ? .022 : .05; for (let i = 0; i < ms.length; i += 3) { const wrap = (v, c) => c + ((v % 1 + 1) % 1 - .5) * sz * 2, u = clock * .012; mp[i] = wrap(ms[i] + u * (.6 + ms[i + 1]) - camera.position.x / sz / 2, camera.position.x); mp[i + 1] = wrap(ms[i + 1] + u * .8 - camera.position.y / sz / 2, camera.position.y); mp[i + 2] = wrap(ms[i + 2] + Math.sin(clock * .2 + ms[i] * 9) * .01 - camera.position.z / sz / 2, camera.position.z); } motes.geometry.attributes.position.needsUpdate = true; }
    movePeople(dt); sky.position.copy(camera.position); W.camera = camera; if (!W.blind) renderer.render(scene, camera); if (W.mode === 'roam') hooks.frame?.();
  };
  W.info = renderer.info; W.scene = scene;
  // Mobile backgrounds need only 30 fps; exploration stays responsive at up
  // to 60 fps. Measure rendered-frame intervals, not deliberately skipped RAFs.
  function loop(t) {
    if (!W.ok) return;
    if (!W.manual) requestAnimationFrame(loop);
    if (document.hidden || W.mode === 'off') { last = 0; lastBudgetMode = ''; return; }
    const mode = W.mode === 'roam' ? 'interactive' : 'passive';
    const interval = 1000 / (phone && mode === 'passive' ? 30 : 60);
    if (mode !== lastBudgetMode) { lastBudgetMode = mode; last = 0; slow = 0; frames = 0; }
    const raw = last ? t - last : interval;
    if (last && raw < interval - 2) return;
    last = t;
    W.step(Math.min(.05, Math.max(0, raw) / 1000));
    // Ignore suspended-tab gaps and reduce resolution only for sustained overload.
    if (raw < 250) {
      slow = frames ? slow * .92 + raw * .08 : raw;
      if (++frames >= 75) {
        if (slow > interval * 1.35 && quality > .6) { quality = Math.max(.6, quality * .85); size(); }
        frames = 0;
      }
    }
  }
  build().catch(e => { fail(e); window.dispatchEvent(new Event('worldchange')); });
} catch (e) { fail(e); setTimeout(() => window.dispatchEvent(new Event('worldchange'))); }
