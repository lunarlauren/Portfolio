// The 3D cast you meet while walking about. Shapes and colours follow the 2D cut-outs in ../art.
// People with no 2D art yet are drawn as the same blue silhouette the conversations use.
import * as THREE from 'three';
import { kit, V } from './kit.js';
const INK = '#17102f', BLACK = '#1b1a26';
export const LOOKS = {
  Alex: { skin: '#f3c9a0', hair: '#33201d', cut: 'bob', eyes: '#4f8f4a', top: '#ffffff', sleeve: '#f3e8ff', dress: BLACK, legs: '#f3c9a0', boots: BLACK, tall: .97 },
  Jack: { skin: '#cf9566', hair: '#1a1722', cut: 'beanie', eyes: '#2a2030', top: '#ffffff', sleeve: '#ffffff', badge: 1, legs: BLACK, boots: '#0f0d18', tall: 1.05, broad: 1.1, stubble: 1 },
  Apollo: { skin: '#e84d62', hair: '#7fd49a', cut: 'waves', shades: 1, ears: 'long', top: BLACK, neck: 1, legs: BLACK, calf: '#c93a55', gloves: BLACK, boots: '#23202e', tall: 1.12 },
  Charlotte: { skin: '#8d5648', hair: '#ff6a9c', cut: 'long bob', eyes: '#2a1520', patch: 1, top: '#3a3f8f', gown: '#33377f', legs: '#8d5648', boots: BLACK, tall: 1.05, curvy: 1 },
  Yunoire: { skin: '#1f93e0', hair: '#8de6e8', cut: 'long', eyes: '#ffe45e', sclera: INK, ears: 'fin', top: BLACK, legs: '#2fa9a4', boots: BLACK, tall: 1.07 }
};
const NIGHT = '#1c2c6e', SHADE = { skin: NIGHT, hair: '#16235a', cut: 'plain', top: '#22357f', sleeve: '#22357f', legs: '#182760', boots: '#121c48', blank: 1, tall: 1.04 };
// Quiet background crew: [skin, hair, shirt, trousers, hair shape]
const CROWD = [['#e6b48c', '#5b2f22', '#3f6fd0', '#1e2550', 'bob'], ['#8a5a44', '#1a1722', '#c94fa8', '#23184f', 'plain'], ['#f0c8a4', '#e0a34a', '#16a4b4', '#2a2f5c', 'long bob'], ['#b97a56', '#2a1a22', '#ffb35a', '#31245f', 'plain'], ['#d89a72', '#7a2f4f', '#7a5cff', '#1b2050', 'long'], ['#70483a', '#120f1c', '#2fae8f', '#241c50', 'bob']];
export function person(name, mats, seed = 0) {
  let L = LOOKS[name]; if (!L && name === 'crew') { const [skin, hair, top, legs, cut] = CROWD[seed % CROWD.length]; L = { skin, hair, cut, top, sleeve: top, legs, boots: '#15122a', eyes: INK, tall: .98 + (seed * 7 % 5) * .025 }; } L ||= SHADE;
  const b = L.broad || 1, K = kit(), G = new THREE.Group(); G.name = name; const inkMat = mats.ink;
  const part = (n, x, y, z) => { const p = K.done(n, mats); p.position.set(x, y, z); for (const m of [...p.children]) if (m.name.endsWith('flat')) { const o = new THREE.Mesh(m.geometry, inkMat); o.name = 'ink'; p.add(o); } G.add(p); return p; };
  const tube = (c, r0, r1, y0, y1, x = 0, z = 0, sz = 1, seg = 10) => { const g = new THREE.CylinderGeometry(r1, r0, y1 - y0, seg); g.scale(1, 1, sz); g.translate(x, (y0 + y1) / 2, z); K.put(c, g, true); };
  // body, measured from the floor
  if (L.dress) { tube(L.dress, .235, .155, .64, 1.02, 0, 0, .95); tube(L.dress, .15, .165, 1.02, 1.2, 0, 0, .7); tube(L.top, .165, .15, 1.17, 1.38, 0, 0, .66); for (const s of [1, -1]) K.box(L.dress, .035, .2, .02, s * .085, 1.29, .105); }
  else if (L.gown) { tube(L.gown, .36, .17, .34, .98, 0, -.03, .85); tube('#4c2f6e', .4, .19, .3, .8, 0, -.07, .7); tube(L.top, .175, .185, .98, 1.26, 0, 0, .74); tube(L.skin, .165, .12, 1.26, 1.4, 0, 0, .6); K.quad(L.skin, V(.04, .36, .3), V(.2, .36, .26), V(.13, .86, .19), V(.09, .86, .19)); }
  else { tube(L.legs, .15 * b, .145 * b, .82, .98, 0, 0, .72); tube(L.top, .148 * b, .185 * b, .96, 1.26, 0, 0, .66); tube(L.top, .185 * b, .1 * b, 1.26, 1.42, 0, 0, .62); if (L.badge) { K.ball(INK, .055, 0, 1.2, .118, 1, 1.35, .25); for (const s of [1, -1]) K.ball('#ffffff', .013, s * .02, 1.2, .134, 1, 1.6, .4, 0); } if (name === 'Yunoire') tube(L.skin, .175, .1, 1.29, 1.425, 0, 0, .64); }
  const neck = L.neck ? L.top : L.skin; tube(neck, .055, .05, 1.38, 1.5);
  const body = part('body', 0, 0, 0);
  // head: a little larger than life so faces read from a distance
  const H = .16, y = .17; K.ball(L.skin, H, 0, y, 0, .9, 1.08, .92, 3, true); K.ball(L.skin, .07, 0, y - .13, .055, .95, .8, .9, 2, true);
  if (!L.blank) {
    if (L.shades) for (const s of [1, -1]) { const g = new THREE.CylinderGeometry(.048, .048, .02, 14); g.rotateX(Math.PI / 2); g.translate(s * .058, y + .01, .142); K.put(INK, g); K.box('#ffffff', .012, .05, .006, s * .058, y + .012, .154, 0, 0, -.7); }
    else for (const s of [1, -1]) { if (L.patch && s < 0) { K.ball(INK, .05, s * .062, y + .012, .128, 1, 1, .4, 1); continue; } K.ball(L.sclera || '#ffffff', .03, s * .06, y + .008, .128, 1.05, 1.1, .45, 1); K.ball(L.eyes, .017, s * .06, y + .006, .142, 1, 1.2, .4, 1); K.ball(INK, .009, s * .06, y + .006, .149, 1, 1.3, .4, 0); K.box(INK, .062, .011, .012, s * .062, y + .052, .136, 0, 0, s * (name === 'Jack' || name === 'Yunoire' ? .22 : .08)); }
    K.box(L.patch ? INK : '#7a3038', .04, .009, .01, 0, y - .083, .137); K.ball(L.skin, .017, 0, y - .035, .15, .8, 1.1, 1, 1);
    if (L.stubble) K.ball('#a8744f', .068, 0, y - .128, .062, 1, .72, .9, 2, true); if (L.shades) K.box(INK, .05, .008, .01, 0, y + .012, .15);
  }
  if (L.ears === 'long') for (const s of [1, -1]) K.tris(L.skin, [s * .12, y + .03, .02, s * .13, y - .06, 0, s * .29, y + .14, -.05, s * .12, y + .03, -.03, s * .13, y - .06, 0, s * .29, y + .14, -.05]);
  else if (L.ears === 'fin') for (const s of [1, -1]) for (const [a, c] of [[.05, .24], [-.03, .21], [-.09, .17]]) K.tris(L.skin, [s * .12, y + .04, .01, s * .13, y - .07, 0, s * c, y + a + .02, -.06]);
  else for (const s of [1, -1]) K.ball(L.skin, .03, s * .142, y - .01, 0, .5, 1, .8, 1);
  const cap = (r, z = -.018, low = 1.75, tilt = -.42) => { const g = new THREE.SphereGeometry(r, 14, 8, 0, 6.2832, 0, low); g.rotateX(tilt); g.scale(.96, 1.1, 1); g.translate(0, y + .012, z); K.put(L.hair, g, true); };
  const lock = (x, yy, z, len, w, rx = 0, rz = 0, flat = .5) => { const g = new THREE.ConeGeometry(w, len, 5); g.rotateX(Math.PI); g.translate(0, -len / 2, 0); g.scale(1, 1, flat); g.rotateX(rx); g.rotateZ(rz); g.translate(x, yy, z); K.put(L.hair, g); };
  const fringe = (n, len, side = 0) => { for (let i = 0; i < n; i++) { const a = (i / (n - 1) - .5) * 2; lock(a * .12 + side, y + .145 - Math.abs(a) * .02, .115 - Math.abs(a) * .045, len * (1 - .25 * Math.abs(a - side * 4)), .05, -.16, a * .32); } };
  const round = (n, r, yy, len, w, from, to, flare = .25) => { for (let i = 0; i < n; i++) { const a = from + (to - from) * i / (n - 1); lock(Math.sin(a) * r, y + yy, Math.cos(a) * r, len * (.88 + (i * 5 % 4) * .08), w, flare * Math.cos(a), -flare * Math.sin(a), .8); } };
  if (L.cut === 'beanie') { cap(.172, -.012, 1.5, -.3); round(7, .14, .04, .13, .045, 1.7, 4.6, -.3); fringe(3, .1); lock(.14, y + .1, .06, .16, .05, 0, .9); const g = new THREE.SphereGeometry(.182, 14, 8, 0, 6.2832, 0, 1.35); g.rotateX(-.25); g.scale(1, 1.16, 1); g.translate(0, y + .045, -.012); K.put('#a3284e', g, true); const t = new THREE.TorusGeometry(.172, .032, 6, 16); t.rotateX(Math.PI / 2 - .25); t.translate(0, y + .09, -.004); K.put('#8a1f42', t, true); }
  else if (L.cut === 'bob') { cap(.178); fringe(5, .13); round(9, .15, .06, .26, .065, 1.15, 5.13, -.22); }
  else if (L.cut === 'long bob') { cap(.18); fringe(4, .16, -.03); round(9, .155, .07, .36, .07, 1.05, 5.23, -.12); }
  else if (L.cut === 'waves') { cap(.18); fringe(4, .09, .03); for (let i = 0; i < 9; i++) { const a = 1.1 + i * .51; for (let k = 0; k < 3; k++) K.ball(L.hair, .062 - k * .006, Math.sin(a) * (.155 + k * .018), y + .04 - k * .075, Math.cos(a) * (.15 + k * .012), 1, 1.1, 1, 1); } }
  else if (L.cut === 'long') { cap(.18); fringe(4, .12, .04); round(9, .15, .08, name === 'Yunoire' ? .98 : .5, .095, 1.35, 4.93, -.1); if (name === 'Yunoire') round(5, .19, 0, .82, .08, 2.1, 4.18, -.2); }
  else { cap(.175, -.012, 1.55, -.36); round(7, .14, .05, .13, .05, 1.6, 4.7, -.1); }
  const head = part('head', 0, 1.46, 0);
  const limb = (s, leg) => {
    if (leg) { const c = L.legs, r = (L.gown || L.dress ? .062 : .078) * b; tube(c, r * .8, r * 1.1, -.45, .02); tube(L.calf || c, .045, r * .82, -.7, -.43); if (L.gown) { K.box(L.boots, .07, .035, .2, 0, -.845, .04, 0, .16); K.beam(L.boots, V(0, -.8, -.05), V(0, -.87, -.05), .012, 4); tube(L.skin, .035, .045, -.84, -.68); } else { tube(L.boots, .062, .08, -.86, -.56); K.ball(L.boots, .075, 0, -.83, .05, .85, .5, 1.6, 2, true); } }
    else { if (L.sleeve) tube(L.sleeve, name === 'Alex' ? .085 : .07, .058, -.24, .03, s * .012); else tube(L.top === BLACK && !L.gown ? L.skin : L.skin, .042, .052, -.25, .02); tube(L.skin, .034, .042, -.46, -.2, s * .018); tube(L.gloves || L.skin, .03, .036, -.52, -.42, s * .022); K.ball(L.gloves || L.skin, .042, s * .024, -.55, .005, .8, 1.15, .8, 1, true); }
  };
  const legs = [1, -1].map(s => { limb(s, true); return part('leg', s * .085 * b, .87, 0); }), arms = [1, -1].map(s => { limb(s, false); const a = part('arm', s * (L.curvy ? .2 : .195 * b), 1.36, 0); a.rotation.z = s * .1; return a; });
  G.scale.setScalar(L.tall);
  let ph = seed * 2.1, sp = 0;
  // pose for this moment: speed in metres a second, 0 to stand; sit true for a chair
  G.userData.pose = (dt, speed, t, sit) => {
    sp += (speed - sp) * Math.min(1, dt * 10); ph += dt * (3.2 + sp * 1.75); const m = Math.min(1, sp / 1.6), sw = Math.sin(ph) * Math.min(.85, .25 + sp * .13) * m, idle = Math.sin(t * 1.7 + seed * 2) * (1 - m);
    legs[0].rotation.x = sit ? -1.5 : -sw; legs[1].rotation.x = sit ? -1.5 : sw; arms[0].rotation.x = sit ? -.9 : sw * .9 + idle * .03; arms[1].rotation.x = sit ? -.9 : -sw * .9 - idle * .03;
    arms[0].rotation.z = .1 + idle * .02 + m * .06; arms[1].rotation.z = -.1 - idle * .02 - m * .06; const up = Math.abs(Math.cos(ph)) * .045 * m, br = idle * .006;
    body.position.y = up + br; head.position.y = 1.46 + up + br * 1.6; arms[0].position.y = arms[1].position.y = 1.36 + up + br; body.rotation.x = m * Math.min(.16, sp * .025); head.position.z = body.rotation.x * 1.3; arms[0].position.z = arms[1].position.z = body.rotation.x * 1.2;
    head.rotation.y = Math.sin(t * .6 + seed) * .16 * (1 - m); head.rotation.z = Math.sin(t * .43 + seed * 3) * .03;
  };
  return G;
}
