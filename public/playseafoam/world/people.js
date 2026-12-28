// The 3D cast you meet while walking about, built from Alex's turnaround sheet and the 2D cut-outs in ../art:
// long angular limbs, pointed chins and noses, big eyes with heavy lashes, hair in tapered locks, ink outlines.
// Change a colour or a choice in LOOKS. People with no 2D art yet are drawn as the same blue silhouette the conversations use.
import * as THREE from 'three';
import { kit, V } from './kit.js';
const INK = '#17102f', BLACK = '#1b1a26', WHITE = '#ffffff';
// build: slim, curvy or broad. outfit for Alex: 'dress' (as in the conversations) or 'sheet' (as on the turnaround: camisole and bloomers)
export const LOOKS = {
  Alex: { build: 'slim', skin: '#f9cdb0', hair: '#3d2c27', cut: 'flick', eyes: '#14704f', brow: -.2, outfit: 'dress', tall: 1 },
  Jack: { build: 'broad', skin: '#cf9566', hair: '#1a1722', cut: 'beanie', eyes: '#4a5a8a', lids: 1, brow: -.12, outfit: 'tee', stubble: '#a8744f', tall: 1.07 },
  Apollo: { build: 'broad', skin: '#e84d62', hair: '#7fd49a', cut: 'waves', shades: 1, ears: 'long', smile: 1, brow: -.1, outfit: 'vest', calf: '#d8455c', tall: 1.13 },
  Charlotte: { build: 'curvy', skin: '#8d5648', hair: '#ff6a9c', cut: 'long bob', eyes: '#2a1520', patch: 1, lips: '#1b0f18', outfit: 'gown', tall: 1.06 },
  Yunoire: { build: 'slim', skin: '#1f93e0', hair: '#9beeee', cut: 'sea', eyes: '#ffe45e', sclera: INK, slit: 1, ears: 'fin', smile: 1, brow: -.22, outfit: 'offshoulder', tall: 1.09 }
};
const NIGHT = '#1c2c6e', SHADE = { build: 'slim', skin: NIGHT, hair: '#16235a', cut: 'bob', outfit: 'plain', top: '#22357f', legs: '#182760', boots: '#121c48', blank: 1, tall: 1.05 };
// Quiet background crew: [skin, hair, shirt, trousers, hair shape, build]
const CROWD = [['#e6b48c', '#5b2f22', '#3f6fd0', '#1e2550', 'flick', 'slim'], ['#8a5a44', '#1a1722', '#c94fa8', '#23184f', 'crop', 'broad'], ['#f0c8a4', '#e0a34a', '#16a4b4', '#2a2f5c', 'long bob', 'slim'], ['#b97a56', '#2a1a22', '#ffb35a', '#31245f', 'crop', 'broad'], ['#d89a72', '#7a2f4f', '#7a5cff', '#1b2050', 'long bob', 'curvy'], ['#70483a', '#120f1c', '#2fae8f', '#241c50', 'flick', 'slim']];
const BUILD = { slim: { sh: .14, bust: .112, bz: .028, waist: .083, hip: .132, limb: .88, neck: .027 }, curvy: { sh: .165, bust: .162, bz: .05, waist: .118, hip: .196, limb: 1.12, neck: .032 }, broad: { sh: .178, bust: .146, bz: .008, waist: .108, hip: .12, limb: .96, neck: .038 } };
const mix = (a, b, t) => a + (b - a) * t;

