// The 3D side of the game: draws every place, moves the camera behind conversations, and runs the walking-about parts.
// What goes where is in overworld.js. index.html talks to this file only through window.World.
import * as THREE from 'three';
import outside, { toolbox, swimTo, halfW, CARDS } from './ship.js';
import { SECTIONS, OFFSETS, load } from './sections.js';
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
    // always night on this side of Aeterra: no glow on the horizon but the sea's own
    vec3 c=mix(vec3(.012,.014,.05),vec3(.005,.006,.028),smoothstep(.0,.34,y));c=mix(c,vec3(.0015,.0025,.012),smoothstep(.25,.8,y));
    c=mix(c,vec3(.012,.035,.085),smoothstep(.1,.0,y)*(.45+.35*w));
    float cl=sin(n.x*7.+t*.012+sin(n.z*5.)*1.3)+sin(n.z*9.-t*.009+n.y*30.);c=mix(c,vec3(.022,.02,.065),smoothstep(1.,1.15,cl)*smoothstep(.02,.1,y)*smoothstep(.34,.12,y)*.6);
    vec3 g=floor(n*130.);float s=h(g);vec3 f=fract(n*130.)-.5;c+=step(.989,s)*smoothstep(.34,.0,length(f))*smoothstep(.03,.2,y)*1.25*(.65+.35*sin(t*1.6+s*900.))*vec3(.9,.95,1.);
    vec3 m1=normalize(vec3(-.62,.36,-.7)),m2=normalize(vec3(-.42,.46,-.78));float a=dot(n,m1),b=dot(n,m2);
    c+=vec3(.05,.065,.13)*pow(max(a,0.),60.)+vec3(.03,.06,.08)*pow(max(b,0.),120.);
    c=mix(c,vec3(1.,.95,.93),smoothstep(.9945,.9949,a));c=mix(c,vec3(.86,.72,.95),smoothstep(.9945,.9949,a)*step(.9962,dot(n,normalize(m1+vec3(.035,-.03,0.)))));c=mix(c,vec3(.75,.96,1.),smoothstep(.9962,.9965,b));
    vec3 q=mix(vec3(.16,.22,.42),vec3(.03,.045,.13),smoothstep(-.05,.5,y+.08*sin(n.x*8.+t*.4)+.06*sin(n.z*13.-t*.5)));c=mix(c,q+flash*vec3(.5,.55,.7),storm);
    gl_FragColor=vec4(c,1.);
    #include <colorspace_fragment>
    }` })); scene.add(sky);
  const sea = new THREE.Mesh(new THREE.PlaneGeometry(1300, 1300).rotateX(-Math.PI / 2), new THREE.ShaderMaterial({ uniforms: U, vertexShader: 'varying vec3 w;void main(){w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',
    fragmentShader: `uniform float t;varying vec3 w;void main(){float hull=8.2*(1.-pow(min(1.,abs(w.x+1.)/43.),2.6));if(abs(w.z)<hull-.9&&abs(w.x)<44.)discard;
    float r=length(w-cameraPosition),fade=smoothstep(330.,40.,r);float a=sin(w.x*.16+t*.7+sin(w.z*.11+t*.3)*1.6)+sin(w.z*.23-t*.5+sin(w.x*.07)*2.);float b=sin(w.x*.5+w.z*.21+t)+sin(w.z*.62-w.x*.13-t*.8);
    vec3 c=vec3(.004,.016,.055);c=mix(c,vec3(.007,.03,.085),step(.25,a)*fade);c=mix(c,vec3(.014,.07,.15),step(1.35,a)*fade);c=mix(c,vec3(.55,.72,.95),step(1.78,b)*step(.2,a)*fade*.7);
    float foam=abs(w.z)-hull;c=mix(c,vec3(.75,.97,1.),step(foam,.55+.35*sin(w.x*.9+t*1.4))*step(abs(w.x+1.),45.)*.85);
    float isl=length((w.xz-vec2(0.,96.))/vec2(50.,33.));isl=isl>4.?9.:isl;c=mix(c,vec3(.45,.9,.95),step(isl,1.06+.025*sin(t*.9+w.x*.3))*uIsl(w.x)*.7);
    c=mix(c,vec3(.011,.028,.07),smoothstep(120.,640.,r));gl_FragColor=vec4(c,1.);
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
  const ramp = new THREE.DataTexture(new Uint8Array([72, 158, 255]), 3, 1, THREE.RedFormat); ramp.needsUpdate = true;
  // paper: the cast's material. No light or shadow falls on it; only a faint tint from the room, set in enter()
  const mats = { paper: new THREE.MeshBasicMaterial({ vertexColors: true, side: 2 }), flat: new THREE.MeshToonMaterial({ vertexColors: true, gradientMap: ramp, side: 2 }), glow: new THREE.MeshBasicMaterial({ vertexColors: true, side: 2 }), glass: new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: .3, depthWrite: false }),
    ink: new THREE.ShaderMaterial({ side: THREE.BackSide, vertexShader: 'void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xyz+=n*(.0026+.00135*min(14.,-p.z));gl_Position=projectionMatrix*p;}', fragmentShader: 'void main(){gl_FragColor=vec4(.045,.03,.1,1.);}' }) };
  const air = new THREE.HemisphereLight('#c9bcff', '#6a4a9a', 1.9); scene.add(air); // softer and bluer out of doors, see enter()
  const sun = new THREE.DirectionalLight('#a9c2ff', 1.25); sun.castShadow = true; Object.assign(sun.shadow.camera, { left: -70, right: 70, top: 55, bottom: -45, near: 1, far: 220 }); sun.shadow.mapSize.set(phone ? 1024 : 2048, phone ? 1024 : 2048); sun.shadow.normalBias = .12; sun.shadow.bias = -.0016; scene.add(sun, sun.target);
  const lamps = Array.from({ length: 6 }, () => { const l = new THREE.PointLight('#ffe2cc', 0, 26, 1.5); scene.add(l); return l; });

  let ship, orb = null, toolArgs, school = [], sails = [], groups = {}, room = null, R = null, clock = 0, last = 0, slow = 0, frames = 0, lastBudgetMode = '';
  const OUTSIDE = ['Hull', 'Decks', 'Deckhouse', 'Masts', 'Rigging', 'ControlRopes', 'Sails', 'Figurehead', 'Lifeboats', 'PortGlow', 'Gate'], WINDOW = ['Hull', 'Decks', 'Masts', 'Rigging'];

  async function build() {
    await new Promise(r => setTimeout(r, 30));
    const art = new THREE.TextureLoader(), cards = Object.fromEntries(CARDS.map(n => { const t = art.load(new URL(`cards/${n}.webp`, import.meta.url)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = Math.min(phone ? 2 : 8, renderer.capabilities.getMaxAnisotropy()); return [n, t]; }));
    // your painted sheets: names in PAINTED, pictures in ../textures/. One that can't be loaded is skipped and that part keeps its flat colours
    const painted = {}; await Promise.all((O.PAINTED || []).map(async n => { try { const t = await art.loadAsync(new URL(`../textures/${n}.png`, import.meta.url)); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (phone && t.image.width > 2048) { const c = document.createElement('canvas'); c.width = c.height = 2048; c.getContext('2d').drawImage(t.image, 0, 0, 2048, 2048); t.image = c; } painted[n] = t; } catch { console.warn('No picture called textures/' + n + '.png'); } }));
    mats.paperPainted = Object.fromEntries(Object.entries(painted).map(([n, map]) => [n, new THREE.MeshBasicMaterial({ map, side: 2 })]));
    mats.painted = Object.fromEntries(Object.entries(painted).map(([n, map]) => [n, new THREE.MeshToonMaterial({ map, gradientMap: ramp, side: 2 })]));
    toolArgs = { cards, painted }; ship = new THREE.Group(); ship.name = 'The_Sunset'; scene.add(ship);
    { const T = toolbox(toolArgs); outside(T); const work = T.finish(); let r, t = performance.now(); while (!(r = work.next()).done) if (performance.now() - t > 24) { await new Promise(q => setTimeout(q)); t = performance.now(); } for (const n in r.value) hang(r.value[n], ship); }
    mark = marker(); W.ok = true; document.body.dataset.world = 'on'; done(true); window.dispatchEvent(new Event('worldchange')); requestAnimationFrame(loop);
  }

  // The game's own materials, shared by every section
  const toon = {};
  // sails breathe with the wind
  const breathe = m => { m.onBeforeCompile = s => { s.uniforms.t = U.t; s.vertexShader = 'uniform float t;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\ntransformed.x+=sin(t*1.3+position.z*.35+position.y*.4)*.16;transformed.z+=sin(t*1.1+position.y*.5+position.x*.2)*.07;'); }; m.customProgramCacheKey = () => 'sail'; return m; };
  function hang(part, to) {
    part.traverse(o => { if (!o.isMesh) return; const of = part.name, s = o.material, k = s.name + (s.map ? o.name : ''); toon[k] ||= new THREE.MeshToonMaterial({ color: s.color, gradientMap: ramp, emissive: s.emissive, emissiveIntensity: s.emissive.getHex() ? .75 : 1, vertexColors: s.vertexColors, side: 2, map: s.map, alphaTest: s.alphaTest, transparent: s.transparent, opacity: s.opacity, depthWrite: s.depthWrite });
      // two colours on the same flat surface would flicker: each colour has its own place in the pile, see OFFSETS in sections.js
      if (toon[k].polygonOffsetUnits === 0) { toon[k].polygonOffset = true; toon[k].polygonOffsetUnits = OFFSETS[s.name] ?? 1; }
      if (s.map) { toon[k].emissive.set('#ffffff'); toon[k].emissiveMap = s.map; toon[k].emissiveIntensity = .35; } if (s.name === 'fish') toon[k].emissive.set('#3a3a4a'); if (s.name === 'glass') toon[k].opacity = .1; if (s.name === 'tankWater') { toon[k].emissive.set('#1f8fff'); toon[k].emissiveIntensity = 1; toon[k].opacity = .16; } if (s.name === 'sail') toon[k].emissive.set('#5a2040');
      o.userData.mat = s.name; if (s.name.startsWith('paint')) { o.material = s.userData.toon ||= new THREE.MeshToonMaterial({ map: s.map, gradientMap: ramp, side: 2 }); o.castShadow = true; o.receiveShadow = !['Lifeboats', 'Deckhouse'].includes(of); return; } o.material = toon[k]; const clear = ['glass', 'tankWater', 'fish'].includes(s.name); o.castShadow = !clear && s.name !== 'rope' && of !== 'ControlRopes'; o.receiveShadow = !clear && !['Lifeboats', 'Deckhouse'].includes(of); });
    if (part.name === 'Sails') { let cloth; part.traverse(o => { if (o.isMesh) o.material = cloth ||= breathe(o.material.clone()); }); if (!cloth.map) cloth.emissive.set('#2a1440'); }
    if (part.name === 'Globe') { const c = V(-33.9, 8.75, 0); part.children.forEach(m => m.geometry.translate(-c.x, -c.y, -c.z)); part.position.copy(c); } if (part.name === 'AquariumFish') school = part.children;
    part.visible = false; groups[part.name] = part; to.add(part);
  }

  /* ---------- sections ----------
     Each room or place is a section: its own file, fetched and built when it is needed, and let go again when there are too many.
     enter() needs the room's sections now; the rooms next door are then made ready a few milliseconds at a time while Alex walks. */
  const jobs = {}, queue = []; let uses = 0, waiting = '', weight = 0;
  const BUDGET = phone ? 260000 : 1200000; // triangles kept in memory besides the outside of the ship
  const shown = r => r.show.flatMap(s => s === 'outside' ? OUTSIDE : s === 'window' ? WINDOW : [s]).concat((r.close || []));
  const needs = name => { const list = new Set(shown(O.ROOMS[name])); return Object.keys(SECTIONS).filter(k => SECTIONS[k].some(g => list.has(g))); };
  const ready = name => needs(name).every(k => jobs[k]?.done || jobs[k]?.failed);
  function* work(k) { const j = jobs[k], made = j.mod(toolArgs, toolbox, mats); let r; while (!(r = made.next()).done) yield; j.parts = Object.values(r.value); j.tris = 0;
    for (const g of j.parts) { if (g.isGroup && !SECTIONS[k].places) hang(g, ship); else { g.visible = false; scene.add(g); groups[g.name] = g; } g.traverse(o => { if (o.isMesh) j.tris += (o.geometry.index || o.geometry.attributes.position).count / 3; }); }
    if (k === 'lab') orb = groups.Lab.getObjectByName('orb'); weight += j.tris; j.done = true;
    if (j.failed) { j.failed = 0; for (const n in grids) if (needs(n).includes(k)) delete grids[n]; } const on = room && shown(R); for (const g of j.parts) if (on && on.includes(g.name)) g.visible = true; }
  const finishNow = k => { const j = jobs[k]; if (!j || j.done || !j.mod) return; j.work ||= work(k); while (!j.work.next().done); j.work = null; };
  // Fetch a section's file. If it can't be fetched, the room is shown without it and it is asked for again next time.
  const fetchSection = k => { const j = jobs[k] ||= {}; return j.mod ? Promise.resolve() : j.wait ||= load(k, j.failed).then(m => { j.mod = m; }, () => { j.failed = (j.failed || 0) + 1; console.warn('Could not load the section ' + k); }).finally(() => { j.wait = null; }); };
  // Everything a room needs, now. True if it is all there; otherwise the picture is faded out until the files arrive.
  function need(name) { const list = needs(name); for (const k of list) { (jobs[k] ||= {}).used = ++uses; finishNow(k); } if (ready(name)) { waiting = ''; delete document.body.dataset.fetching; return true; }
    waiting = name; document.body.dataset.fetching = '1'; Promise.all(list.map(fetchSection)).then(() => { if (waiting !== name) return; for (const k of list) finishNow(k); waiting = ''; delete document.body.dataset.fetching; if (room === name) { room = null; enter(name); fieldFor = ''; } }); return false; }
  // The rooms through each door from here
  function nextDoor(name) { queue.length = 0; const near = new Set([...needs(name), ...O.DOORS.filter(d => d[0] === name).flatMap(d => needs(d[2]))]); for (const k of near) if (!jobs[k]?.done && !(jobs[k]?.failed > 3)) { queue.push(k); fetchSection(k); } for (const n of new Set([name, ...O.DOORS.filter(d => d[0] === name).map(d => d[2])])) if (O.ROOMS[n].floor.length && !grids[n]) queue.push('walls ' + n);
    // let go of the sections used longest ago, never one from here or next door
    for (const k of Object.keys(jobs).filter(k => jobs[k].done && !near.has(k)).sort((a, b) => jobs[a].used - jobs[b].used)) { if (weight <= BUDGET) break; const j = jobs[k]; for (const g of j.parts) { g.traverse(o => o.geometry?.dispose()); g.removeFromParent(); delete groups[g.name]; } if (k === 'apollo') school = []; if (k === 'lab') orb = null; weight -= j.tris; j.done = false; j.parts = null; } }
  function chip(ms) { const k = queue[0]; if (!k) return; const j = jobs[k] ||= {}; if (k.startsWith('walls ')) { const n = k.slice(6); if (!ready(n)) { queue.shift(); return; } j.work ||= survey(O.ROOMS[n], n); }
    else if (j.done) { queue.shift(); return; } if (!j.mod) { queue.shift(); if (j.wait) queue.push(k); return; } j.work ||= work(k); j.used ??= ++uses; const t = performance.now(); do { if (j.work.next().done) { j.work = null; queue.shift(); break; } } while (performance.now() - t < ms); }
  W.sections = () => ({ weight, waiting, queue: [...queue], done: Object.keys(jobs).filter(k => jobs[k].done) });

  // Light falling in: a glowing pane, a beam, and the patch where it lands. Listed per room as beams in overworld.js.
  const beamMat = new THREE.ShaderMaterial({ uniforms: { t: U.t }, transparent: true, depthWrite: false, side: 2, blending: THREE.AdditiveBlending, vertexShader: 'attribute vec4 tint;varying vec4 c;varying vec3 w;void main(){c=tint;w=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `uniform float t;varying vec4 c;varying vec3 w;void main(){float r=c.a<0.?.72+.28*sin(w.x*5.+t*1.3+sin(w.z*4.-t)*1.5)*sin(w.z*4.6-t*1.1+w.y*3.):1.;gl_FragColor=vec4(c.rgb*abs(c.a)*r,1.);
    #include <colorspace_fragment>
    }` }), beamed = {}; let beamNow = null;
  function shafts(name) { if (beamNow) beamNow.visible = false; const list = O.ROOMS[name].beams; if (!list) { beamNow = null; return; } if (!beamed[name]) { const P = [], C = [], floorY = O.ROOMS[name].floor[0].y + .06, tri = (q, col, al) => { for (const k of [0, 1, 2, 0, 2, 3]) { P.push(q[k].x, q[k].y, q[k].z); C.push(col.r, col.g, col.b, al[k]); } };
      for (const b of list) for (const s of b.both ? [1, -1] : [1]) { const col = new THREE.Color(b.color || '#a9c4ff'), K = (b.water ? -1.5 : 1) * (b.k ?? .4) * .17, [w, h] = b.size, side = b.both || b.hull, c = V(b.at[0], b.at[1], side ? s * (halfW(b.at[0], b.at[1]) - .42) : b.at[2] * (b.both ? s : 1)), d = V(b.into[0], b.into[1], b.into[2] * s), u = b.across === 'x' ? V(1, 0, 0) : V(0, 0, 1), box4 = (o, g, m) => [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([i, j]) => o.clone().addScaledVector(u, i * w / 2 * g).add(V(0, j * h / 2 * m, 0)));
        const a = box4(c, 1, 1); if (b.pane !== 0) tri(a, col, Array(4).fill(K * (b.pane ?? 1) * 2.4)); for (const [g, f] of [[1, .55], [.55, .5]]) { const n = box4(c, g, g), e = box4(c.clone().add(d), g * 1.18, g * .8); for (let i = 0; i < 4; i++) { const l = (i + 1) % 4; tri([n[i], n[l], e[l], e[i]], col, [K * f, K * f, 0, 0]); } }
        const k = (c.y - floorY) / -d.y; if (d.y < 0 && k < 3) { const m = c.clone().addScaledVector(d, k * .92).setY(floorY), f = V(d.x, 0, d.z).normalize(), r = h * .75; for (const [g, q] of [[1.1, .5], [.8, .6]]) { const v = (i, j) => m.clone().addScaledVector(u, i * w / 2 * g).addScaledVector(f, j * r * g); tri([v(-1, -1), v(1, -1), v(1, 1), v(-1, 1)], col, Array(4).fill(K * q * (b.pool ?? .6))); } } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('tint', new THREE.Float32BufferAttribute(C, 4)); const m = new THREE.Mesh(g, beamMat); m.frustumCulled = false; m.renderOrder = 4; scene.add(m); beamed[name] = m; } beamNow = beamed[name]; beamNow.visible = true; }
  // Show one room and light it
  function enter(name) {
    if (room === name) return; room = name; R = O.ROOMS[name]; need(name); const on = new Set(shown(R)); for (const n in groups) groups[n].visible = on.has(n);
    lamps.forEach((l, i) => { const p = R.lamps[i]; l.intensity = p ? p[4] ?? R.power ?? 24 : 0; l.userData.base = l.intensity; if (p) { l.position.set(p[0], p[1], p[2]); l.color.set(p[3] || '#ffe2cc'); } });
    sea.visible = !R.storm && !R.indoor; swell.visible = rain.visible = !!R.storm; U.storm.value = R.storm ? 1 : 0; U.isle.value = name === 'island' ? 1 : 0; canvas.style.filter = R.grey ? 'grayscale(1) brightness(1.5) contrast(1.08)' : '';
    const c = R.sun || (R.indoor ? [R.lamps[0]?.[0] || 640, 0, 0] : [4, 12, 0]); sun.position.set(c[0] + 31, c[1] + 50, c[2] + 70 * (name === 'port' || name === 'island' ? -1 : 1)); sun.target.position.set(...c); sun.target.updateMatrixWorld(); sun.intensity = R.sunlight ?? (R.indoor ? .8 : R.storm ? .7 : 1.25); const out = !R.box && !R.indoor, A = R.air || (R.box || R.indoor ? ['#c9bcff', '#6a4a9a', 1.9] : ['#8f9dff', '#352a72', 1.35]); air.color.set(A[0]); air.groundColor.set(A[1]); air.intensity = A[2]; { const t = R.tint || (R.storm ? '#aab4e0' : out ? '#dfe2ff' : '#f6efff'); mats.paper.color.set(t); for (const k in mats.paperPainted || {}) mats.paperPainted[k].color.set(t); } shafts(name); renderer.shadowMap.needsUpdate = true;
    if (name === 'port') groups.Gate.visible = false; // open for the gangway
    crowd(name); nextDoor(name);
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
    if (!W.ok) return false; W.mode = 'talk'; crumbs.visible = false; let s = shotFor(place), own = O.SCENE_SHOTS[id]; if (own && beat > (own.only ?? 1e9)) own = null; if (own?.shot) s = shotFor(own.shot); const mine = own && beat >= (own.after || 0) && own.cams, cams = mine || s.cams; enter(s.room); me = null; if (avatar) avatar.visible = false; if (mark) mark.visible = false; for (const f of figures) f.g.visible = f.name === 'crew';
    // one angle for the whole scene, so the room never jumps about; it only leans towards whoever is speaking
    const c = cams[(id || '').length % cams.length], key = s.room + JSON.stringify(c); eyeTo.set(...c[0]); aimTo.set(...c[1]); const d = aimTo.clone().sub(eyeTo), across = V(-d.z, 0, d.x).normalize(); aimTo.addScaledVector(across, side * d.length() * .05); eyeTo.addScaledVector(across, side * .16);
    if (key !== shotKey) { shotKey = key; born = clock; eye.copy(eyeTo); aim.copy(aimTo); }
    const sp = mine && own.serpent || s.serpent; serpent(sp); sun.intensity = s.dim ? .8 : R.sunlight ?? (R.indoor ? .8 : R.storm ? .7 : 1.25); size(); return true;
  };
  let callSerpent = null; function serpent(p) { const g = groups.Serpent; if (g) g.visible = !!p; if (p && !g) { const k = 'serpent'; fetchSection(k).then(() => { finishNow(k); if (callSerpent === p) serpent(p); }); } callSerpent = p; if (p && g) { g.position.set(p[0], p[1], p[2]); g.rotation.y = p[3]; g.scale.setScalar(1.35); g.userData.y = p[1]; } }
  W.title = () => { if (!W.ok) return false; W.mode = 'title'; crumbs.visible = false; me = null; enter('open'); if (avatar) avatar.visible = false; if (mark) mark.visible = false; serpent(); size(); return true; };

  /* ---------- walking about ---------- */
  let me = null, avatar = null, mark = null, hooks = {}, goals = [], look = { yaw: 0, pitch: -.18 }, focus = null, busy = 0, keys = new Set(), stick = { x: 0, y: 0 }, ep = 1, seen = () => false, targets = [], dist = 4;
  function marker() { const g = new THREE.Group(), gem = new THREE.Mesh(new THREE.OctahedronGeometry(.17), new THREE.MeshBasicMaterial({ color: '#3ff7e1' })), ring = new THREE.Mesh(new THREE.RingGeometry(.42, .55, 28).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#3ff7e1', transparent: true, opacity: .8, side: 2, depthWrite: false })), beam = new THREE.Mesh(new THREE.CylinderGeometry(.42, .42, 2.4, 20, 1, true).translate(0, 1.2, 0), new THREE.MeshBasicMaterial({ color: '#3ff7e1', transparent: true, opacity: .13, side: 2, depthWrite: false })); gem.scale.y = 1.6; ring.position.y = .04; g.add(gem, ring, beam); g.visible = false; g.userData = { gem, ring }; scene.add(g); return g; }
  const ground = (r, x, z, y, step = .36) => { let best = null; for (const f of r.floor) { if (x < f.x[0] || x > f.x[1] || z < f.z[0] || z > f.z[1]) continue; const h = f.y2 == null ? f.y : lerp(f.y, f.y2, (x - f.x[0]) / (f.x[1] - f.x[0])); if (h - y > step || y - h > Math.max(step, .8)) continue; if (f.hull && Math.abs(z) > halfW(x, f.y + .5) - f.hull) continue; if (f.round && ((x - f.round[0]) / f.round[2]) ** 2 + ((z - f.round[1]) / f.round[3]) ** 2 > 1) continue; if (best === null || h > best) best = h; } return best; };
  // What is solid is read straight from the models: every visible surface between knee and shoulder height is marked on a fine grid,
  // widened by Alex's own width. Move or swap a model and the walls follow. A room can add invisible boxes with solid: [[x0, x1, z0, z1]].
  const CELL = .1, SLICE = .25, SOFT = new Set(['rope', 'line', 'sail', 'fish', 'flame', 'tankWater']), grids = {};
  function grid(r) { const n = Object.keys(O.ROOMS).find(k => O.ROOMS[k] === r); if (grids[n]) return grids[n]; for (const k of needs(n)) finishNow(k); if (!ready(n)) return null; const w = survey(r, n); while (!w.next().done); return grids[n]; }
  function* survey(r, n) { const f = r.floor, x0 = Math.min(...f.map(q => q.x[0])) - .5, x1 = Math.max(...f.map(q => q.x[1])) + .5, z0 = Math.min(...f.map(q => q.z[0])) - .5, z1 = Math.max(...f.map(q => q.z[1])) + .5, y0 = Math.min(...f.map(q => Math.min(q.y, q.y2 ?? q.y))), nx = Math.ceil((x1 - x0) / CELL), nz = Math.ceil((z1 - z0) / CELL), raw = new Uint32Array(nx * nz * 2), A = V(0, 0, 0), B = V(0, 0, 0), C = V(0, 0, 0), top = y0 + 64 * SLICE;
    const names = new Set(r.show.flatMap(s => s === 'outside' ? OUTSIDE : s === 'window' ? ['Hull'] : [s]).concat(r.close || [])); const all = []; for (const g of names) groups[g]?.traverse(o => { if (o.isMesh && !SOFT.has(o.userData.mat)) all.push(o); }); for (const o of all) { yield; o.updateWorldMatrix(true, false); const P = o.geometry.attributes.position, I = o.geometry.index, m = o.matrixWorld, N = I ? I.count : P.count;
      for (let i = 0; i < N; i += 3) { const at = k => I ? I.getX(i + k) : i + k; A.fromBufferAttribute(P, at(0)).applyMatrix4(m); B.fromBufferAttribute(P, at(1)).applyMatrix4(m); C.fromBufferAttribute(P, at(2)).applyMatrix4(m);
        if (Math.max(A.x, B.x, C.x) < x0 || Math.min(A.x, B.x, C.x) > x1 || Math.max(A.z, B.z, C.z) < z0 || Math.min(A.z, B.z, C.z) > z1 || Math.max(A.y, B.y, C.y) < y0 + .2 || Math.min(A.y, B.y, C.y) > top) continue;
        const u = Math.max(1, Math.ceil(Math.max(A.distanceTo(B), A.distanceTo(C), B.distanceTo(C)) / .09)); for (let j = 0; j <= u; j++) for (let k = 0; k <= u - j; k++) { const p = j / u, q = k / u, w = 1 - p - q, X = Math.floor((A.x * w + B.x * p + C.x * q - x0) / CELL), Z = Math.floor((A.z * w + B.z * p + C.z * q - z0) / CELL), Y = Math.floor((A.y * w + B.y * p + C.y * q - y0) / SLICE); if (X < 0 || Z < 0 || X >= nx || Z >= nz || Y < 0 || Y > 63) continue; raw[(Z * nx + X) * 2 + (Y >> 5)] |= 1 << (Y & 31); } } }
    const wide = new Uint32Array(raw.length); for (let z = 0; z < nz; z++) { if (z % 12 === 0) yield; for (let x = 0; x < nx; x++) { const i = (z * nx + x) * 2, a = raw[i], b = raw[i + 1]; if (a || b) for (let dz = -2; dz <= 2; dz++) for (let dx = -2; dx <= 2; dx++) if (dx * dx + dz * dz < 6 && x + dx >= 0 && x + dx < nx && z + dz >= 0 && z + dz < nz) { const j = ((z + dz) * nx + x + dx) * 2; wide[j] |= a; wide[j + 1] |= b; } } }
    return grids[n] = { x0, z0, y0, nx, nz, raw, wide };
  }
  const hit = (G, bits, i, lo, hi) => { for (let k = Math.max(0, lo); k <= Math.min(63, hi); k++) if (bits[i * 2 + (k >> 5)] >>> (k & 31) & 1) return true; return false; };
  const solid = (r, x, z, y) => { if (r.solid?.some(s => x > s[0] && x < s[1] && z > s[2] && z < s[3])) return true; const G = grid(r); if (!G) return false; const X = Math.floor((x - G.x0) / CELL), Z = Math.floor((z - G.z0) / CELL); if (X < 0 || Z < 0 || X >= G.nx || Z >= G.nz) return true;
    const step = r.floor.some(f => f.y2 != null && x > f.x[0] - .3 && x < f.x[1] + .3 && z > f.z[0] && z < f.z[1] && Math.abs(lerp(f.y, f.y2, clamp((x - f.x[0]) / (f.x[1] - f.x[0]), 0, 1)) - y) < .5); return hit(G, G.wide, Z * G.nx + X, Math.ceil((y - G.y0 + (step ? .8 : .3)) / SLICE), Math.floor((y - G.y0 + 1.4) / SLICE)); };
  // the same grid as a picture, for the little map
  const plans = {}; W.plan = (n, y) => { const k = n + Math.round(y / 1.2); if (plans[k]) return plans[k]; const G = grid(O.ROOMS[n]), c = document.createElement('canvas'); if (!G) return { canvas: c, x: 0, z: 0, w: 1, h: 1 }; c.width = G.nx; c.height = G.nz; const g = c.getContext('2d'), d = g.createImageData(G.nx, G.nz); for (let i = 0; i < G.nx * G.nz; i++) if (hit(G, G.raw, i, Math.ceil((y - G.y0 + .3) / SLICE), Math.floor((y - G.y0 + 1.4) / SLICE))) d.data.set([25, 26, 85, 255], i * 4); g.putImageData(d, 0, 0); return plans[k] = { canvas: c, x: G.x0, z: G.z0, w: G.nx * CELL, h: G.nz * CELL }; };
  const people = (x, z) => figures.some(f => f.g.visible && !f.path && Math.abs(f.g.position.y - me.y) < 1.6 && Math.hypot(f.g.position.x - x, f.g.position.z - z) < .42);
  W.free = (n, x, y, z, step) => { const r = O.ROOMS[n], h = ground(r, x, z, y, step); return h !== null && !solid(r, x, z, h) ? h : null; };
  // the glowing trail on the floor: every walkable spot in the room knows its next step towards the goal
  const DOTS = 9, STEP = .4, crumbs = new THREE.InstancedMesh(new THREE.CircleGeometry(.11, 4).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#3ff7e1', transparent: true, opacity: .85, depthWrite: false }), DOTS); crumbs.frustumCulled = false; crumbs.visible = false; scene.add(crumbs);
  let field = null, fieldFor = '', crumbM = new THREE.Matrix4();
  const cell = (x, y, z) => Math.round(x / STEP) + ',' + Math.round(z / STEP) + ',' + Math.round(y / 1.5), near = (x, y, z) => { let best = null, bd = 9; for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (let l = -1; l <= 1; l++) { const c = field.get(cell(x + i * STEP, y + l * 1.5, z + j * STEP)); if (!c || Math.abs(c.p[1] - y) > .8) continue; const d = Math.hypot(c.p[0] - x, c.p[2] - z); if (d < bd) { bd = d; best = c; } } return best; };
  function chart(p) { field = new Map(); const q = [], put = (x, y, z, next) => { const h = W.free(room, x, y, z, .6); if (h === null) return; const k = cell(x, h, z); if (field.has(k)) return; const c = { p: [x, h, z], next }; field.set(k, c); q.push(c); }; const ix = Math.round(p[0] / STEP), iz = Math.round(p[2] / STEP);
    for (let r = 0; r <= 4 && !q.length; r++) for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) put((ix + i) * STEP, p[1], (iz + j) * STEP, null);
    for (let n = 0; n < q.length; n++) { const c = q[n]; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) put(c.p[0] + a * STEP, c.p[1], c.p[2] + b * STEP, c); } }
  const clear = (a, b) => { const d = Math.hypot(b[0] - a[0], b[2] - a[2]), n = Math.ceil(d / .25); let y = a[1]; for (let i = 1; i <= n; i++) { y = W.free(room, lerp(a[0], b[0], i / n), y, lerp(a[2], b[2], i / n), .6); if (y === null) return false; } return true; };
  function trail(p) { crumbs.visible = false; if (!p) return; const id = room + p.join(); if (id !== fieldFor) { fieldFor = id; chart(p); } let c = near(me.x, me.y, me.z); if (!c) return; const line = [[me.x, me.y, me.z]]; for (let n = 0; c && n < 60; n++, c = c.next) line.push(c.p); W.trail = line; if (line.length < 5) return;
    // straighten the grid steps, then lay the dots
    const way = [line[0]]; for (let i = 0; i < line.length - 1;) { let j = Math.min(line.length - 1, i + 14); while (j > i + 1 && !clear(line[i], line[j])) j--; way.push(line[j]); i = j; }
    let n = 0, want = 1.1 + (still ? 0 : clock * .8 % .8), run = 0; for (let i = 1; i < way.length && n < DOTS; i++) { const a = way[i - 1], b = way[i], d = Math.hypot(b[0] - a[0], b[2] - a[2]); while (want <= run + d && n < DOTS) { const t = (want - run) / d, s = Math.min(1, (want - 1) * 1.6, (1.1 + DOTS * .8 - want) * .9); const x = lerp(a[0], b[0], t), z = lerp(a[2], b[2], t); crumbM.makeScale(Math.max(.01, s), 1, Math.max(.01, s)).setPosition(x, (W.free(room, x, lerp(a[1], b[1], t), z) ?? lerp(a[1], b[1], t)) + .05, z); crumbs.setMatrixAt(n++, crumbM); want += .8; } run += d; }
    crumbs.count = n; crumbs.instanceMatrix.needsUpdate = true; crumbs.visible = n > 0; }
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
    for (const n in O.CREW) { const c = O.CREW[n], w = c.when.find(w => ep >= w[0] && ep <= w[1]); if (!w || w[2] !== room || waiting.has(n) || (c.after && !seen(c.after))) continue; const says = c.says.filter(s => seen(s[0])); add(n, w[3], w[4], { talks: true, says }); }
    targets = [...goals.filter(g => g.room === room).map(g => ({ kind: 'goal', goal: g, p: g.at, r: 1.5, label: g.label || (g.who ? 'Talk to ' + g.who : 'Continue') })), ...figures.filter(f => f.says?.length).map(f => ({ kind: 'talk', who: f.name, says: f.says, p: f.home, r: 1.9, label: 'Talk to ' + f.name })), ...O.SPOTS.filter(s => s.room === room && ep >= s.from).map(s => ({ kind: 'spot', spot: s, p: s.at, r: 1.3, label: s.label })), ...O.DOORS.filter(d => d[0] === room && d[5] !== 'walk').map(d => ({ kind: 'door', door: d, p: d[1], r: 1.15, label: O.ROOMS[d[2]].name }))]; hooks.changed?.(); }
  function place(r, at, yaw) { enter(r); const h = ground(R, at[0], at[2], at[1], 1.2); me = { x: at[0], y: h ?? at[1], z: at[2], yaw, v: 0 }; look.yaw = yaw; look.pitch = -.16; dist = R.dist || 4; if (!avatar) { avatar = person('Alex', mats); scene.add(avatar); } avatar.visible = true; cast(); follow(1); hooks.room?.(r); }
  // Start exploring. goals: where the story continues. hooks: what the page does when something is used.
  W.roam = o => { if (!W.ok) return false; W.mode = 'roam'; hooks = o; goals = o.goals; ep = o.ep; seen = o.seen; keys.clear(); stick.x = stick.y = 0; serpent(o.serpent && [10, -1.5, -30, 3.4]); const area = O.ROOMS[goals[0].room].area, s = o.at && O.ROOMS[o.at.room]?.area === area && W.free(o.at.room, o.at.x, o.at.y, o.at.z) !== null ? [o.at.room, [o.at.x, o.at.y, o.at.z], o.at.yaw] : o.start; vista = null; room = null; place(s[0], s[1], s[2]); size(); return true; };
  W.at = () => me && { room, x: me.x, y: me.y, z: me.z, yaw: me.yaw };
  W.travel = r => { const d = O.DOORS.find(d => d[2] === r); if (d) fade(() => place(r, d[3], d[4])); };
  W.rooms = () => R ? Object.entries(O.ROOMS).filter(([k, r]) => r.area === R.area && O.DOORS.some(d => d[2] === k)).map(([k, r]) => ({ id: k, name: r.name, here: k === room, goal: goals.some(g => g.room === k) })) : [];
  function fade(fn) { if (busy) return; busy = 1; const v = $('veil'); v.classList.add('on'); setTimeout(() => { fn(); setTimeout(() => { v.classList.remove('on'); busy = 0; }, 90); }, still ? 30 : 230); }
  W.use = () => { if (busy || W.mode !== 'roam' || !focus) return; const f = focus; if (f.kind === 'door') window.Sound?.door(); if (f.kind === 'door') return fade(() => place(f.door[2], f.door[3], f.door[4])); keys.clear(); stick.x = stick.y = 0; if (f.kind === 'goal') return fade(() => hooks.goal(f.goal)); if (f.kind === 'spot') return fade(() => hooks.spot(f.spot)); if (f.kind === 'talk') hooks.talk(f.who, f.says); };
  // stopping for a while: Alex stands or sits, and the camera rests on the view
  let vista = null; W.resting = () => !!vista;
  W.rest = v => { vista = v; keys.clear(); stick.x = stick.y = 0; if (v) { busy = 1; eye.set(...v.cam[0]); aim.set(...v.cam[1]); if (innerWidth < innerHeight * .8) { aim.x = lerp(aim.x, v.stand[0], .3); aim.z = lerp(aim.z, v.stand[2], .3); } /* tall phones: keep Alex in the picture */ } else { busy = 0; if (me) follow(1); } size(); };
  function resting(dt) { crumbs.visible = false; const v = vista, T = clock, k = still ? 0 : 1; avatar.visible = true; avatar.position.set(v.stand[0], v.stand[1] + (v.sit ? v.sit - .82 * avatar.scale.y : 0), v.stand[2]); avatar.rotation.y = v.face; avatar.userData.pose(dt, 0, T, !!v.sit); mark.visible = false; camera.position.set(eye.x + Math.sin(T * .21) * .3 * k, eye.y + Math.sin(T * .33) * .12 * k, eye.z + Math.sin(T * .17 + 1) * .3 * k); camera.lookAt(aim.x, aim.y + Math.sin(T * .24) * .12 * k, aim.z); }
  let chatting = false;
  W.hold = (on, who) => { busy = on ? 1 : 0; chatting = !!(on && who); for (const f of figures) if (f.name !== 'crew') f.g.visible = !(on && f.name === who); keys.clear(); stick.x = stick.y = 0; };
  W.stick = (x, y) => { stick.x = x; stick.y = y; }; W.turn = (dx, dy) => { look.yaw -= dx; look.pitch = clamp(look.pitch - dy, -.95, .5); }; W.keys = keys; W.lookYaw = () => look.yaw;
  function walk(dt) {
    let f = (keys.has('f') ? 1 : 0) - (keys.has('b') ? 1 : 0) - stick.y, s = (keys.has('r') ? 1 : 0) - (keys.has('l') ? 1 : 0) + stick.x; if (busy || waiting) f = s = 0; const m = Math.min(1, Math.hypot(f, s)), run = keys.has('run') || (Math.hypot(stick.x, stick.y) > .86), top = m < .12 ? 0 : m * (run ? 5.6 : 3) * (R.dist < 3 ? .72 : 1); me.v = lerp(me.v, top, Math.min(1, dt * 9));
    if (top) { const a = look.yaw + Math.atan2(-s, f); me.yaw += turn(a - me.yaw) * Math.min(1, dt * 11); const dx = Math.sin(a) * me.v * dt, dz = Math.cos(a) * me.v * dt; me.gait = (me.gait || 0) + me.v * dt; if (me.gait > (run ? 1.15 : .78)) { me.gait = 0; window.Sound?.step(R.area); } const go = (x, z) => { const h = ground(R, x, z, me.y); if (h === null || (solid(R, x, z, h) && !solid(R, me.x, me.z, me.y)) || (people(x, z) && !people(me.x, me.z))) return false; me.x = x; me.z = z; me.y = h; return true; }; const far = Math.hypot(dx, dz); let ok = false; for (const t of [0, .3, -.3, .6, -.6, .95, -.95, 1.3, -1.3]) { const l = far * Math.cos(t) ** .5; if (go(me.x + Math.sin(a + t) * l, me.z + Math.cos(a + t) * l)) { ok = true; break; } } if (!ok) me.v *= .6; } if (top) { if (Math.abs(s) > .3 && m) look.yaw += turn(me.yaw - look.yaw) * dt * .55 * (keys.has('look') ? 0 : 1); }
    avatar.position.x = me.x; avatar.position.z = me.z; avatar.position.y = lerp(avatar.position.y, me.y, Math.min(1, dt * 14)); if (Math.abs(avatar.position.y - me.y) > 1.2) avatar.position.y = me.y; avatar.rotation.y = me.yaw; avatar.userData.pose(dt, top ? me.v : 0, clock);
    // on a staircase the next room takes over mid-step, with no fade
    const s2 = O.DOORS.find(d => d[5] === 'walk' && d[0] === room && Math.abs(me.x - d[1][0]) < .35 && Math.abs(me.z - d[1][2]) < 1.4 && Math.abs(me.y - d[1][1]) < .9); if (s2) { enter(s2[2]); cast(); size(); hooks.room?.(s2[2]); follow(Math.min(1, dt * 4)); return; }
    // a marker with nobody at it starts its scene when Alex walks in
    const on = goals.find(g => g.room === room && !g.who && !g.label && Math.abs(me.y - g.at[1]) < 1.4 && Math.hypot(me.x - g.at[0], me.z - g.at[2]) < 1); if (!on) me.armed = true; else if (me.armed && !busy) { me.armed = false; keys.clear(); stick.x = stick.y = 0; fade(() => hooks.goal(on)); return; }
    // nearest thing to use
    let best = null, bd = 9; for (const t of targets) { if (Math.abs(t.p[1] - me.y) > 1.4) continue; const d = Math.hypot(t.p[0] - me.x, t.p[2] - me.z); if (d < t.r && d - (t.kind === 'goal' ? 9 : 0) < bd) { bd = d - (t.kind === 'goal' ? 9 : 0); best = t; } } if (best !== focus) { focus = best; hooks.focus?.(best); }
    // the marker stands on the goal, or on the door that leads there
    let g = goals.find(g => g.room === room), p = g?.at; if (!p) { const r = goals.map(g => W.route(room, g.room)).filter(Boolean).sort((a, b) => a.length - b.length)[0]; const near = r?.[0] && O.DOORS.filter(d => d[0] === room && d[2] === r[0][2]).sort((a, b) => Math.hypot(a[1][0] - me.x, a[1][2] - me.z) - Math.hypot(b[1][0] - me.x, b[1][2] - me.z))[0]; p = near?.[1]; } mark.visible = !!p; if (p) { mark.position.set(p[0], p[1], p[2]); mark.userData.gem.position.y = 2.25 + Math.sin(clock * 2.2) * .09; mark.userData.gem.rotation.y = clock * 1.6; mark.userData.ring.scale.setScalar(1 + Math.sin(clock * 3) * .06); } W.goalAt = p; trail(p);
    follow(Math.min(1, dt * 10));
  }
  const ray = (o, d, b, max) => { let lo = 0, hi = max; for (const k of ['x', 'y', 'z']) { const i = 'xyz'.indexOf(k), inv = 1 / (d[k] || 1e-9), a = (b[0][i] - .25 - o[k]) * inv, c = (b[1][i] + .25 - o[k]) * inv; lo = Math.max(lo, Math.min(a, c)); hi = Math.min(hi, Math.max(a, c)); } return hi >= lo && lo > .02 ? lo : max; };
  const head = V(0, 0, 0), dir = V(0, 0, 0);
  let lift = 0, over = 0;
  function follow(k) { const inside = !!R.box; head.set(me.x, avatar.position.y + (inside ? 1.5 : 1.6), me.z); dir.set(-Math.sin(look.yaw) * Math.cos(look.pitch), -Math.sin(look.pitch) + .02, -Math.cos(look.yaw) * Math.cos(look.pitch)).normalize(); let d = R.dist * (camera.aspect < 1 && !inside ? 1.12 : 1);
    if (R.box) { const b = [...R.box]; if (R.hull) { const w = Math.min(halfW(head.x, head.y), halfW(head.x + dir.x * 2, head.y)) - .5; b[4] = -w; b[5] = w; } for (const [i, a, lo, hi] of [['x', head.x, b[0], b[1]], ['y', head.y, b[2], b[3]], ['z', head.z, b[4], b[5]]]) { if (dir[i] > .001) d = Math.min(d, Math.max(.7, (hi - a) / dir[i])); if (dir[i] < -.001) d = Math.min(d, Math.max(.7, (lo - a) / dir[i])); } } for (const b of R.block || []) d = Math.min(d, ray(head, dir, b, d)); const low = me.y + .35; if (dir.y < 0 && head.y + dir.y * d < low) d = Math.min(d, Math.max(.9, (low - head.y) / dir.y));
    // on deck, stay inside the railings and look down from a little higher instead of drifting out over the sea
    const d0 = d; if (R.area === 'ship' && !inside) while (d > 1.4 && Math.abs(head.z + dir.z * d) > halfW(head.x + dir.x * d, me.y + .5) - .3) d -= .12;
    lift = lerp(lift, Math.min(1.2, (d0 - d) * .5), k === 1 ? 1 : Math.min(1, k * .6));
    dist = d < dist ? lerp(dist, d, Math.min(1, k * 2.2)) : lerp(dist, d, k * .35); if (k === 1) dist = d; camera.position.copy(head).addScaledVector(dir, Math.max(.75, dist)); camera.position.y += lift; { // coming down a staircase: look over the edge of the floor above, not through it
      const c = camera.position; let up = 0; for (const f of R.floor) if (c.x > f.x[0] && c.x < f.x[1] && c.z > f.z[0] - .3 && c.z < f.z[1] + .3) { const h = f.y2 == null ? f.y : lerp(f.y, f.y2, (c.x - f.x[0]) / (f.x[1] - f.x[0])); if (h > me.y + .4 && h < head.y + 2.5) up = Math.max(up, h + (f.y2 == null ? 1.5 : 1) - c.y); } if (R.box) up = Math.min(up, R.box[3] - c.y); over = lerp(over, Math.max(0, up), k === 1 ? 1 : Math.min(1, k * .8)); c.y += over; }
    camera.lookAt(head.x, head.y + .12, head.z); avatar.visible = dist > .85 && !chatting; if (mark?.visible && camera.position.distanceTo(mark.position) < 2.9) mark.visible = false; }

  /* ---------- every frame ---------- */
  function size() {
    const w = Math.max(1, innerWidth), h = Math.max(1, innerHeight), tall = w < h;
    const budget = phone ? 850000 : 3200000;
    const nextRatio = Math.min(devicePixelRatio || 1, phone ? 1.4 : 2, Math.sqrt(budget / (w * h))) * quality;
    // setSize reallocates buffers. A new dialogue beat should not do that.
    if (Math.abs(nextRatio - ratio) > .001) { ratio = nextRatio; renderer.setPixelRatio(ratio); }
    if (w !== sizedW || h !== sizedH) { sizedW = w; sizedH = h; renderer.setSize(w, h, false); }
    const fov = W.mode === 'roam' && !vista ? (R?.box ? (tall ? 74 : 62) : tall ? 66 : 56) : W.mode === 'title' ? (tall ? 62 : 44) : tall ? 72 : 52;
    if (camera.aspect !== w / h || camera.fov !== fov) { camera.aspect = w / h; camera.fov = fov; camera.updateProjectionMatrix(); }
  }
  addEventListener('resize', size);
  W.step = dt => {
    clock += dt; if (!still) U.t.value += dt; if (!room) return; const drift = still ? 0 : 1, atSea = R.area === 'ship' || R.area === 'open' ? 1 : R.area === 'storm' ? 4 : 0;
    if (W.mode === 'roam' && me) vista ? resting(dt) : walk(dt);
    else if (W.mode === 'title') { const a = .75 + Math.sin(clock * .035) * .55 * drift, tall = camera.aspect < 1, r = tall ? 128 : 96; camera.position.set(8 + Math.cos(a) * r, 15 + Math.sin(clock * .11) * 2.2 * drift, Math.sin(a) * r); camera.lookAt(tall ? 4 : -22, tall ? 6 : 19, 0); }
    else { const k = Math.min(1, dt * 1.6); eye.lerp(eyeTo, k); aim.lerp(aimTo, k); const T = clock, push = Math.min(1, (T - born) / 40) * .35 * drift, f = shotDirection.subVectors(aim, eye).normalize(); camera.position.copy(eye).addScaledVector(f, push); camera.position.x += Math.sin(T * .31) * .09 * drift; camera.position.y += Math.sin(T * .43 + 1) * .05 * drift; camera.position.z += Math.sin(T * .27 + 2) * .09 * drift; if (R.storm) camera.position.y += Math.sin(T * 1.1) * .9 * drift; camera.lookAt(aim.x + Math.sin(T * .19) * .12 * drift, aim.y + Math.sin(T * .37) * .07 * drift, aim.z); }
    if (atSea && drift) camera.rotateZ(Math.sin(clock * .55) * .006 * atSea * (W.mode === 'roam' ? .5 : 1)); // the ship rolls a little
    if (drift) { if (groups.Globe?.visible) groups.Globe.rotation.y = clock * .22; for (const f of school) if (f.parent?.visible) swimTo(f, U.t.value); if (groups.Lab?.visible && orb) { orb.rotation.y = clock * .5; orb.rotation.x = Math.sin(clock * .3) * .3; orb.position.y = 2.1 + Math.sin(clock * .9) * .07; } const s = groups.Serpent; if (s?.visible) { s.position.y = s.userData.y + Math.sin(clock * .8) * .5; s.rotation.z = Math.sin(clock * .5) * .035; } lamps.forEach((l, i) => l.intensity = l.userData.base * (1 + Math.sin(clock * 2.3 + i * 2) * .035 + (R.fire && !i ? Math.sin(clock * 11) * .12 + Math.sin(clock * 17) * .08 : 0))); }
    if (rain.visible) { rain.position.set(camera.position.x, camera.position.y - 12 - (clock * 26 % 12), camera.position.z); U.flash.value = still ? 0 : .34 * Math.max(0, Math.sin(Math.min(1, (clock % 11) / 1.6) * Math.PI)) ** 2; /* one slow glow of lightning every 11 seconds, never a strobe */ }
    const mp = motes.geometry.attributes.position.array, ms = motes.userData.seed, inside = !!R.box || R.indoor, sz = inside ? 5 : 14; motes.visible = !R.storm; if (motes.visible) { motes.material.color.set(R.fire ? '#ffb870' : inside ? '#ffe9b8' : '#ffd0ee'); motes.material.size = inside ? .022 : .05; for (let i = 0; i < ms.length; i += 3) { const wrap = (v, c) => c + ((v % 1 + 1) % 1 - .5) * sz * 2, u = clock * .012; mp[i] = wrap(ms[i] + u * (.6 + ms[i + 1]) - camera.position.x / sz / 2, camera.position.x); mp[i + 1] = wrap(ms[i + 1] + u * .8 - camera.position.y / sz / 2, camera.position.y); mp[i + 2] = wrap(ms[i + 2] + Math.sin(clock * .2 + ms[i] * 9) * .01 - camera.position.z / sz / 2, camera.position.z); } motes.geometry.attributes.position.needsUpdate = true; }
    movePeople(dt); sky.position.copy(camera.position); W.camera = camera; W.scene = scene; if (!W.blind) renderer.render(scene, camera); if (W.mode === 'roam') hooks.frame?.(); if (queue.length) chip(phone ? 4 : 6);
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