export function person(name, mats, seed = 0) {
  let L = LOOKS[name]; if (!L && name === 'crew') { const [skin, hair, top, legs, cut, build] = CROWD[seed % CROWD.length]; L = { build, skin, hair, cut, top, legs, outfit: 'plain', boots: '#15122a', eyes: ['#3a5a4a', '#4a3020', '#2f4a7a'][seed % 3], tall: 1 + (seed * 7 % 5) * .022 }; } L ||= SHADE;
  const B = BUILD[L.build], K = kit(), G = new THREE.Group(); G.name = name; const inkMat = mats.ink;
  const part = (n, x, y, z, into = G) => { const p = K.done(n, mats); p.position.set(x, y, z); for (const m of [...p.children]) if (m.name.endsWith('flat')) { const o = new THREE.Mesh(m.geometry, inkMat); o.name = 'ink'; p.add(o); } into.add(p); return p; };
  // a limb or a garment: rings from top to bottom or bottom to top, each [height, half width, half depth, sideways, forward]. arc leaves a slit open.
  const loft = (c, rows, seg = 12, arc = null, ends = true) => { const o = [], n = seg, ring = ([y, rx, rz = rx, cx = 0, cz = 0]) => Array.from({ length: n + 1 }, (_, i) => { const a = arc ? mix(arc[0], arc[1], i / n) : i / n * Math.PI * 2; return V(cx + Math.sin(a) * rx, y, cz + Math.cos(a) * rz); }), R = rows.map(ring), up = rows[1][0] > rows[0][0], t = (a, b, d) => { const q = up ? [a, b, d] : [a, d, b]; for (const p of q) o.push(p.x, p.y, p.z); };
    for (let j = 1; j < R.length; j++) for (let i = 0; i < n; i++) { t(R[j - 1][i], R[j - 1][i + 1], R[j][i + 1]); t(R[j - 1][i], R[j][i + 1], R[j][i]); }
    if (ends && !arc) for (const [r, e] of [[0, 0], [R.length - 1, 1]]) { const w = rows[r], c0 = V(w[3] || 0, w[0], w[4] || 0); for (let i = 0; i < n; i++) e ? t(c0, R[r][i], R[r][i + 1]) : t(c0, R[r][i + 1], R[r][i]); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(o, 3)); K.put(c, g, true); };
  // a lock of hair (or a pointed ear): follows the points, widest near the root, ending in a tip
  const lock = (c, pts, w, th = .4, root = .75, from = V(0, .07, -.01)) => { const curve = new THREE.CatmullRomCurve3(pts.map(p => V(...p))), N = 7, o = [], R = []; for (let i = 0; i <= N; i++) { const t = i / N, p = curve.getPoint(t), d = curve.getTangent(t), out = p.clone().sub(from).normalize(), s = d.clone().cross(out).normalize(), u = s.clone().cross(d).normalize(), k = w * (t < .35 ? mix(root, 1, t / .35) : Math.sqrt(Math.max(0, 1 - ((t - .35) / .65) ** 2.2))); R.push([p.clone().addScaledVector(s, k), p.clone().addScaledVector(u, k * th), p.clone().addScaledVector(s, -k), p.clone().addScaledVector(u, -k * th)]); }
    for (let i = 1; i <= N; i++) for (let j = 0; j < 4; j++) { const l = (j + 1) % 4; for (const q of [R[i - 1][j], R[i - 1][l], R[i][l], R[i - 1][j], R[i][l], R[i][j]]) o.push(q.x, q.y, q.z); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(o, 3)); K.put(c, g, true); };

  /* ---------- body, measured from the floor ---------- */
  const PROF = [[.76, B.hip * .88, .74, 0], [.86, B.hip, .76, -.004], [.95, B.hip * .88, .75, -.002], [1.04, B.waist, .8, 0], [1.12, mix(B.waist, B.bust, .6), .78, .004], [1.2, B.bust, .74, .008, B.bz], [1.265, mix(B.bust, B.sh, .7), .62, 0], [1.3, B.sh * .84, .5, -.004], [1.328, B.sh * .5, .52, -.004], [1.352, B.neck * 1.2, 1, -.002]];
  const at = (y, out = 0) => { let i = 1; while (i < PROF.length - 1 && PROF[i][0] < y) i++; const a = PROF[i - 1], b = PROF[i], t = Math.min(1, Math.max(0, (y - a[0]) / (b[0] - a[0]))), rx = mix(a[1], b[1], t), bz = mix(a[4] || 0, b[4] || 0, t); return [y, rx + out, rx * mix(a[2], b[2], t) + bz * .5 + out, 0, mix(a[3], b[3], t) + bz * .5]; };
  const wear = (c, y0, y1, out = 0) => { const ys = [y0, ...PROF.map(p => p[0]).filter(y => y > y0 + .01 && y < y1 - .01), y1]; loft(c, ys.map(y => at(y, typeof out === 'function' ? out(y) : out)), 16); };
  const strap = (c, x, r = .009, top = 1.332) => { const f = at(1.215, .006), z = f[2] + f[4]; K.path(c, [V(x * .95, 1.2, z * .93), V(x, 1.28, at(1.28)[2] * .95 + .006), V(x, top, .012), V(x * .95, 1.27, -at(1.27)[2] - .004)], r, 5); };
  const scallop = (c, y, out, n, h, dir = -1) => { const f = at(y, out); for (let i = 0; i < n; i++) { const a = (i + .5) / n * Math.PI * 2, x = Math.sin(a) * f[1], z = f[4] + Math.cos(a) * f[2]; K.ball(c, h, x, y, z, 1.15, .95, .6, 1, true); } };
  loft(L.skin, [[1.31, B.neck * 1.35, B.neck * 1.3, 0, -.004], [1.35, B.neck * 1.05, B.neck * 1.05, 0, 0], [1.4, B.neck * .96, B.neck, 0, .006], [1.46, B.neck * .98, B.neck * 1.05, 0, .012]], 10);
  if (L.outfit === 'dress') {
    wear(WHITE, 1.02, 1.349, .008); const s = (y, a, b) => [y, a, b, 0, .002];
    loft(BLACK, [s(.61, .168, .168), s(.7, .176, .166), s(.84, .162, .142), s(.95, .134, .112), s(1.04, .1, .086), [1.12, .112, .094, 0, .008], [1.19, .12, .107, 0, .018], [1.215, .112, .1, 0, .02]], 16);
    for (const s2 of [1, -1]) { strap(BLACK, s2 * .072, .012); const f = at(1.21, .012); const g = new THREE.TorusGeometry(.014, .004, 5, 10); g.translate(s2 * .068, 1.222, f[2] + f[4] - .012); K.put('#cfd6ee', g, true); }
  } else if (L.outfit === 'sheet') {
    wear(L.skin, .84, 1.349); wear(WHITE, 1.1, 1.235, .006); scallop(WHITE, 1.102, .004, 16, .012); { const f = at(1.235, .004); for (let i = 0; i < 9; i++) { const a = (i / 8 - .5) * 1.9; K.ball(WHITE, .013, Math.sin(a) * f[1], 1.232 - Math.max(0, .03 - Math.abs(a) * .05), f[4] + Math.cos(a) * f[2] - .004, 1.1, 1, .6, 1, true); } } for (const s of [1, -1]) strap(WHITE, s * .082, .006);
    loft('#333338', [[.76, .16, .125], [.86, .182, .14], [.94, .155, .12], [1.0, .115, .095], [1.035, .106, .09]], 16); scallop('#333338', 1.035, .012, 15, .012);
  } else if (L.outfit === 'tee') {
    wear(BLACK, .78, .98); loft(WHITE, [[.9, .152, .108], [.96, .156, .112], [1.1, .166, .118], [1.2, .176, .12, 0, .004], [1.27, .188, .106], [1.315, .168, .08], [1.34, .075, .062]], 14);
    const f = [.12, 0]; K.tris(L.skin, [-.034, 1.345, .064, .034, 1.345, .064, .006, 1.275, .1215]); // torn neckline
    const pick = (c, r, x, y, z, sx, sy) => { const o = [], P = Array.from({ length: 14 }, (_, i) => { const a = i / 14 * Math.PI * 2, e = Math.sin(a) < 0 ? 1 - .45 * Math.abs(Math.sin(a)) : 1; return V(x + Math.cos(a) * r * sx * e, y + Math.sin(a) * r * sy, z - Math.abs(Math.cos(a)) * .006); }); P.forEach((p, i) => { const q = P[(i + 1) % 14]; o.push(x, y, z, p.x, p.y, p.z, q.x, q.y, q.z); }); K.tris(c, o); };
    pick(INK, .05, 0, 1.165, .1275, .8, 1.05); for (const s of [1, -1]) pick(WHITE, .011, s * .015, 1.178, .1295, .8, 1.5);
  } else if (L.outfit === 'vest') { // sleeveless turtleneck, a sliver of waist, knee breeches
    wear(L.skin, .94, 1.08); wear(BLACK, 1.03, 1.349, .005); loft(BLACK, [[1.33, .06, .052], [1.355, .043, .043], [1.415, .041, .043, 0, .006]], 12); loft('#201726', [[.77, .142, .11], [.86, .146, .112], [.95, .135, .102], [1.0, .124, .098]], 14); loft(INK, [[.985, .128, .101], [1.008, .127, .1]], 14);
  } else if (L.outfit === 'gown') {
    wear(L.skin, .8, 1.349); wear('#2d3480', .98, 1.232, .007);
    const slit = [.95, .95 + Math.PI * 2 - .95], rows = (k, d) => [[.87, .205 * k, .168 * k, 0, -.002], [.78, .225 * k, .19 * k, 0, -d * .02], [.55, .3 * k, .26 * k, 0, -d * .06], [.3, .37 * k, .34 * k, 0, -d * .11], [.1, .43 * k, .42 * k, 0, -d * .16]];
    loft('#2d3480', rows(1, 1), 18, slit, false); loft('#4c2f6e', rows(.955, 1), 18, slit, false); loft('#2d3480', [[1.06, .128, .104], [1.0, .15, .122], [.94, .186, .15], [.86, .208, .17, 0, -.002]], 16);
    { const g = new THREE.TorusGeometry(.045, .004, 5, 14); g.rotateX(Math.PI / 2 - .2); g.translate(0, 1.39, .008); K.put(INK, g, true); K.path(INK, [V(.02, 1.38, .046), V(.034, 1.3, .082), V(.004, 1.262, .112), V(-.03, 1.305, .08), V(-.02, 1.385, .046)], .0025, 4); }
  } else if (L.outfit === 'offshoulder') { wear(L.skin, 1.2, 1.349); wear(BLACK, 1, 1.25, y => y > 1.2 ? .012 : .006); wear('#2fa9a4', .77, 1.02, .006); loft('#27918d', [[.995, .118, .096], [1.025, .112, .092]], 14); }
  else { wear(L.top, .93, 1.349, .012); wear(L.legs, .78, .95, .002); loft(INK, [[.925, B.hip * .97, B.hip * .74], [.948, B.hip * .94, B.hip * .72]], 14); }
  const body = part('body', 0, 0, 0);

  /* ---------- head: a pointed chin, and features laid on the curve of the face ---------- */
  const FACE = [[-.045, .009, .008, .068], [-.034, .024, .024, .056], [-.008, .046, .05, .034], [.024, .062, .072, .016], [.055, .07, .083, .006], [.095, .073, .089, 0], [.135, .066, .082, -.003], [.168, .044, .056, -.006], [.184, .006, .008, -.008]].map(([y, a, b, z]) => [y, a, b, 0, z]);
  const surf = (x, y) => { let i = 1; while (i < FACE.length - 1 && FACE[i][0] < y) i++; const a = FACE[i - 1], b = FACE[i], t = Math.min(1, Math.max(0, (y - a[0]) / (b[0] - a[0]))), rx = mix(a[1], b[1], t), rz = mix(a[2], b[2], t); return mix(a[4], b[4], t) + rz * Math.sqrt(Math.max(.02, 1 - (x / rx) ** 2)); };
  loft(L.skin, FACE, 18);
  const deck = (c, pts, lift) => { const o = [], cx = pts.reduce((a, p) => a + p[0], 0) / pts.length, cy = pts.reduce((a, p) => a + p[1], 0) / pts.length, P = p => [p[0], p[1], surf(p[0], p[1]) + lift]; let area = 0; pts.forEach((p, i) => { const q = pts[(i + 1) % pts.length]; area += p[0] * q[1] - q[0] * p[1]; }); pts.forEach((p, i) => { const q = pts[(i + 1) % pts.length]; o.push(...P([cx, cy]), ...(area > 0 ? [...P(p), ...P(q)] : [...P(q), ...P(p)])); }); K.tris(c, o); };
  const oval = (x, y, a, b, n = 12) => Array.from({ length: n }, (_, i) => [x + Math.cos(i / n * 6.2832) * a, y + Math.sin(i / n * 6.2832) * b]);
  if (!L.blank) {
    K.tris(L.skin, [[0, .052, .0], [-.0125, .012, 0], [0, .014, .027], [0, .052, 0], [0, .014, .027], [.0125, .012, 0], [-.0125, .012, 0], [.0125, .012, 0], [0, .014, .027]].flatMap(([x, y, z]) => [x, y, surf(x, y) + z - .001])); // nose
    for (const s of [1, -1]) { const ex = s * .0345, ey = .053, z = L.lids || L.slit ? 1 : 1.12, m = pts => pts.map(([x, y]) => [ex + s * x * z, ey + y * z]);
      if (L.shades) { const z = surf(s * .034, ey) + .012, g = new THREE.CylinderGeometry(.033, .033, .008, 18); g.rotateX(Math.PI / 2); g.rotateY(s * .22); g.translate(s * .036, ey, z); K.put('#0d0b18', g); K.box(WHITE, .011, .044, .003, s * .036 - .004, ey + .002, z + .0065, s * .22, 0, -.75); K.beam(INK, V(s * .066, ey + .006, z - .008), V(s * .076, ey + .01, 0), .003, 4); }
      else if (L.patch && s < 0) { deck(INK, oval(ex, ey - .002, .025, .025, 12), .008); K.beam(INK, V(ex - .02, ey + .012, surf(ex, ey) + .002), V(-.072, .09, -.01), .003, 4); K.beam(INK, V(ex + .018, ey + .016, surf(-.015, ey + .02) + .006), V(.05, .125, .05), .003, 4); }
      else { const open = L.lids ? .72 : 1; deck(L.sclera || WHITE, m([[-.0165, -.004], [-.01, .009 * open], [.002, .0165 * open], [.013, .013 * open], [.019, .004], [.013, -.011], [.001, -.0155], [-.011, -.012]]), .0016);
        if (L.slit) { deck(L.eyes, m([[.0, .013], [.005, 0], [.001, -.013], [-.004, 0]]), .0032); }
        else { deck(L.eyes, oval(ex - s * .001, ey - .001, .0094, .0162 * (L.lids ? .82 : 1)), .003); deck('#08111a', oval(ex - s * .0035, ey, .0054, .0124 * (L.lids ? .8 : 1), 10), .0042); deck(WHITE, oval(ex + s * .0035 - .001, ey + .0065 * open, .0024, .0032, 7), .0054); }
        deck(INK, m([[-.018, -.004], [-.0105, .012 * open], [.002, .021 * open], [.014, .018 * open], [.0275, .0125], [.0195, .0045], [.0125, .0125 * open], [.002, .0155 * open], [-.0095, .0085 * open]]), .0048); if (L.lids) deck('#8f5f45', m([[-.012, -.0135], [.002, -.018], [.015, -.0125], [.002, -.0215]]), .002); }
      if (!(L.patch && s < 0)) { const t = L.brow ?? -.05, by = L.shades ? .042 : .029; deck(L.shades ? '#4f9a6c' : L.cut === 'sea' ? INK : L.hair, m([[-.017, by + .004 + t * .02], [.004, by + .0075 - t * .012], [.024, by - .001 - t * .02], [.004, by + .001 - t * .012], [-.016, by - .0035 + t * .02]]), .003); }
      if (L.ears === 'long') lock(L.skin, [[s * .06, .045, .0], [s * .1, .08, -.012], [s * .135, .125, -.03], [s * .15, .18, -.045]], .024, .35, .7, V(0, .05, .2));
      else if (L.ears === 'fin') { lock(L.skin, [[s * .058, .06, 0], [s * .11, .06, -.02], [s * .175, .035, -.045]], .022, .3, .8, V(0, .05, .2)); lock(L.skin, [[s * .058, .035, 0], [s * .1, .015, -.02], [s * .135, -.03, -.035]], .015, .3, .8, V(0, .05, .2)); }
      else { K.ball(L.skin, .021, s * .073, .042, -.004, .5, 1.25, .85, 1, true); } }
    if (L.shades) K.beam(INK, V(-.012, .06, surf(0, .06) + .016), V(.012, .06, surf(0, .06) + .016), .003, 4);
    if (L.lips) deck(L.lips, [[-.015, -.0165], [-.006, -.0125], [0, -.0142], [.006, -.0125], [.015, -.0165], [.006, -.0235], [-.006, -.0235]], .0022);
    else { const f = L.smile ? 1 : -1; deck(INK, [[-.014, -.016 + f * .0032], [-.005, -.0165 - f * .001], [.005, -.0165 - f * .001], [.014, -.016 + f * .0032], [.005, -.0188 - f * .001], [-.005, -.0188 - f * .001]], .002); }
    if (L.stubble) for (let i = 0; i < 26; i++) { const a = (i / 25 - .5) * 2, y = -.03 + Math.abs(a) * .035 + (i % 3) * .005, x = a * mix(.014, .05, Math.min(1, (y + .035) / .045)); deck('#7a5138', [[x - .0009, y], [x + .0009, y], [x + .0007, y - .0055], [x - .0007, y - .0055]], .0014); }
  } else for (const s of [1, -1]) K.ball(L.skin, .021, s * .073, .042, -.004, .5, 1.25, .85, 1, true);

  /* ---------- hair ---------- */
  const H = L.hair, cap = (c, a, b, d, tilt, low, y = .085, z = -.012) => { const g = new THREE.SphereGeometry(1, 18, 10, 0, 6.2832, 0, low); g.rotateX(tilt); g.scale(a, b, d); g.translate(0, y, z); K.put(c, g, true); };
  const around = (n, from, to, f) => { for (let i = 0; i < n; i++) { const a = mix(from, to, i / (n - 1)); f(a, i, Math.sin(a), Math.cos(a), Math.abs(((a + Math.PI) % (Math.PI * 2)) - Math.PI) < 1.6); } };
  const bangs = list => { for (const [w, ...p] of list) lock(H, p, w, .35, .6); };
  if (L.cut === 'flick') { // Alex: full at the sides, kicked out at the ends, a swept fringe and a tuft on top
    cap(H, .094, .118, .108, -.5, 1.72); around(11, 1.0, 5.28, (a, i, x, z) => { const k = [1, .9, 1.06, .95][i % 4] * (z < -.3 ? .86 : 1); lock(H, [[x * .05, .17, z * .055 - .01], [x * .126, .115, z * .118 - .012], [x * .146 * k, .035, z * .132 - .016], [x * .124, -.026, z * .112 - .016], [x * .15 * k, -.056, z * .136 - .016], [x * .2 * k, -.044 - (i % 3) * .01, z * .18 - .016]], .046, .55, .8); });
    bangs([[.03, [.03, .19, .03], [-.02, .172, .085], [-.052, .125, .098], [-.066, .078, .078]], [.026, [.03, .19, .03], [.004, .165, .095], [-.018, .12, .108], [-.03, .088, .103]], [.03, [.02, .19, .02], [.058, .165, .072], [.08, .115, .07], [.088, .045, .046]], [.022, [.03, .19, .03], [.036, .165, .088], [.048, .13, .095], [.062, .1, .086]]]);
    for (const [x, l] of [[-.03, .05], [.0, .036], [.04, .042]]) lock(H, [[x, .185, -.01], [x * 1.4 - .012, .185 + l * .7, -.004], [x * 1.8 - .034, .19 + l, .008]], .016, .5, 1);
  } else if (L.cut === 'beanie') {
    cap(H, .086, .108, .1, -.35, 1.6); around(8, 1.75, 4.55, (a, i, x, z) => lock(H, [[x * .07, .1, z * .085], [x * .084, .05, z * .1], [x * .08, .005 - (i % 2) * .014, z * .104]], .026, .4, 1));
    for (const [w, ...p] of [[.026, [-.02, .125, .07], [.03, .115, .1], [.085, .1, .09], [.13, .105, .06]], [.024, [-.03, .12, .075], [.02, .095, .102], [.075, .07, .08], [.118, .062, .05]], [.02, [-.04, .12, .075], [-.055, .085, .085], [-.075, .04, .055]], [.018, [.07, .09, .03], [.086, .05, .03], [.088, .008, .022]]]) lock(H, p, w, .4, .8);
    loft('#a3204a', [[.1, .098, .112, 0, -.008], [.15, .1, .112, 0, -.012], [.2, .084, .094, 0, -.018], [.232, .05, .056, 0, -.024], [.246, .012, .012, 0, -.026]], 16); loft('#84183c', [[.088, .1, .115, 0, -.006], [.098, .107, .122, 0, -.006], [.128, .107, .122, 0, -.008], [.137, .1, .114, 0, -.008]], 16); for (let i = 0; i < 16; i++) { const a = i / 16 * 6.2832; K.beam('#6d1230', V(Math.sin(a) * .1085, .1, Math.cos(a) * .1235 - .006), V(Math.sin(a) * .1085, .126, Math.cos(a) * .1235 - .008), .0028, 4); }
  } else if (L.cut === 'waves') { // Apollo: soft waves to the jaw
    cap(H, .096, .12, .11, -.45, 1.7); around(12, 1.05, 5.23, (a, i, x, z) => { const w = i % 2 ? 1 : -1; lock(H, [[x * .05, .18, z * .055 - .01], [x * .122, .13, z * .118 - .012], [x * .112, .075, z * .11 - .012], [x * (.142 + .01 * w), .03, z * .13 - .012], [x * .118, -.018, z * .108 - .012], [x * .15, -.05 - (i % 3) * .012, z * .13]], .04, .55, .8); });
    bangs([[.032, [.02, .195, .03], [-.035, .18, .08], [-.075, .135, .08], [-.09, .09, .055]], [.03, [.02, .195, .03], [.05, .185, .078], [.085, .14, .076], [.092, .085, .05]], [.022, [.02, .195, .04], [-.004, .175, .096], [-.03, .14, .1], [-.05, .118, .094]]]);
  } else if (L.cut === 'long bob') { // Charlotte: heavy, to the shoulder, with a fringe swept down over the patch
    cap(H, .098, .122, .112, -.42, 1.75); around(11, .98, 5.3, (a, i, x, z) => lock(H, [[x * .05, .18, z * .055 - .01], [x * .118, .12, z * .115 - .012], [x * .13, .03, z * .125 - .014], [x * .135, -.06, z * .125 - .012], [x * (.122 + (i % 2) * .02), -.115 - (i % 3) * .02, z * .11 - .006]], .044, .5, .8));
    bangs([[.036, [.045, .19, .02], [.0, .182, .088], [-.045, .135, .102], [-.082, .055, .07]], [.03, [.045, .19, .02], [.018, .175, .096], [-.012, .125, .11], [-.028, .082, .104]], [.028, [.04, .19, .02], [.066, .165, .07], [.086, .1, .06], [.09, .02, .042]]]);
    if (name === 'Charlotte') { K.beam(INK, V(.07, .14, .03), V(.16, .06, .02), .003, 4); K.beam(INK, V(.075, .15, .02), V(.175, .1, 0), .003, 4); for (const q of [-1, 1]) lock(INK, [[.092, .13, .03], [.108, .145 + q * .022, .036], [.092, .132 + q * .034, .036]], .012, .3, 1); }
  } else if (L.cut === 'sea') { // Yunoire: down past her hips, spreading as if under water
    cap(H, .096, .122, .112, -.46, 1.74); around(11, 1.25, 5.03, (a, i, x, z) => { const s = 1 + (i % 3) * .1, len = .7 + (i * 5 % 4) * .06; lock(H, [[x * .05, .18, z * .055 - .01], [x * .12, .1, z * .12 - .014], [x * .15, -.06, z * .14 - .02], [x * .25 * s, -.3, z * .19 - .05], [x * .33 * s, -.5, z * .22 - .07], [x * .27 * s, -len, z * .2 - .05]], .085, .3, .5); });
    for (const s of [1, -1]) lock(H, [[s * .03, .185, .03], [s * .085, .12, .06], [s * .1, 0, .05], [s * .17, -.16, .06], [s * .13, -.36, .1]], .026, .4, .8); bangs([[.034, [.03, .19, .03], [-.03, .175, .086], [-.07, .125, .088], [-.09, .05, .05]], [.026, [.03, .19, .03], [.056, .168, .078], [.082, .11, .066], [.09, .04, .04]]]);
  } else if (L.cut === 'crop') { cap(H, .09, .114, .104, -.42, 1.62); around(9, 1.5, 4.78, (a, i, x, z) => lock(H, [[x * .07, .12, z * .085 - .006], [x * .088, .06, z * .102 - .008], [x * .082, .006 + (i % 2) * .012, z * .1 - .008]], .028, .4, 1)); bangs([[.026, [.03, .19, .02], [-.01, .19, .08], [-.05, .155, .1], [-.068, .125, .086]], [.026, [.02, .19, .02], [.04, .188, .076], [.066, .15, .084], [.08, .11, .064]], [.022, [.02, .192, .03], [.012, .185, .092], [.0, .15, .11], [-.012, .13, .108]]]); }
  else { cap(H, .096, .12, .11, -.4, 1.8); around(10, 1.1, 5.18, (a, i, x, z) => lock(H, [[x * .05, .17, z * .055 - .01], [x * .112, .1, z * .11 - .012], [x * .118, .02, z * .114 - .012], [x * .1, -.045 - (i % 2) * .015, z * .1 - .012]], .04, .5, .8)); }
  const head = part('head', 0, 1.425, 0); head.scale.setScalar(1.14);

  /* ---------- arms and legs, each in two pieces so elbows and knees bend ---------- */
  const f = B.limb, side = (leg, s) => leg ? s * (.066 + (B.hip - .132) * .5 + .006) : s * (B.sh * .9 + .004), dark = L.outfit === 'vest' ? '#201726' : BLACK, trousers = L.legs || (L.outfit === 'tee' ? BLACK : L.outfit === 'offshoulder' ? '#2fa9a4' : null);
  const foot = (c, heel) => { if (heel) { loft(c, [[-.452, .012, .014, 0, .128], [-.44, .026, .038, 0, .098], [-.424, .03, .05, 0, .062], [-.4, .026, .03, 0, .02], [-.375, .024, .026, 0, -.02]], 10); K.beam(c, V(0, -.385, -.034), V(0, -.452, -.04), .006, 5, .011); return; }
    const o = [], R = [[-.058, .03, -.352, .05], [-.03, .04, -.33, .05], [.03, .042, -.352, .05], [.09, .042, -.396, .03], [.15, .032, -.418, .02], [.2, .012, -.436, .008]].map(([z, w, top]) => [[-w, -.452, z], [-w * .92, top - .02, z], [-w * .4, top, z], [w * .4, top, z], [w * .92, top - .02, z], [w, -.452, z]]); for (let i = 1; i < R.length; i++) for (let j = 0; j < 6; j++) { const l = (j + 1) % 6, q = [R[i - 1][j], R[i][j], R[i][l], R[i - 1][j], R[i][l], R[i - 1][l]]; o.push(...q.flat()); } for (const [r, d] of [[R[0], 1], [R[R.length - 1], 0]]) for (let j = 1; j < 5; j++) o.push(...(d ? [r[0], r[j], r[j + 1]] : [r[0], r[j + 1], r[j]]).flat()); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(o, 3)); K.put(c, g, true); };
  const legs = [1, -1].map(s => { const c = trousers || L.skin, e = trousers ? .006 : 0, out = s * .01;
    if (L.outfit !== 'vest') loft(c, [[.06, .04 * f, .05 * f, -s * .012], [.02, .07 * f + e, .08 * f + e, -s * .004], [-.06, .08 * f + e, .088 * f + e, out * .5], [-.18, .068 * f + e, .074 * f + e, out * .6, .004], [-.3, .052 * f + e, .056 * f + e, out * .3, .006], [-.37, .046 * f + e, .05 * f + e, 0, .008], [-.4, .044 * f + e, .046 * f + e, 0, .004]], 12);
    if (L.outfit === 'sheet') { loft('#333338', [[.05, .09, .1], [-.04, .108, .116], [-.1, .112, .118], [-.14, .09, .096]], 14); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.2832; K.ball('#333338', .014, Math.sin(a) * .09, -.148, Math.cos(a) * .096, 1.1, 1, .7, 1, true); } }
    if (L.outfit === 'vest') { loft(dark, [[.06, .05, .06, -s * .01], [.01, .076, .086], [-.1, .082, .092], [-.26, .08, .086], [-.34, .088, .09], [-.385, .056, .06]], 14); }
    const T = part('leg', side(true, s), .84, 0), k = L.calf || c;
    loft(k, [[.02, .044 * f + e, .046 * f + e, 0, .004], [-.02, .043 * f + e, .05 * f + e, 0, .006], [-.07, .046 * f + e, .052 * f + e, out * .6, -.004], [-.13, .05 * f + e, .056 * f + e, out, -.012], [-.2, .04 * f + e, .043 * f + e, out * .5, -.008], [-.29, .027 * f + e, .029 * f + e, 0, -.002], [-.37, .024 * f, .027 * f, 0, 0]], 12);
    if (L.outfit === 'gown' || L.outfit === 'offshoulder') { if (L.outfit === 'offshoulder') { loft('#27918d', [[-.25, .042, .044], [-.29, .044, .046]], 12); loft(L.skin, [[-.28, .026, .028], [-.38, .023, .026]], 10); } else loft(INK, [[-.345, .034, .037], [-.358, .034, .037]], 10); foot(INK, true); loft(L.skin, [[-.36, .024, .026, 0, .004], [-.395, .026, .034, 0, .03], [-.42, .024, .034, 0, .06]], 10); }
    else { const bc = L.boots || BLACK; loft(bc, [[-.225, .058 * Math.sqrt(f), .062 * Math.sqrt(f)], [-.27, .05 * Math.sqrt(f), .054 * Math.sqrt(f)], [-.34, .04, .046], [-.4, .04, .05]], 10); foot(bc); }
    const S = part('shin', 0, -.39, 0, T); T.userData.low = S; return T; });
  const arms = [1, -1].map(s => { const sleeve = L.outfit === 'dress' || L.outfit === 'tee' ? WHITE : L.outfit === 'plain' ? L.top : null, long = L.outfit === 'offshoulder' ? BLACK : null, g = Math.sqrt(f), wide = B === BUILD.broad ? 1.12 : 1;
    loft(L.skin, [[.04, .014, .02, -s * .02], [.024, .028 * g * wide, .036 * g, -s * .01], [-.002, .037 * g * wide, .042 * g], [-.05, .038 * g * wide, .042 * g], [-.15, .031 * g * wide, .033 * g], [-.235, .027 * g, .028 * g]], 10);
    if (long) loft(long, [[-.012, .043 * g, .048 * g], [-.05, .043 * g, .047 * g], [-.15, .036 * g, .038 * g], [-.24, .031 * g, .032 * g]], 10);
    if (sleeve) loft(sleeve, L.outfit === 'dress' ? [[.046, .016, .026, -s * .03], [.028, .044, .052, -s * .012], [0, .064, .066, s * .004], [-.06, .07, .072, s * .012], [-.15, .078, .078, s * .02], [-.185, .062, .064, s * .016]] : L.outfit === 'tee' ? [[.048, .02, .03, -s * .026], [.028, .046, .054, -s * .01], [-.01, .06, .062], [-.1, .066, .066, s * .006], [-.18, .068, .066, s * .01]] : [[.048, .018, .026, -s * .02], [.026, .042, .05, -s * .008], [-.01, .053, .056], [-.09, .054, .056], [-.16, .053, .055]], 12);
    const A = part('arm', side(false, s), 1.274, 0);
    loft(long || L.skin, [[.012, .027 * g, .028 * g], [-.05, .031 * g, .032 * g, s * .003], [-.12, .027 * g, .026 * g, s * .003], [-.205, .018 * g, .016 * g]], 10); if (long) loft(long, [[-.16, .03, .03], [-.205, .034, .032]], 10);
    const gl = L.outfit === 'vest' ? BLACK : null, pc = gl || L.skin; if (gl) loft(gl, [[-.165, .029, .028], [-.215, .024, .022]], 10);
    loft(pc, [[-.2, .017, .014], [-.225, .024, .014, 0, .002], [-.262, .027, .0135, 0, .004], [-.28, .024, .012, 0, .005]], 10); for (let i = 0; i < 4; i++) { const x = (i - 1.5) * .0125, l = [.05, .058, .056, .044][i]; loft(L.skin, [[-.272, .0068, .0075, x, .005], [-.272 - l * .55, .006, .0068, x * 1.12, .009], [-.272 - l, .0022, .003, x * 1.16, .004]], 6); } loft(pc, [[-.222, .009, .009, 0, .012], [-.25, .0085, .009, 0, .028], [-.282, .003, .004, 0, .034]], 7);
    const F = part('fore', 0, -.228, 0, A); F.rotation.y = -s * .35; A.userData.low = F; A.rotation.z = s * .12; return A; });
  G.scale.setScalar(L.tall);

  let ph = seed * 2.1, sp = 0;
  // pose for this moment: speed in metres a second, 0 to stand; sit true for a chair
  G.userData.pose = (dt, speed, t, sit) => {
    sp += (speed - sp) * Math.min(1, dt * 10); ph += dt * (3.2 + sp * 1.75); const m = Math.min(1, sp / 1.6), run = Math.min(1, Math.max(0, sp - 3) / 2), size = Math.min(.8, .28 + sp * .11) * m, idle = Math.sin(t * 1.7 + seed * 2) * (1 - m);
    legs.forEach((l, i) => { const s = i ? 1 : -1, q = ph + (i ? 0 : Math.PI); l.rotation.x = sit ? -1.5 : -Math.sin(q) * size - run * .12; l.userData.low.rotation.x = sit ? 1.45 : m * (.12 + Math.max(0, Math.cos(q + .35)) * (.75 + run * .7)); l.rotation.z = sit ? 0 : -s * -.0; });
    arms.forEach((a, i) => { const s = i ? -1 : 1, q = ph + (i ? Math.PI : 0); a.rotation.x = sit ? -.65 : Math.sin(q + Math.PI) * -size * .85 + idle * .03; a.userData.low.rotation.x = sit ? -.7 : -.16 - m * .25 - run * 1.05; a.rotation.z = s * (.12 + idle * .015 + m * .04); });
    const up = Math.abs(Math.cos(ph)) * .04 * m, br = idle * .005, lean = m * Math.min(.17, sp * .026);
    body.position.y = up + br * .5; body.rotation.x = lean; head.position.y = 1.425 + up + br; head.position.z = lean * 1.34; for (const a of arms) { a.position.y = 1.274 + up + br; a.position.z = lean * 1.2; } for (const l of legs) l.position.y = .84 + up;
    head.rotation.y = Math.sin(t * .6 + seed) * .16 * (1 - m); head.rotation.z = Math.sin(t * .43 + seed * 3) * .03;
  };
  G.userData.pose(0, 0, 0);
  return G;
}
