// The Sunset, built from code. 1 unit = 1 metre. Bow points to +x, up is +y, waterline is y = 0.
// Change a colour in PAINT, or a size below, and the whole ship follows.
import * as THREE from 'three';
import { mergeGeometries, mergeVertices } from './BufferGeometryUtils.js';
import { dress, piece, sheetOf, UNPAINTED } from './paint.js';

export const PAINT = {
  hullA: '#5a2f96', hullB: '#6a3aa8', hullLow: '#2a1160', trim: '#a04dbf', pink: '#ff9fe3', gold: '#ffd98a',
  deckA: '#6b4a9e', deckB: '#5f4092', castleA: '#7a3fae', castleB: '#6d36a0', house: '#efd9f7', houseDark: '#8f4fb8', rope: '#23134f', line: '#ffe0b0', mast: '#43207c',
  boat: '#ffe9f2', shelf: '#33227a', shelfBack: '#130c38', libWall: '#2c2472', libFloor: '#3a2c80', libFloorB: '#332674', window: '#6a4fd0', ladder: '#e88bc0',
  dinWall: '#1c5f7d', dinDark: '#123f5c', dinTrim: '#2b8b95', dinFloorA: '#17506d', dinFloorB: '#134560', cloth: '#e9fbff', cushion: '#c94fa8', wood: '#5b3fa8', cabin: '#2a3a8c', bunk: '#8a6fe0',
  rug: '#8f2f7a', book1: '#8a5cff', book2: '#3a5bd0', book3: '#16b4c4', book4: '#c94fa8', book5: '#5b3fa8', book6: '#4560c8', book7: '#e88bc0', book8: '#2b7f96', butter: '#fff6a8',
  apWall: '#6e1742', apDark: '#430c2c', apTrim: '#a3264a', apFloorA: '#4d1034', apFloorB: '#440d2d', apCloth: '#8a1d46', apAccent: '#e0486a', apLight: '#ffb3a3', // Apollo's quarters
  chWall: '#53338a', chDark: '#37205f', chTrim: '#8c3f97', chFloorA: '#44296f', chFloorB: '#3d2465', chAccent: '#ff6ad5', chLight: '#ffc0ee', // Charlotte's quarters
  coral1: '#ff7a9c', coral2: '#ffa24d', coral3: '#c77dff', weed: '#1fbf8f', rock: '#3d4a86', kitWall: '#2f7f96', kitDark: '#1d5468', kitTile: '#cfe6ee', kitTileB: '#6fb6c6', kitTop: '#f0d3b4', copper: '#e8895a', iron: '#262b57', brick: '#c25f6b', brickB: '#a94c60', bread: '#e6a35c', tomato: '#ff5a5f', sack: '#d9b98a', steel: '#dfe9ff', sand: '#ffd9a0', leaf: '#2fae8f', night: '#0c0a2e'
};
// These glow by themselves
export const GLOW = { lamp: '#ffdf9a', port: '#ffd98a', flame: '#fff6c9' };
export const SAIL = ['#8a4fd0', '#ff6fae', '#ff9f7a', '#ffe08a']; // top to foot

const KEEL = -4.5, MAIN = 7, QUARTER = 16, POOP = 19.6, APOLLO = 11.7, FOC = 10;
const V = (x, y, z) => new THREE.Vector3(x, y, z), lerp = (a, b, t) => a + (b - a) * t, clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const dice = s => () => (s = (s * 16807) % 2147483647) / 2147483647;

/* ---- hull shape ---- */
const Xs = y => y > 2 ? -43 - .22 * (y - 2) : -43 + (2 - y) * .9;           // stern line
const Xb = y => y < 8 ? 45 - .1 * (8 - y) ** 1.7 : 45 + .5 * (y - 8);        // bow line
export function halfW(x, y) {
  const u = clamp((x - Xs(y)) / (Xb(y) - Xs(y)), 0, 1);
  const prof = u < .45 ? .8 + .2 * Math.sin(u / .45 * Math.PI / 2) : u < .55 ? 1 : 1 - ((u - .55) / .45) ** 2.6;
  const e = u < .3 ? ((.3 - u) / .3) ** 1.5 * .9 : u > .6 ? ((u - .6) / .4) ** 1.3 * .55 : 0;
  const v = clamp((y - KEEL) / (6 - KEEL), 0, 1), tumble = y > 6 && u < .6 ? 1 - .012 * (y - 6) : 1;
  return Math.max(.06, 9 * prof * v ** (.3 + e) * tumble);
}

// Where a fish is at time t (seconds): slow loops round the tank, nose first
export function swimTo(fish, t) {
  const w = fish.userData.swim, a = w.phase + t * w.speed, d = Math.sign(w.speed);
  fish.position.set(w.x + Math.cos(a) * w.rx, w.y + Math.sin(a * 2 + w.phase) * .14, w.z + Math.sin(a) * w.rz);
  fish.rotation.y = Math.atan2(-Math.sin(a) * w.rx * d, Math.cos(a) * w.rz * d) + Math.sin(t * 7 + w.phase) * .12;
}

export const CARDS = ['jack', 'yunoire', 'alex', 'apollo', 'charlotte']; // Charlotte's spread, left to right from Alex's chair

// cards: textures by name, for example { alex: texture }
export function buildShip({ cards = {}, painted = {} } = {}) {
  // as('Desk') names whatever is built next, so it gets its own box on the painting sheet. 'view' lays it out as flat views, for floors and walls
  let label = 'Everything else', mode = 'net'; const as = (l, m = 'net') => { label = l; mode = m; }, named = (l, f, m) => (...a) => { const k = [label, mode]; as(l, m); const o = f(...a); [label, mode] = k; return o; }, coats = {};
  const bins = {};
  const put = (part, mat, g) => {
    g = g.index ? g.toNonIndexed() : g; g.deleteAttribute('uv'); g.computeVertexNormals();
    if (!UNPAINTED.has(mat)) { const sheet = sheetOf(part); if (globalThis.UVLOG) globalThis.UVLOG.push({ sheet, label, ...piece(mat, mode, g) }); if (painted[sheet]) { (((coats[sheet] ||= {})[label]) ||= []).push([mat, piece(mat, mode, g), g, part]); return; } }
    ((bins[part] ||= {})[mat] ||= []).push(g);
  };
  const tris = (part, mat, a) => { if (!a.length) return; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); put(part, mat, g); };
  const quad = (o, a, b, c, d) => { for (const p of [a, b, c, a, c, d]) o.push(p.x, p.y, p.z); };
  const quads = (part, mat, list) => { const o = []; list.forEach(q => quad(o, ...q)); tris(part, mat, o); };
  const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler();
  // Boxes with their edges shaved off, a little for furniture and a lot for upholstery. Very thin or very long things stay plain.
  const SOFTLY = new Set(['cushion', 'apAccent', 'chAccent', 'apLight', 'chLight']);
  const shaved = (w, h, d, b) => { const X = w / 2, Y = h / 2, Z = d / 2, x = X - b, y = Y - b, z = Z - b, o = [], S = [1, -1];
    const f = (...p) => { const [A, B, C] = p, n = V(...B).sub(V(...A)).cross(V(...C).sub(V(...A))), m = p.reduce((q, r) => q.add(V(...r)), V(0, 0, 0)); if (n.dot(m) < 0) p.reverse(); for (let i = 2; i < p.length; i++) o.push(...p[0], ...p[i - 1], ...p[i]); };
    for (const i of S) { f([i * X, y, z], [i * X, y, -z], [i * X, -y, -z], [i * X, -y, z]); f([x, i * Y, z], [x, i * Y, -z], [-x, i * Y, -z], [-x, i * Y, z]); f([x, y, i * Z], [x, -y, i * Z], [-x, -y, i * Z], [-x, y, i * Z]);
      for (const j of S) { f([i * X, j * y, z], [i * X, j * y, -z], [i * x, j * Y, -z], [i * x, j * Y, z]); f([i * X, y, j * z], [i * X, -y, j * z], [i * x, -y, j * Z], [i * x, y, j * Z]); f([x, i * Y, j * z], [-x, i * Y, j * z], [-x, i * y, j * Z], [x, i * y, j * Z]); for (const k of S) f([i * X, j * y, k * z], [i * x, j * Y, k * z], [i * x, j * y, k * Z]); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(o, 3)); return g; };
  const box = (part, mat, w, h, d, x, y, z, ry = 0, rx = 0, rz = 0, base) => { const lo = Math.min(w, h, d), hi = Math.max(w, h, d), soft = SOFTLY.has(mat) && lo >= .08, g = lo >= .09 && hi < 6 ? shaved(w, h, d, soft ? Math.min(.085, lo * .36) : Math.min(.028, lo * .16)) : new THREE.BoxGeometry(w, h, d); g.applyMatrix4(M.compose(V(x, y, z), Q.setFromEuler(E.set(rx, ry, rz)), V(1, 1, 1))); if (base) g.applyMatrix4(base); put(part, mat, g); };
  // A pillow: plump in the middle, pinched at the corners. Lies flat, w by d, h thick.
  const pillow = (part, mat, w, h, d, x, y, z, ry = 0, rx = 0, rz = 0, base) => { const N = 5, o = [], P = (i, j, s) => { const u = i / N * 2 - 1, v = j / N * 2 - 1, e = Math.max(Math.abs(u), Math.abs(v)), pull = 1 - .1 * (1 - u * u) * (Math.abs(v) ** 3), pull2 = 1 - .1 * (1 - v * v) * (Math.abs(u) ** 3); return V(u * w / 2 * pull2, s * h / 2 * Math.sqrt(Math.max(0, (1 - u ** 4) * (1 - v ** 4))) * (1 - .12 * e), v * d / 2 * pull); };
    for (const s of [1, -1]) for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) { const q = [P(i, j, s), P(i, j + 1, s), P(i + 1, j + 1, s), P(i + 1, j, s)]; if (s < 0) q.reverse(); if ((i + j) % 2) q.push(q.shift()); quad(o, ...q); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(o, 3)); g.applyMatrix4(M.compose(V(x, y, z), Q.setFromEuler(E.set(rx, ry, rz)), V(1, 1, 1))); if (base) g.applyMatrix4(base); put(part, mat, g); };
  const cyl = (part, mat, r0, r1, h, x, y, z, seg = 8, base) => { const g = new THREE.CylinderGeometry(r0, r1, h, seg); g.translate(x, y, z); if (base) g.applyMatrix4(base); put(part, mat, g); };
  const ball = (part, mat, r, x, y, z, sy = 1, d = 1) => { const g = new THREE.IcosahedronGeometry(r, d); g.scale(1, sy, 1); g.translate(x, y, z); put(part, mat, g); };
  const beam = (part, mat, a, b, r, seg = 5, r2 = r) => { const d = b.clone().sub(a), g = new THREE.CylinderGeometry(r2, r, d.length(), seg); g.applyQuaternion(Q.setFromUnitVectors(V(0, 1, 0), d.normalize())); g.translate((a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2); put(part, mat, g); };
  const path = (part, mat, pts, r, seg) => { for (let i = 1; i < pts.length; i++) beam(part, mat, pts[i - 1], pts[i], r, seg); };
  const edges = (a, b, step, extra) => { const base = [...new Set([a, b, ...extra.filter(e => e > a && e < b)])].sort((p, q) => p - q), o = [a]; for (let i = 1; i < base.length; i++) { const n = Math.ceil((base[i] - base[i - 1]) / step - .001); for (let k = 1; k <= n; k++) o.push(lerp(base[i - 1], base[i], k / n)); } return o; };
  const side = (x, y, s, inset = 0) => V(x, y, s * Math.max(.02, halfW(x, y) - inset));

  // A strip of hull skin on both sides. x0 'S' follows the stern line, x1 'B' follows the bow line.
  function skin(part, mat, { x0, x1, y0, y1, wins = [], inset = 0, step = 1.6, stepY = .8 }) {
    const top = typeof y1 === 'function' ? y1 : null, a = x0 === 'S' ? -41.6 : x0, b = x1 === 'B' ? 41 : x1;
    const xs = edges(a, b, step, wins.flatMap(w => [w.x0, w.x1])); if (x0 === 'S') xs.unshift('S'); if (x1 === 'B') xs.push('m1', 'm2', 'B');
    const ys = top ? [0, .5, 1] : edges(y0, y1, stepY, wins.flatMap(w => [w.y0, w.y1])), out = {};
    const X = (x, y) => x === 'S' ? Xs(y) + inset : x === 'B' ? Xb(y) - inset : x === 'm1' ? lerp(41, Xb(y), .4) : x === 'm2' ? lerp(41, Xb(y), .75) : x;
    const P = (x, t, s) => { const y = top ? lerp(y0, top(X(x, y0)), t) : t; return side(X(x, y), y, s, inset); };
    for (let j = 1; j < ys.length; j++) for (let i = 1; i < xs.length; i++) {
      const cx = (X(xs[i - 1], 8) + X(xs[i], 8)) / 2, cy = (ys[j - 1] + ys[j]) / 2;
      if (wins.some(w => cx > w.x0 && cx < w.x1 && cy > w.y0 && cy < w.y1)) continue;
      const m = typeof mat === 'function' ? mat(j, cy) : mat, o = out[m] ||= [];
      for (const s of [1, -1]) { const q = [P(xs[i - 1], ys[j - 1], s), P(xs[i], ys[j - 1], s), P(xs[i], ys[j], s), P(xs[i - 1], ys[j], s)]; quad(o, ...(s > 0 ? q : q.reverse())); }
    }
    for (const m in out) tris(part, m, out[m]);
  }
  // Framed glass for each opening made by skin()
  function glaze(part, wins, inset, frame = 'gold') {
    for (const w of wins) for (const s of [1, -1]) {
      const c = [[w.x0, w.y0], [w.x1, w.y0], [w.x1, w.y1], [w.x0, w.y1]], o = c.map(([x, y]) => side(x, y, s, -.04)), n = c.map(([x, y]) => side(x, y, s, inset + .04)), mid = c.map(([x, y]) => side(x, y, s, inset / 2));
      for (let i = 0; i < 4; i++) { const k = (i + 1) % 4; beam(part, frame, o[i], o[k], .11, 4); beam(part, frame, n[i], n[k], .09, 4); quads(part, 'trim', [[o[i], o[k], n[k], n[i]]]); }
      quads(part, 'glass', [mid]);
      const xm = (w.x0 + w.x1) / 2, ym = lerp(w.y0, w.y1, .62);
      beam(part, frame, side(xm, w.y0, s, inset / 2), side(xm, w.y1, s, inset / 2), .05, 4); beam(part, frame, side(w.x0, ym, s, inset / 2), side(w.x1, ym, s, inset / 2), .05, 4);
      box(part, frame, w.x1 - w.x0 + .5, .16, .3, xm, w.y0 - .1, side(xm, w.y0, s, -.06).z);
    }
  }
  // Planked floor that follows the hull
  function floor(part, mats, x0, x1, y, { inset = 0, holes = [], max = 99, plank = .9 } = {}) {
    const xs = edges(x0 === 'S' ? Xs(y) + inset : x0, x1 === 'B' ? Xb(y) - .1 : x1, 1.6, holes.flatMap(h => [h.x0, h.x1])), out = [[], []];
    const zs = edges(-9, 9, plank, holes.flatMap(h => [h.z0, h.z1]));
    for (let i = 1; i < xs.length; i++) { const a = xs[i - 1], b = xs[i], wa = Math.min(max, halfW(a, y) - inset), wb = Math.min(max, halfW(b, y) - inset);
      for (let j = 1; j < zs.length; j++) { const p = zs[j - 1], q = zs[j], cx = (a + b) / 2, cz = (p + q) / 2;
        if (p >= Math.max(wa, wb) || q <= -Math.max(wa, wb) || holes.some(h => cx > h.x0 && cx < h.x1 && cz > h.z0 && cz < h.z1)) continue;
        quad(out[Math.floor(cz / plank) & 1], V(a, y, clamp(q, -wa, wa)), V(b, y, clamp(q, -wb, wb)), V(b, y, clamp(p, -wb, wb)), V(a, y, clamp(p, -wa, wa))); } }
    tris(part, mats[0], out[0]); tris(part, mats[1], out[1]);
  }
  // Wall across the ship at x
  function wall(part, mat, x, y0, y1, { inset = 0, holes = [], max = 99, face = 1 } = {}) {
    const ys = edges(y0, y1, 1, holes.flatMap(h => [h.y0, h.y1])), zs = edges(-5, 5, 2, holes.flatMap(h => [h.z0, h.z1])), o = [];
    const X = y => typeof x === 'function' ? x(y) : x, W = y => Math.min(max, halfW(X(y), y) - inset);
    for (let j = 1; j < ys.length; j++) { const a = ys[j - 1], b = ys[j], z = [null, ...zs, null];
      for (let i = 1; i < z.length; i++) { const L = y => i === 1 ? -W(y) : clamp(z[i - 1], -W(y), W(y)), R = y => i === z.length - 1 ? W(y) : clamp(z[i], -W(y), W(y)), cy = (a + b) / 2, cz = (L(cy) + R(cy)) / 2;
        if (holes.some(h => cz > h.z0 && cz < h.z1 && cy > h.y0 && cy < h.y1)) continue;
        const q = [V(X(a), a, R(a)), V(X(a), a, L(a)), V(X(b), b, L(b)), V(X(b), b, R(b))]; quad(o, ...(face > 0 ? q : q.reverse())); } }
    tris(part, mat, o);
  }
  function rail(part, pts, { h = 1.05, gap = .85, top = 'pink', post = 'trim' } = {}) { const was = [label, mode]; as('Railings');
    for (let i = 1; i < pts.length; i++) { const a = pts[i - 1], b = pts[i], n = Math.max(1, Math.round(a.distanceTo(b) / gap)); beam(part, top, a.clone().setY(a.y + h), b.clone().setY(b.y + h), .1, 4);
      for (let k = i === 1 ? 0 : 1; k <= n; k++) { const p = a.clone().lerp(b, k / n); cyl(part, post, .05, .1, h, p.x, p.y + h / 2, p.z, 5); } }
    [label, mode] = was;
  }
  function stairs(part, x0, y0, x1, y1, z, w, mats = ['deckA', 'trim'], railed = true) {
    const n = Math.round((y1 - y0) / .3), dx = (x1 - x0) / n, dy = (y1 - y0) / n;
    for (let i = 0; i < n; i++) box(part, mats[0], Math.abs(dx) + .06, .14, w, x0 + dx * (i + .5), y0 + dy * (i + 1) - .07, z);
    for (const s of [-1, 1]) { const zz = z + s * (w / 2 + .06); quads(part, mats[1], [[V(x0, y0 - .02, zz), V(x1, y1 - .45, zz), V(x1, y1 + .06, zz), V(x0, y0 + .4, zz)]]); if (railed) rail(part, [V(x0, y0 + .2, zz), V(x1, y1, zz)], { gap: 1 }); }
  }
  // Apollo's aquarium, set through the wall between his two rooms. The fish are separate pieces so they can swim.
  const fishes = [];
  function aquarium(y) {
    const P = 'Aquarium', r = dice(31), x = -27, z = -4.25, L = 5.5, W = 1.7, b = y + .7, t = y + 3.35, m = (b + t) / 2;
    box(P, 'apDark', W + .16, .7, L + .16, x, y + .35, z); box(P, 'gold', W + .26, .1, L + .26, x, b, z); box(P, 'apTrim', W + .16, .34, L + .16, x, t + .17, z); box(P, 'gold', W + .26, .08, L + .26, x, t, z);
    for (const i of [-1, 1]) for (const k of [-1, 1]) box(P, 'gold', .12, t - b, .12, x + i * W / 2, m, z + k * L / 2);
    for (const i of [-1, 1]) for (const k of [-1, 0, 1]) box(P, 'apAccent', .04, .42, 1.4, x + i * (W / 2 + .09), y + .35, z + k * 1.8);
    box(P, 'tankWater', W - .04, t - b - .16, L - .04, x, m - .02, z); box(P, 'lamp', W * .5, .05, L - .4, x, t - .08, z);
    box(P, 'sand', W - .08, .22, L - .08, x, b + .14, z);
    as('Aquarium plants and rocks'); for (let i = 0; i < 9; i++) ball(P, 'rock', .16 + r() * .24, x + (r() - .5) * 1.1, b + .3, z + (r() - .5) * 4.8, .8, 0);
    for (let i = 0; i < 12; i++) { const px = x + (r() - .5) * 1.2, pz = z + (r() - .5) * 5, h = .7 + r() * 1.1; let q = V(px, b + .2, pz); for (let k = 1; k <= 4; k++) { const n = V(px + Math.sin(k * 1.6 + i) * .08, b + .2 + h * k / 4, pz + Math.cos(k * 1.4 + i) * .09); beam(P, 'weed', q, n, .055 * (1.3 - k * .22), 4, .055 * (1.1 - k * .24)); q = n; } }
    for (let i = 0; i < 9; i++) { const c = 'coral' + (1 + i % 3), px = x + (r() - .5), pz = z - 2.3 + i * .57, o = V(px, b + .2, pz); if (i % 3 === 2) { cyl(P, c, .3, .08, .4, px, b + .42, pz, 8); continue; } for (let k = 0; k < 5; k++) { const a = k * 1.257 + i, e = V(px + Math.cos(a) * .24, b + .55 + r() * .4, pz + Math.sin(a) * .24); beam(P, c, o, e, .06, 5, .04); ball(P, c, .06, e.x, e.y, e.z, 1, 0); } }
    for (let i = 0; i < 26; i++) { const c = i % 2 ? 2.2 : -1.6; ball(P, 'cloth', .02 + r() * .03, x + (r() - .5) * .2 + .3, b + .4 + r() * 2.1, z + c + (r() - .5) * .2, 1, 0); }
    const kinds = [['#ff9f5a', '#fff6e0', .3], ['#ffe45e', '#4d3bd1', .24], ['#ff6ad5', '#ffd0f0', .2], ['#7a5cff', '#7dfcff', .34]];
    for (let i = 0; i < 16; i++) { const [c1, c2, len] = kinds[i % 4], l = len * (.85 + r() * .4), h = l * (i % 4 === 1 ? .55 : .36), w = l * .16, pos = [], col = [], A = new THREE.Color(c1), B = new THREE.Color(c2), K = new THREE.Color('#0c0a2e'); // nose points to +z
      const tri = (c, ...v) => { for (const q of v) { pos.push(...q); col.push(c.r, c.g, c.b); } }, N = [0, 0, l], T = [0, h, .1 * l], U = [0, -h, .1 * l], E = [0, 0, -l * .75];
      for (const s of [1, -1]) { const S = [s * w, 0, .15 * l]; tri(A, N, T, S); tri(A, N, S, U); tri(B, T, E, S); tri(B, S, E, U); const e = .05 * l, ex = s * w * .62, ey = h * .22, ez = l * .55; tri(K, [ex, ey - e, ez - e], [ex, ey - e, ez + e], [ex, ey + e, ez]); }
      tri(A, E, [0, h * .95, -l * 1.25], [0, 0, -l * 1.02]); tri(A, E, [0, 0, -l * 1.02], [0, -h * .95, -l * 1.25]); tri(B, T, [0, h * 1.35, -l * .3], [0, h * .5, -l * .4]);
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals();
      const swim = { x, z, y: b + .75 + r() * 1.75, rx: .22 + r() * .3, rz: 1.2 + r() * .95, speed: (.18 + r() * .22) * (r() < .5 ? -1 : 1), phase: r() * 6.28 }; fishes.push([g, swim]); }
  }
  const hullPts = (x0, x1, y, s, inset) => edges(x0, x1, 2, []).map(x => side(x, y, s, inset));
  function sun(part, m4, r) { // half sun and rays, the ship's emblem, drawn facing +z then placed by m4
    const g = new THREE.CylinderGeometry(r * .52, r * .58, .28, 18, 1, false, -Math.PI / 2, Math.PI); g.rotateX(Math.PI / 2); g.rotateZ(Math.PI); g.applyMatrix4(m4);
    g.computeBoundingBox(); put(part, 'lampGold', g);
    for (let i = 0; i < 9; i++) { const a = i / 8 * Math.PI, l = i % 2 ? r * .8 : r, w = .1; const p = (rr, aa, z) => V(Math.cos(aa) * rr, Math.sin(aa) * rr, z).applyMatrix4(m4);
      const A = p(r * .64, a - w, 0), B = p(r * .64, a + w, 0), T = p(l * 1.15, a, 0), C = p(r * .68, a, .22); const o = []; for (const q of [A, T, C, T, B, C, A, C, B, A, B, T]) o.push(q.x, q.y, q.z); tris(part, 'gold', o); }
  }

  /* ================= HULL ================= */
  const KIT = [1, -1].flatMap(s => [[2.6, 4, 1, 3.4], [4.5, 6, 2.05, 3.2]].map(([a, b, y0, y1]) => ({ z0: Math.min(s * a, s * b), z1: Math.max(s * a, s * b), y0, y1 }))); // doors and serving hatches, dining hall to kitchen
  const DIN = { x0: -18, x1: 16 }, dinWin = [], libWin = [], chWin = [{ x0: -41.2, x1: -39.8, y0: 17, y1: 18.7 }, { x0: -38.2, x1: -36.8, y0: 17, y1: 18.7 }];
  for (let i = 0; i < 9; i++) dinWin.push({ x0: -16.8 + i * 3.7, x1: -14.6 + i * 3.7, y0: 2.6, y1: 5.6 });
  for (const x of [-38.5, -33, -27.5]) libWin.push({ x0: x - .8, x1: x + .8, y0: 8.7, y1: 10.8 }); // library, between the bookcases
  for (const x of [-38.5, -32, -23.6]) libWin.push({ x0: x - .8, x1: x + .8, y0: 12.5, y1: 15 }); // Apollo's, clear of the wall between his two rooms
  // two round portholes for every cabin, set evenly either side of the middle so no wall cuts through one
  const portWin = []; for (const [a, b] of [[-40, -18.3], [16.3, 38]]) for (let i = 0; i < 5; i++) for (const q of [-1.05, 1.05]) for (const [y, r] of [[5.1, .5], [2.5, .42]]) { const x = lerp(a, b, (i + .5) / 5) + q; if (x < 36 || y > 3) portWin.push({ x, y, r, x0: x - r, x1: x + r, y0: y - r, y1: y + r }); }
  as('Ship side', 'view'); { // underbody
    const out = { hullLow: [], hullA: [], pink: [] }, ys = [KEEL, -4, -3, -2, -1, -.1, .25, 1], N = 56, P = (i, y, s) => { const x = lerp(Xs(y), Xb(y), i / N); return side(x, y, s); };
    for (let j = 1; j < ys.length; j++) for (let i = 1; i <= N; i++) for (const s of [1, -1]) { const q = [P(i - 1, ys[j - 1], s), P(i, ys[j - 1], s), P(i, ys[j], s), P(i - 1, ys[j], s)]; quad(out[j < 6 ? 'hullLow' : j === 6 ? 'pink' : 'hullA'], ...(s > 0 ? q : q.reverse())); }
    for (const m in out) tris('Hull', m, out[m]);
    path('Hull', 'hullLow', edges(KEEL, 11.4, 1, []).map(y => V(Xb(y) + .05, y, 0)), .28, 6);
    beam('Hull', 'hullLow', V(Xs(KEEL) - .2, KEEL, 0), V(Xb(KEEL), KEEL, 0), .35, 4);
    quads('Hull', 'hullLow', [[V(Xs(-4), -4.4, 0), V(-42.6, -4.4, 0), V(-43.6, 1.6, 0), V(Xs(1.6), 1.6, 0)]].flatMap(q => [.18, -.18].map(z => q.map(p => p.clone().setZ(z)))));
  }
  const plank = (j, y) => Math.floor((y - 1) / .75) % 2 ? 'hullB' : 'hullA';
  skin('Hull', plank, { x0: 'S', x1: 'B', y0: 1, y1: 7, wins: [...dinWin, ...portWin] });
  for (const { x, y, r } of portWin) for (const s of [1, -1]) { as('Ship side', 'view'); // round off each square opening, then ring, pane and glazing bar
    const N = 16, at = (i, sq, o = 0) => { const a = (i + .5) / N * 6.2832, c = Math.cos(a), d = Math.sin(a), k = sq ? r / Math.max(Math.abs(c), Math.abs(d)) : r; return side(x + c * k, y + d * k, s, o); };
    for (let i = 0; i < N; i++) { quads('Hull', plank(0, y + r * Math.sin((i + 1) / N * 6.2832)), [[at(i, 0), at(i + 1, 0), at(i + 1, 1), at(i, 1)]]); if ((i + .5) / N % .25 < .24) continue; }
    for (const q of [1, -1]) for (const v of [1, -1]) tris('Hull', plank(0, y + v * r * .9), [side(x + q * r, y + v * r, s), side(x + q * r, y + v * r * .669, s), side(x + q * r * .669, y + v * r, s)].flatMap(p => p.toArray()));
    as('Porthole frames'); path('Hull', 'gold', Array.from({ length: N + 1 }, (_, i) => at(i, 0, .02)), .1, 5); const pane = []; for (let i = 0; i < N; i++) pane.push([side(x, y, s), at(i, 0), at(i + 1, 0)]); tris('Hull', 'glass', pane.flat().flatMap(p => p.toArray())); beam('Hull', 'gold', side(x, y - r, s), side(x, y + r, s), .035, 4); beam('Hull', 'gold', side(x - r, y, s), side(x + r, y, s), .035, 4);
    tris('PortGlow', 'port', pane.flat().map((p, i) => side(p.x, p.y, s, .03)).flatMap(p => p.toArray())); // lamplight, only shown from outside
  }
  as('Ship side', 'view');
  const waistTop = x => 8.2 + Math.max(0, (-14 - x) / 6) ** 2 * .9 + Math.max(0, (x - 23) / 6) ** 2 * 1.2;
  const GATE = 1.05; skin('Hull', () => 'castleA', { x0: -20, x1: 29, y0: 7, y1: waistTop, wins: [{ x0: -GATE, x1: GATE, y0: -1, y1: 9 }] });
  const focTop = x => 11.1 + Math.max(0, (x - 29) / 16) ** 2 * 1.5;
  skin('Hull', () => 'castleA', { x0: 29, x1: 'B', y0: 7, y1: focTop });
  skin('Hull', j => j % 2 ? 'castleA' : 'castleB', { x0: 'S', x1: -20, y0: 7, y1: 16, wins: libWin });
  const qTop = x => 17.1 + Math.max(0, (-28 - x) / 7) ** 2 * 1.2;
  skin('Hull', () => 'castleA', { x0: -35, x1: -20, y0: 16, y1: qTop });
  skin('Hull', j => j % 2 ? 'castleA' : 'castleB', { x0: 'S', x1: -35, y0: 16, y1: POOP, wins: chWin });
  as('Rails and trim'); for (const s of [1, -1]) {
    for (const [a, b] of [[-20, -GATE], [GATE, 29]]) path('Hull', 'pink', hullPts(a, b, 7, s, -.05).map(p => side(p.x, waistTop(p.x), s, -.02)), .15, 4);
    // the way aboard: a gate in each side, shut at sea. In port the gangway comes up to it (the Gate part is hidden there)
    for (const x of [-GATE, GATE]) { path('Hull', 'gold', [side(x, 7, s, .02), side(x, 8.45, s, .02)], .11, 5); const p = side(x, 8.6, s, .02); ball('Hull', 'lamp', .15, p.x, p.y, p.z); }
    for (const k of [-1, 1]) { const g = (x, y) => side(k * x, y, s, .06); quads('Gate', 'wood', [[g(.03, 7.08), g(1, 7.08), g(1, 8.05), g(.03, 8.05)]]); path('Gate', 'gold', [g(.03, 7.08), g(1, 7.08), g(1, 8.05), g(.03, 8.05), g(.03, 7.08)], .04, 4); beam('Gate', 'gold', g(.03, 7.08), g(1, 8.05), .03, 4); }
    path('Hull', 'pink', [...hullPts(29, 41, 7, s).map(p => p.x), 42.5, 44, 45.6].map(x => side(Math.min(x, Xb(focTop(x)) - .02), focTop(x), s, -.02)), .15, 4);
    path('Hull', 'pink', hullPts(-35, -20, 16, s).map(p => side(p.x, qTop(p.x), s, -.02)), .15, 4);
    path('Hull', 'gold', [side(29, waistTop(29), s), side(29, focTop(29), s)], .16, 5); path('Hull', 'gold', [side(-20, waistTop(-20), s), side(-20, qTop(-20), s)], .2, 5);
    for (const [y, m, r] of [[1, 'trim', .17], [6.3, 'trim', .2], [7, 'gold', .12]]) path('Hull', m, [V(Xs(y), y, s * halfW(Xs(y), y)), ...hullPts(-41, 41, y, s, -.04), side(lerp(41, Xb(y), .5), y, s, -.04), V(Xb(y), y, 0)], r, 4);
    for (const [y, m] of [[11.6, 'gold'], [16, 'pink'], [POOP, 'pink']]) path('Hull', m, [V(Xs(y), y, s * halfW(Xs(y), y)), ...hullPts(-44, y > 17 ? -35 : -20, y, s, -.04)], .15, 4);
    // lit portholes for the cabins
    const port = (x, y, r) => { const p = side(x, y, s), t = side(x + .1, y, s).sub(p), u = side(x, y + .1, s).sub(p), n = t.cross(u).multiplyScalar(s).normalize(); if (n.z * s < 0) n.negate();
      const q = new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), n), ring = new THREE.TorusGeometry(r, .11, 4, 12), disc = new THREE.CircleGeometry(r, 12), back = new THREE.CircleGeometry(r, 12);
      for (const [g, m, o] of [[ring, 'gold', .05], [disc, 'port', .06], [back, 'port', -.08]]) { g.applyQuaternion(q); g.translate(p.x + n.x * o, p.y + n.y * o, p.z + n.z * o); put('Hull', m, g); } };
    for (let x = 31; x < 41; x += 2.45) port(x, 8.6, .45);
  }
  as('Window frames'); glaze('Hull', dinWin, .35); glaze('Hull', libWin, .35); glaze('Hull', chWin, .35);

  /* ================= STERN ================= */
  const arch = (cx, y0, w, h) => { const r = w / 2, p = [[cx - r, y0]], n = 12; for (let i = 0; i <= n; i++) { const a = Math.PI - i / n * Math.PI; p.push([cx + r * Math.cos(a), y0 + h - r + r * Math.sin(a)]); } p.push([cx + r, y0]); return p; };
  const sternWin = [arch(0, 7.95, 4.4, 3.15), arch(-4.3, 8.1, 1.9, 2.7), arch(4.3, 8.1, 1.9, 2.7)], apWin = [arch(0, 12.6, 4.4, 2.9), arch(-4.3, 12.7, 1.9, 2.5), arch(4.3, 12.7, 1.9, 2.5)], capWin = [arch(-3.6, 17, 1.7, 2), arch(3.6, 17, 1.7, 2)], lowWin = [-4.6, -2.3, 0, 2.3, 4.6].map(z => arch(z, 3.6, 1.3, 2));
  const stern = (mat, y0, y1, holes, off, inset = 0, part = 'Hull') => { const sh = new THREE.Shape(), ys = edges(y0, y1, 1, []); ys.forEach((y, i) => sh[i ? 'lineTo' : 'moveTo'](-(halfW(Xs(y), y) - inset), y)); [...ys].reverse().forEach(y => sh.lineTo(halfW(Xs(y), y) - inset, y));
    for (const h of holes) sh.holes.push(new THREE.Path(h.map(p => new THREE.Vector2(...p)))); const g = new THREE.ShapeGeometry(sh), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, Xs(p.getY(i)) + off, p.getY(i), p.getX(i)); put(part, mat, g); };
  as('Ship side', 'view'); wall('Hull', 'hullLow', Xs, KEEL + .1, 1, { face: -1 }); wall('Hull', 'hullA', Xs, 1, 2, { face: -1 });
  stern('hullA', 2, 7, lowWin, 0); stern('castleB', 7, 11.6, sternWin, 0); stern('castleB', 11.6, 16, apWin, 0); stern('castleA', 16, POOP, capWin, 0);
  as('Stern windows'); for (const [w, r, gl] of [...sternWin.map(w => [w, .16, 'glass']), ...apWin.map(w => [w, .16, 'glass']), ...capWin.map(w => [w, .1, 'glass']), ...lowWin.map(w => [w, .1, 'port'])]) {
    const pts = [...w, w[0]].map(([z, y]) => V(Xs(y), y, z)); path('Hull', 'gold', pts.map(p => p.clone().setX(p.x - .05)), r, 5);
    const g = new THREE.ShapeGeometry(new THREE.Shape(w.map(p => new THREE.Vector2(...p)))), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, Xs(p.getY(i)) + .12, p.getY(i), p.getX(i)); put('Hull', gl, g);
    const z0 = Math.min(...w.map(a => a[0])), z1 = Math.max(...w.map(a => a[0])), y0 = w[0][1], y1 = Math.max(...w.map(a => a[1])), zm = (z0 + z1) / 2, hv = (a, b, rr) => beam('Hull', gl === 'glass' ? 'window' : 'gold', a, b, rr, 4);
    const rad = (z1 - z0) / 2, spring = y1 - rad, half = y => y > spring ? Math.sqrt(Math.max(0, rad ** 2 - (y - spring) ** 2)) : rad, roof = z => spring + Math.sqrt(rad ** 2 - (z - zm) ** 2);
    for (const z of rad > 1.5 ? [-1.1, 0, 1.1] : [0]) hv(V(Xs(y0), y0, zm + z), V(Xs(roof(zm + z)), roof(zm + z), zm + z), .06);
    if (gl === 'glass') for (const k of [.36, .68]) { const y = lerp(y0, y1, k); hv(V(Xs(y), y, zm - half(y)), V(Xs(y), y, zm + half(y)), .055); }
  }
  as('Stern trim'); for (const y of [2.4, 7, 7.7, 11.6, 16, POOP]) { const w = halfW(Xs(y), y); beam('Hull', y > 15 ? 'pink' : 'gold', V(Xs(y) - .06, y, -w), V(Xs(y) - .06, y, w), .2, 4); }
  for (const z of [-5.75, -2.95, 2.95, 5.75]) beam('Hull', 'gold', V(Xs(7.8) - .06, 7.8, z), V(Xs(15.9) - .06, 15.9, z * .97), .13, 5);
  as('Sun emblem'); sun('Hull', new THREE.Matrix4().compose(V(Xs(17) - .42, 16.9, 0), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, -Math.PI / 2, 0)), V(1, 1, 1)), 2.1);

  /* ================= DECKS ================= */
  const SKY = [{ x0: -14, x1: -7, z0: -1.8, z1: 1.8 }, { x0: -1, x1: 5, z0: -1.8, z1: 1.8 }], STAIR = { x0: 10.5, x1: 15.2, z0: -1.4, z1: 1.4 }, DOWN = { x0: 17.6, x1: 20.6, z0: -1, z1: 1 }; // openings over the two staircases in the entrance hall
  const D = ['deckA', 'deckB'];
  as('Deck planks', 'view'); floor('Decks', D, -20, 'B', MAIN, { holes: [...SKY, STAIR, DOWN] });
  floor('Decks', D, 'S', -20, QUARTER); floor('Decks', D, 'S', -35, POOP); floor('Decks', D, 29, 'B', FOC);
  as('Bosun store door'); wall('Decks', 'castleB', 29, 7, FOC); for (const s of [1, -1]) { box('Decks', 'wood', .1, 2, .72, 28.95, 8.02, s * .37); box('Decks', 'gold', .12, .06, .6, 28.93, 7.5, s * .37); box('Decks', 'gold', .12, .06, .6, 28.93, 8.6, s * .37); } path('Decks', 'gold', [V(28.92, 7, -.76), V(28.92, 9.08, -.76), V(28.92, 9.08, .76), V(28.92, 7, .76)], .08, 4); // the bosun's store, kept shut
  as('Stern front wall', 'view'); const frontWin = [-3.9, 2.1].map(z => ({ z0: z, z1: z + 1.8, y0: 12.6, y1: 14.7 })), front = [{ z0: -1.5, z1: 1.5, y0: 7, y1: 10.4 }, { z0: -.9, z1: .9, y0: APOLLO, y1: 14.4 }, ...frontWin];
  wall('Decks', 'castleB', -20, 7, QUARTER, { holes: front });
  as('Doors and windows'); for (const h of frontWin) { const c = [V(-19.95, h.y0, h.z0), V(-19.95, h.y0, h.z1), V(-19.95, h.y1, h.z1), V(-19.95, h.y1, h.z0)]; path('Decks', 'gold', [...c, c[0]], .1, 4); quads('Decks', 'glass', [c]); beam('Decks', 'gold', c[0].clone().lerp(c[1], .5), c[2].clone().lerp(c[3], .5), .05, 4); }
  path('Decks', 'gold', [V(-19.9, 7, -1.6), V(-19.9, 10.5, -1.6), V(-19.9, 11.4, 0), V(-19.9, 10.5, 1.6), V(-19.9, 7, 1.6)], .16, 5);
  for (const s of [1, -1]) { box('Decks', 'wood', 1.4, 3.2, .12, -19.25, 8.65, s * 1.75, s * -.18); box('Decks', 'gold', .12, .3, .2, -18.7, 8.5, s * 1.8);
    // up to a landing level with Apollo's balcony, then on up to the quarterdeck
    as('Stairs'); stairs('Decks', -10.6, 7, -14.85, APOLLO, s * 5.4, 1.7, D, false); stairs('Decks', -16.15, APOLLO, -19.9, QUARTER, s * 5.4, 1.7, D, false); box('Decks', 'deckA', 1.36, .16, 1.96, -15.5, APOLLO - .08, s * 5.36); box('Decks', 'castleA', 1.3, .24, 1.9, -15.5, APOLLO - .27, s * 5.36); box('Decks', 'gold', 1.3, .03, .1, -15.5, APOLLO + .015, s * 4.5); box('Decks', 'apCloth', 1, .025, 1.5, -15.5, APOLLO + .012, s * 5.3); cyl('Decks', 'castleA', .14, .18, 4.4, -15.5, 9.2, s * 6.05, 7);
    { const i = s * 4.49, o = s * 6.31, A = z => V(-14.85, APOLLO, z), B = z => V(-16.15, APOLLO, z); rail('Decks', [V(-10.8, 7.2, o), A(o), B(o), V(-19.9, 16, o)], { gap: 1 }); rail('Decks', [V(-10.8, 7.2, i), A(i)], { gap: 1 }); rail('Decks', [B(i), V(-19.9, 16, i)], { gap: 1 }); } stairs('Decks', -31.4, QUARTER, -35, POOP, s * 5, 1.4); stairs('Decks', 26.1, 7, 29, FOC, s * 3.4, 1.4); }
  as('Balcony'); { // balcony outside Apollo's door, reached from either stair
    const y = APOLLO, x = -14.85; quads('Decks', 'deckA', [[V(-20, y, 4.5), V(x, y, 4.5), V(x, y, -4.5), V(-20, y, -4.5)]]); quads('Decks', 'castleA', [[V(-20, y - .3, 4.5), V(x, y - .3, 4.5), V(x, y - .3, -4.5), V(-20, y - .3, -4.5)], ...[4.5, -4.5].map(z => [V(-20, y - .3, z), V(x, y - .3, z), V(x, y, z), V(-20, y, z)]), [V(x, y - .3, -4.5), V(x, y - .3, 4.5), V(x, y, 4.5), V(x, y, -4.5)]]);
    beam('Decks', 'pink', V(x, y - .05, -4.5), V(x, y - .05, 4.5), .12, 4); rail('Decks', [V(x, y, -4.4), V(x, y, 4.4)]); for (const s of [1, -1]) { rail('Decks', [V(-20, y, s * 4.42), V(-16.2, y, s * 4.42)]); cyl('Decks', 'castleA', .16, .22, 4.4, x - .3, 9.2, s * 4.1, 8); cyl('Decks', 'gold', .27, .27, .16, x - .3, 11.3, s * 4.1, 8); ball('Decks', 'lamp', .22, -19.7, 14, s * 1.45); }
    path('Decks', 'apAccent', [V(-19.93, y, -1), V(-19.93, 14.5, -1), V(-19.93, 14.5, 1), V(-19.93, y, 1)], .13, 4); for (const s of [1, -1]) box('Decks', 'apCloth', .95, 2.6, .1, -19.45, y + 1.32, s * 1.02); }
  wall('Decks', 'castleB', -35, QUARTER, POOP, { holes: [{ z0: -.8, z1: .8, y0: 16, y1: 18.5 }] }); box('Decks', 'chTrim', .1, 2.5, 1.6, -35.05, 17.25, 0); ball('Decks', 'gold', .09, -34.95, 17.2, .55); path('Decks', 'gold', [V(-34.95, 16, -.85), V(-34.95, 18.6, -.85), V(-34.95, 18.6, .85), V(-34.95, 16, .85)], .1, 4);
  rail('Decks', [V(-20, QUARTER, -4.4), V(-20, QUARTER, 4.4)]); for (const s of [1, -1]) { const w = halfW(-20, QUARTER); rail('Decks', [V(-20, QUARTER, s * 6.35), V(-20, QUARTER, s * w)]); }
  { const w = halfW(-35, POOP); rail('Decks', [V(-35, POOP, -4.2), V(-35, POOP, 4.2)]); for (const s of [1, -1]) rail('Decks', [V(-35, POOP, s * 5.8), V(-35, POOP, s * w), ...hullPts(-37, -44, POOP, s).reverse().sort((a, b) => b.x - a.x).slice(1), V(Xs(POOP) + .1, POOP, s * halfW(Xs(POOP), POOP))]); const e = halfW(Xs(POOP), POOP); rail('Decks', [V(Xs(POOP) + .1, POOP, -e), V(Xs(POOP) + .1, POOP, e)]); }
  { const w = halfW(29, FOC); rail('Decks', [V(29, FOC, -2.6), V(29, FOC, 2.6)]); for (const s of [1, -1]) rail('Decks', [V(29, FOC, s * 4.2), V(29, FOC, s * w)]); }
  // stern lanterns, wheel, capstan, hatches, benches
  as('Stern lanterns'); for (const z of [-4.5, 0, 4.5]) { const x = Xs(POOP) - .3, h = z ? 21.8 : 22.8; beam('Decks', 'gold', V(x + .4, POOP, z), V(x, h - .8, z), .09, 5); cyl('Decks', 'lamp', .42, .3, .9, x, h, z, 6); cyl('Decks', 'gold', .05, .55, .45, x, h + .65, z, 6); cyl('Decks', 'gold', .36, .2, .18, x, h - .5, z, 6); }
  as('Ships wheel'); { const x = -23.2, y = 17.35; box('Decks', 'wood', .5, 1.2, .5, x - .35, 16.6, 0); const g = new THREE.TorusGeometry(.72, .07, 5, 16); g.rotateY(Math.PI / 2); g.translate(x, y, 0); put('Decks', 'gold', g); for (let i = 0; i < 4; i++) { const a = i * Math.PI / 4, d = V(0, Math.sin(a), Math.cos(a)); beam('Decks', 'trim', V(x, y, 0).addScaledVector(d, -1), V(x, y, 0).addScaledVector(d, 1), .045, 5); } box('Decks', 'wood', .7, 1, .7, -21.6, 16.5, 0); ball('Decks', 'lamp', .2, -21.6, 17.12, 0, .6); }
  as('Capstan'); cyl('Decks', 'wood', .45, .7, 1, 36, FOC + .5, 0, 8); cyl('Decks', 'gold', .75, .75, .25, 36, FOC + 1.1, 0, 8); for (let i = 0; i < 4; i++) box('Decks', 'trim', 3, .1, .12, 36, FOC + 1.1, 0, i * Math.PI / 4);
  as('Skylights'); for (const h of SKY) { const y = 7.75, r = 9.0, xs = edges(h.x0, h.x1, 1.2, []); for (const s of [1, -1]) { quads('Decks', 'trim', [[V(h.x0, 6.9, s * 1.8), V(h.x1, 6.9, s * 1.8), V(h.x1, y, s * 1.8), V(h.x0, y, s * 1.8)]]); quads('Decks', 'glass', [[V(h.x0, y, s * 1.8), V(h.x1, y, s * 1.8), V(h.x1, r, 0), V(h.x0, r, 0)]]); beam('Decks', 'gold', V(h.x0, y, s * 1.8), V(h.x1, y, s * 1.8), .09, 4); for (const x of xs) beam('Decks', 'gold', V(x, y, s * 1.8), V(x, r, 0), .06, 4); }
    for (const x of [h.x0, h.x1]) { quads('Decks', 'trim', [[V(x, 6.9, -1.8), V(x, 6.9, 1.8), V(x, y, 1.8), V(x, y, -1.8)]]); tris('Decks', 'glass', [x, y, -1.8, x, y, 1.8, x, r, 0]); } beam('Decks', 'gold', V(h.x0, r, 0), V(h.x1, r, 0), .1, 4); }
  as('Benches'); for (const s of [1, -1]) for (const x of [-9, -5.7, -2.5, 4.6]) { const z = s * (halfW(x, 7) - 1); box('Decks', 'house', 2, .12, .6, x, 7.5, z); box('Decks', 'house', 2, .5, .1, x, 7.85, z + s * .32); for (const k of [-.8, .8]) box('Decks', 'houseDark', .1, .45, .5, x + k, 7.24, z); }
  as('Rail lamps'); for (const s of [1, -1]) for (const x of [-17.5, -7.4, 3.2]) { const p = side(x, waistTop(x), s); beam('Decks', 'gold', p, p.clone().add(V(0, 1.2, 0)), .06, 5); ball('Decks', 'lamp', .24, p.x, p.y + 1.35, p.z); }

  /* ================= CABINS above and below deck ================= */
  const H = { x0: 8, x1: 23.4 };
  as('Cabin walls', 'view'); for (const [y0, y1, w, x0, x1] of [[7, 10.2, 5.6, H.x0, H.x1], [10.2, 13.4, 4.7, 9.6, 22.4]]) {
    const c = [[x0, -w], [x1, -w], [x1, w], [x0, w]], part = 'Deckhouse';
    c.forEach((a, i) => { const b = c[(i + 1) % 4], A = V(a[0], 0, a[1]), B = V(b[0], 0, b[1]), len = A.distanceTo(B), n = Math.round(len / 2.25), aft = i === 3, at = (t, y, o = 0) => { const p = A.clone().lerp(B, t); const nn = V(B.z - A.z, 0, A.x - B.x).normalize(); return p.addScaledVector(nn, o).setY(y); };
      for (let k = 0; k < n; k++) { const t0 = k / n, t1 = (k + 1) / n, d = aft && k === Math.floor(n / 2) && y0 === 7, m = .24 / n, yb = d ? y0 : y0 + (i % 2 ? 1 : .15), yt = y0 + 2.5, a0 = t0 + m, a1 = t1 - m;
        quads(part, 'house', [[at(t0, y0), at(a0, y0), at(a0, y1), at(t0, y1)], [at(a1, y0), at(t1, y0), at(t1, y1), at(a1, y1)], [at(a0, yt), at(a1, yt), at(a1, y1), at(a0, y1)], ...(yb > y0 ? [[at(a0, y0), at(a1, y0), at(a1, yb), at(a0, yb)]] : [])]);
        if (!d) { quads(part, 'port', [[at(a0, yb, -.05), at(a1, yb, -.05), at(a1, yt, -.05), at(a0, yt, -.05)]]); beam(part, 'gold', at((t0 + t1) / 2, yb), at((t0 + t1) / 2, yt), .04, 4); }
        path(part, 'gold', [at(a0, yb), at(a0, yt), at(a1, yt), at(a1, yb), at(a0, yb)], .06, 4); } });
    const rw = w + (y0 === 7 ? .9 : .5); box(part, 'houseDark', x1 - x0 + 1, .22, rw * 2, (x0 + x1) / 2, y1 + .02, 0); path(part, 'pink', [[x0 - .5, -rw], [x1 + .5, -rw], [x1 + .5, rw], [x0 - .5, rw], [x0 - .5, -rw]].map(([x, z]) => V(x, y1 + .02, z)), .13, 4);
    rail(part, [[x0 - .4, -rw + .1], [x1 + .4, -rw + .1], [x1 + .4, rw - .1], [x0 - .4, rw - .1], [x0 - .4, -rw + .1]].map(([x, z]) => V(x, y1 + .1, z)));
    if (y0 === 7) continue; // the entrance hall is in here, see below
    for (let x = x0 + 4.5; x < x1 - 1; x += 4.5) box(part, 'cabin', .1, y1 - y0 - .2, w * 2 - .3, x > 14.8 || y0 > 7 ? x : 15.4, (y0 + y1) / 2, 0);
    for (let x = Math.max(x0, 15) + 2.2; x < x1 - 1; x += 4.5) for (const s of [1, -1]) { box(part, 'bunk', 2, .5, 1.6, x, y0 + .4, s * (w - 1.3)); pillow(part, 'cloth', .55, .26, 1.2, x - .7, y0 + .74, s * (w - 1.3)); }
  }
  as('Sun benches'); for (const s of [1, -1]) for (const x of [15, 19.4, 23.8]) box('Deckhouse', 'house', 1.5, .16, .6, x - 2.5, 13.9, s * 3, 0); // sun benches on the roof
  // below-deck cabins, two storeys, fore and aft of the dining hall
  as('Floors and walls', 'view'); for (const [a, b] of [[-40, -18.3], [16.3, 38]]) { for (const y of [1, 4.05]) { floor('Cabins', ['deckB', 'deckA'], a, b, y, { inset: .2 }); const n = 5; for (let i = 0; i < n; i++) { const x0 = lerp(a, b, i / n), x1 = lerp(a, b, (i + 1) / n), xm = (x0 + x1) / 2; for (const s of [1, -1]) { const w = Math.min(halfW(x0, y), halfW(x1, y)) - .4; if (w < 2.6 || (y === 1 && a > 0 && i < 2)) continue; // the kitchen takes two bays
        const home = y > 4 && a > 0 && i === 1 && s > 0; // Alex and Jack's room is furnished further down
        const wl = halfW(x0, y + .1) - .3; if (i) quads('Cabins', 'cabin', [[V(x0, y, s * 1), V(x0, y, s * wl), V(x0, y + 2.9, s * (halfW(x0, y + 2.9) - .2)), V(x0, y + 2.9, s * 1)]]);
        quads('Corridors', 'cabin', [[V(x0, y, s), V(xm - .5, y, s), V(xm - .5, y + 2.9, s), V(x0, y + 2.9, s)], [V(xm + .5, y, s), V(x1, y, s), V(x1, y + 2.9, s), V(xm + .5, y + 2.9, s)], [V(xm - .5, y + 2.1, s), V(xm + .5, y + 2.1, s), V(xm + .5, y + 2.9, s), V(xm - .5, y + 2.9, s)]]);
        if (home) continue;
        as('Bunks and lockers'); box('Cabins', 'bunk', 2, .5, 1.1, xm - .4, y + .35, s * (w - .7)); pillow('Cabins', 'cloth', .5, .24, .82, xm - 1.1, y + .67, s * (w - .7)); box('Cabins', 'wood', .9, .8, .5, xm + 1.35, y + .4, s * (w - .4)); ball('Cabins', 'lamp', .14, xm + 1.35, y + .95, s * (w - .4)); as('Floors and walls', 'view'); } } } floor('Cabins', ['cabin', 'cabin'], a, b, 6.9, { inset: .2, holes: [DOWN] }); }
  { // the passage between the crew cabins: doors, lamps, a runner
    as('Carpet runner'); const P = 'Hallway', y = 4.05; box(P, 'rug', 21.4, .03, 1, 27.1, y + .02, 0); for (const z of [-.46, .46]) box(P, 'gold', 21.4, .035, .04, 27.1, y + .02, z);
    as('Cabin doors'); for (let i = 0; i < 5; i++) { const xm = lerp(16.3, 38, (i + .5) / 5), x0 = lerp(16.3, 38, i / 5); for (const s of [1, -1]) { const mine = i === 1 && s > 0; box(P, mine ? 'dinTrim' : 'castleA', .96, 2.08, .07, xm, y + 1.05, s * 1.03); for (const h of [.55, 1.5]) box(P, mine ? 'dinWall' : 'castleB', .66, .7, .09, xm, y + h, s * 1.03); ball(P, 'gold', .05, xm + .36, y + 1.02, s * .97, 1, 0); path(P, 'gold', [V(xm - .52, y, s * .98), V(xm - .52, y + 2.12, s * .98), V(xm + .52, y + 2.12, s * .98), V(xm + .52, y, s * .98)], .045, 4); box(P, 'gold', .2, .12, .03, xm, y + 1.75, s * .97); if (i < 5) { ball(P, 'lamp', .11, xm - 1.5, y + 1.95, s * .86, 1, 1); cyl(P, 'gold', .08, .02, .14, xm - 1.5, y + 1.8, s * .86, 5); } }
      as('Walls', 'view'); for (const s of [1, -1]) quads(P, 'cabin', [[V(x0, y, s * .995), V(xm - .5, y, s * .995), V(xm - .5, y + 2.9, s * .995), V(x0, y + 2.9, s * .995)], [V(xm + .5, y, s * .995), V(x0 + 4.34, y, s * .995), V(x0 + 4.34, y + 2.9, s * .995), V(xm + .5, y + 2.9, s * .995)], [V(xm - .5, y + 2.1, s * .995), V(xm + .5, y + 2.1, s * .995), V(xm + .5, y + 2.9, s * .995), V(xm - .5, y + 2.9, s * .995)]]);
      as('Beams and panelling'); if (i) for (const s of [1, -1]) box(P, 'chTrim', .12, 2.8, .08, x0, y + 1.4, s * .97); if (i) box(P, 'chTrim', .16, .16, 2, x0 + 2, y + 2.78, 0); }
    for (const s of [1, -1]) { box(P, 'chTrim', 21.6, .07, .05, 27.15, y + .9, s * .98); box(P, 'chDark', 21.6, .12, .05, 27.15, y + .06, s * .98); }
    as('End wall and clock'); box(P, 'cabin', .08, 2.9, 2, 16.32, y + 1.45, 0); box(P, 'wood', .1, 2.1, 1.1, 16.38, y + 1.05, 0); path(P, 'gold', [V(16.44, y, -.6), V(16.44, y + 2.15, -.6), V(16.44, y + 2.15, .6), V(16.44, y, .6)], .05, 4); box(P, 'cabin', .08, 2.9, 2, 37.95, y + 1.45, 0);
    const pl = new THREE.TorusGeometry(.42, .07, 5, 14); pl.rotateY(Math.PI / 2); pl.translate(37.88, y + 1.6, 0); put(P, 'gold', pl); const pd = new THREE.CircleGeometry(.4, 14); pd.rotateY(-Math.PI / 2); pd.translate(37.89, y + 1.6, 0); put(P, 'house', pd); beam(P, 'night', V(37.86, y + 1.6, 0), V(37.86, y + 1.88, 0), .02, 4); beam(P, 'night', V(37.86, y + 1.6, 0), V(37.86, y + 1.68, .17), .025, 4); } // a clock at the end
  { // the entrance hall, in the big cabin on deck: aft stairs to the dining hall, forward stairs to the crew cabins
    as('Floor tiles', 'view'); const P = 'Lobby', y = 7, x0 = 8.12, x1 = 23.28, w = 5.48, T = 10.08, tile = (a, b, c, d) => { for (let x = a; x < b - .01; x += 1.25) { const e = Math.min(b, x + 1.25); quads(P, Math.round((x - a) / 1.25) & 1 ? 'dinFloorB' : 'dinFloorA', [[V(x, y + .02, d), V(e, y + .02, d), V(e, y + .02, c), V(x, y + .02, c)]]); } };
    tile(x0, STAIR.x0, -w, w); tile(STAIR.x1 - .06, DOWN.x0, -w, w); tile(DOWN.x1, x1, -w, w); for (const s of [1, -1]) { tile(STAIR.x0, STAIR.x1 - .06, ...(s > 0 ? [1.4, w] : [-w, -1.4])); tile(DOWN.x0, DOWN.x1, ...(s > 0 ? [1, w] : [-w, -1])); }
    as('Stairwell edges'); for (const h of [STAIR, DOWN]) { quads(P, 'dinTrim', [1, -1].map(s => [V(h.x0, y + .02, s * h.z1), V(h.x1, y + .02, s * h.z1), V(h.x1, 6.85, s * h.z1), V(h.x0, 6.85, s * h.z1)])); for (const x of [h.x0, h.x1]) quads(P, 'dinTrim', [[V(x, y + .01, h.z0), V(x, y + .01, h.z1), V(x, 6.85, h.z1), V(x, 6.85, h.z0)]]); }
    as('Railings'); rail(P, [V(STAIR.x0, y, 1.46), V(STAIR.x1 + .05, y, 1.46), V(STAIR.x1 + .05, y, -1.46), V(STAIR.x0, y, -1.46)], { top: 'gold', post: 'dinTrim', gap: .5 }); rail(P, [V(DOWN.x0, y, 1.06), V(DOWN.x1 + .05, y, 1.06), V(DOWN.x1 + .05, y, -1.06), V(DOWN.x0, y, -1.06)], { top: 'gold', post: 'chTrim', gap: .5 });
    as('Newel posts'); for (const [x, z, m] of [[10.5, 1.46, 'dinWall'], [10.5, -1.46, 'dinWall'], [17.6, 1.06, 'chTrim'], [17.6, -1.06, 'chTrim']]) { box(P, m, .22, 1.25, .22, x, y + .62, z); ball(P, 'lamp', .17, x, y + 1.42, z); }
    as('Stairs to the cabins'); stairs(P, 21.3, 4.05, 17.6, 7, 0, 1.5, ['chTrim', 'chDark'], false); for (let i = 0; i < 10; i++) box(P, 'pink', .4, .03, .9, 21.3 - .37 * (i + .5), 4.05 + .295 * (i + 1) + .015, 0); for (const s of [1, -1]) beam(P, 'gold', V(21.3, 5, s * .9), V(17.6, 7.95, s * .9), .035, 5);
    as('Rugs'); box(P, 'cushion', 2.3, .02, 1.5, 9.3, y + .035, 0); box(P, 'rug', 2.5, .025, 9, 16.3, y + .03, 0); for (const k of [-1.2, 1.2]) box(P, 'gold', .06, .03, 9, 16.3 + k, y + .03, 0);
    // walls with tall windows down each side, plain ones fore and aft
    as('Walls', 'view'); const n = 7, X = k => lerp(8, 23.4, k / n); for (const s of [1, -1]) { for (let k = 0; k <= n; k++) { const a = Math.max(x0, X(k) - .22), b = Math.min(x1, X(k) + .22); quads(P, 'dinWall', [[V(a, y, s * w), V(b, y, s * w), V(b, T, s * w), V(a, T, s * w)]]); if (k && k < n) box(P, 'dinTrim', .16, T - y, .1, X(k), (y + T) / 2, s * (w - .04)); } quads(P, 'dinWall', [[V(x0, 9.5, s * w), V(x1, 9.5, s * w), V(x1, T, s * w), V(x0, T, s * w)]]); quads(P, 'dinDark', [[V(x0, y, s * w), V(x1, y, s * w), V(x1, y + .5, s * w), V(x0, y + .5, s * w)]]); box(P, 'gold', x1 - x0, .06, .12, (x0 + x1) / 2, y + .5, s * (w - .03)); box(P, 'gold', x1 - x0, .06, .1, (x0 + x1) / 2, 9.5, s * (w - .03)); for (let k = 0; k < n; k++) beam(P, 'gold', V(X(k + .5), y + .5, s * w), V(X(k + .5), 9.5, s * w), .03, 4); }
    quads(P, 'dinWall', [[V(x1, y, -w), V(x1, y, w), V(x1, T, w), V(x1, T, -w)], ...[1, -1].map(s => [V(x0, y, s * 1.12), V(x0, y, s * w), V(x0, T, s * w), V(x0, T, s * 1.12)]), [V(x0, 9.5, -1.12), V(x0, 9.5, 1.12), V(x0, T, 1.12), V(x0, T, -1.12)]]); box(P, 'dinDark', .05, .9, w * 2, x1 - .03, y + .45, 0); for (const s of [1, -1]) box(P, 'dinDark', .05, .9, w - 1.12, x0 + .03, y + .45, s * (w + 1.12) / 2); box(P, 'gold', .08, .06, w * 2, x1 - .04, y + .92, 0); for (const s of [1, -1]) box(P, 'gold', .08, .06, w - 1.12, x0 + .04, y + .92, s * (w + 1.12) / 2); path(P, 'gold', [V(x0 + .04, y, -1.12), V(x0 + .04, 9.5, -1.12), V(x0 + .04, 9.5, 1.12), V(x0 + .04, y, 1.12)], .08, 5);
    as('Ceiling and beams', 'view'); quads(P, 'dinDark', [[V(x0, T, -w), V(x1, T, -w), V(x1, T, w), V(x0, T, w)]]); for (let k = 1; k < n; k++) box(P, 'dinTrim', .18, .16, w * 2, X(k), T - .08, 0);
    as('Sun emblem'); sun(P, new THREE.Matrix4().compose(V(x1 - .1, 8.35, 0), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, -Math.PI / 2, 0)), V(1, 1, 1)), 1.05);
    as('Chandelier'); for (const [cx, r] of [[12.9, .9], [19.2, .7]]) { beam(P, 'gold', V(cx, T, 0), V(cx, 9.35, 0), .035, 4); const g = new THREE.TorusGeometry(r, .05, 4, 16); g.rotateX(Math.PI / 2); g.translate(cx, 9.35, 0); put(P, 'gold', g); for (let i = 0; i < 8; i++) { const a = i / 8 * 6.283, px = cx + r * Math.cos(a), pz = r * Math.sin(a); if (i % 2 === 0) beam(P, 'gold', V(cx, 9.7, 0), V(px, 9.35, pz), .022, 4); cyl(P, 'cloth', .035, .035, .16, px, 9.46, pz, 5); ball(P, 'flame', .075, px, 9.62, pz, 1.4, 0); } }
    // sofas under the windows, plants in the corners
    as('Sofas and plants'); for (const s of [1, -1]) { for (const x of [12.4, 19.8]) { box(P, 'cushion', 2.6, .42, .85, x, y + .27, s * 4.85); box(P, 'cushion', 2.6, .6, .2, x, y + .72, s * 5.27); for (const k of [-1.35, 1.35]) box(P, 'dinTrim', .16, .62, .9, x + k, y + .33, s * 4.85); for (const k of [-.75, .8]) pillow(P, k > 0 ? 'butter' : 'pink', .5, .24, .46, x + k, y + .7, s * 5.04, k > 0 ? .2 : -.15, s * -1.25); } for (const x of [8.75, 22.7]) { cyl(P, 'gold', .3, .22, .5, x, y + .27, s * 4.9, 8); for (let i = 0; i < 7; i++) { const a = i * .9; beam(P, 'weed', V(x, y + .5, s * 4.9), V(x + .42 * Math.cos(a), y + 1.25 + i % 3 * .2, s * 4.9 + .42 * Math.sin(a)), .07, 3); } } } }
  { // Alex and Jack's room
    as('Rug'); const P = 'CrewQuarters', y = 4.07, a = 20.64, b = 24.98, w = x => halfW(x, 4.1) - .35;
    box(P, 'chTrim', 2.6, .03, 2.6, 22.7, y + .01, 3.3); box(P, 'pink', 2.3, .034, 2.3, 22.7, y + .012, 3.3); box(P, 'chTrim', 2.1, .038, 2.1, 22.7, y + .014, 3.3);
    const bed = named('Beds', (x, z, c1, c2) => { box(P, 'wood', 1.05, .3, 2.2, x, y + .25, z); box(P, c1, .98, .22, 2.1, x, y + .5, z); box(P, c2, 1, .06, 1.4, x, y + .62, z - .34); pillow(P, 'cloth', .78, .27, .5, x, y + .7, z + .76, 0, .12); for (const k of [-1.08, 1.08]) box(P, 'wood', 1.05, .9, .08, x, y + .45, z + k); });
    bed(a + .7, 4.6, 'book3', 'book2'); bed(b - .7, 4.6, 'iron', 'bunk');
    // Alex's side: desk, sketches on the wall, luggage
    as('Alexs desk'); box(P, 'wood', 1, .07, .7, a + .62, y + .78, 2); for (const k of [-.4, .4]) box(P, 'wood', .07, .78, .6, a + .62 + k, y + .39, 2); box(P, 'house', .32, .03, .4, a + .6, y + .83, 2, .2); box(P, 'tomato', .05, .05, .25, a + .9, y + .84, 2, .6); cyl(P, 'gold', .03, .1, .3, a + .3, y + .96, 1.85, 6); cyl(P, 'lamp', .08, .18, .18, a + .3, y + 1.18, 1.85, 7);
    as('Alexs sketches'); [[.6, 1.7, 'book3'], [1.15, 1.95, 'pink'], [1.7, 1.6, 'butter'], [2.2, 2, 'book1']].forEach(([dz, h, c], i) => { box(P, 'house', .02, .42, .34, a + .1, y + h, 2.5 + dz, 0, i % 2 ? .06 : -.05); box(P, c, .025, .18, .16, a + .11, y + h, 2.5 + dz); });
    as('Alexs suitcase'); box(P, 'cushion', .55, .7, .3, a + .5, y + .38, 2.9, .3); box(P, 'gold', .3, .05, .05, a + .5, y + .78, 2.9, .3);
    // Jack's side: screen and game console, posters, boots
    as('Jacks TV and poster'); box(P, 'iron', .6, .5, 1.3, b - .45, y + .25, 2.2); box(P, 'night', .08, .62, 1, b - .5, y + .85, 2.2); box(P, 'book3', .02, .5, .86, b - .55, y + .86, 2.2); box(P, 'steel', .3, .08, .3, b - .85, y + .06, 2.2); box(P, 'iron', .22, .05, .12, b - 1.25, y + .05, 2.5, .5); box(P, 'night', .02, .9, .6, b - .1, y + 1.75, 3.3); { const g = new THREE.IcosahedronGeometry(.17, 1); g.scale(.12, 1.35, 1); g.translate(b - .12, y + 1.78, 3.3); put(P, 'cloth', g); for (const k of [-.06, .06]) box(P, 'night', .03, .09, .05, b - .145, y + 1.8, 3.3 + k, 0, k > 0 ? .4 : -.4); }
    as('Jacks boots'); for (const k of [0, .2]) box(P, 'night', .3, .22, .12, b - 1.4, y + .12, 5.2 + k);
    // string of lights, and the port over the beds
    as('String lights'); const pts = []; for (let i = 0; i <= 8; i++) pts.push(V(lerp(a + .1, b - .1, i / 8), y + 2.55 - Math.sin(i / 8 * Math.PI) * .25, 5.4)); path(P, 'rope', pts, .012, 3); pts.slice(1, -1).forEach((p, i) => ball(P, ['lamp', 'pink', 'book3'][i % 3], .06, p.x, p.y - .07, p.z, 1, 0));
    as('Beam'); box(P, 'chTrim', 4.3, .1, .1, 22.8, y + 2.75, 1.1); }
  as('Walls', 'view'); wall('Cabins', 'cabin', 38, 1, 6.9, { inset: .2 }); wall('Cabins', 'cabin', -40.05, 1, 6.9, { inset: .2 });

  /* ================= DINING HALL ================= */
  { const P = 'DiningHall', y = 1, w = 7, table = named('Long table', (x, z, l) => { box(P, 'cloth', l, .08, 1.15, x, y + .8, z); box(P, 'pink', l + .02, .03, .5, x, y + .855, z); for (const s of [1, -1]) quads(P, 'cloth', [[V(x - l / 2, y + .8, z + s * .575), V(x + l / 2, y + .8, z + s * .575), V(x + l / 2, y + .45, z + s * .62), V(x - l / 2, y + .45, z + s * .62)]]); for (const k of [-1, 1]) box(P, 'wood', .25, .75, .7, x + k * (l / 2 - .6), y + .38, z); });
    const chair = named('Dining chair', (x, z, r) => { const b = new THREE.Matrix4().makeRotationY(r).setPosition(x, y, z); box(P, 'cushion', .5, .1, .5, 0, .48, 0, 0, 0, 0, b); box(P, 'cushion', .5, .62, .08, 0, .85, .24, 0, 0, 0, b); box(P, 'gold', .56, .07, .1, 0, 1.18, .24, 0, 0, 0, b); for (const i of [-1, 1]) for (const j of [-1, 1]) box(P, 'wood', .06, .45, .06, i * .2, .22, j * .2, 0, 0, 0, b); });
    const setting = named('Place setting', (x, z, s) => { cyl(P, 'dinTrim', .17, .13, .03, x, y + .87, z, 8); cyl(P, 'glass', .07, .03, .13, x + .24, y + 1.02, z - s * .1, 6); cyl(P, 'gold', .012, .05, .12, x + .24, y + .92, z - s * .1, 5); });
    const candle = named('Candlestick', (x, z) => { cyl(P, 'gold', .05, .12, .22, x, y + .97, z, 6); cyl(P, 'cloth', .035, .035, .22, x, y + 1.18, z, 5); ball(P, 'flame', .06, x, y + 1.36, z, 1.6, 0); });
    as('Floor', 'view'); floor(P, ['dinFloorA', 'dinFloorB'], DIN.x0, DIN.x1, y, { inset: .3, plank: 1.2 });
    as('Walls', 'view'); skin(P, (j, cy) => cy < 2.6 ? 'dinDark' : 'dinWall', { ...DIN, y0: 1, y1: 6.9, inset: .35, wins: dinWin });
    wall(P, 'dinWall', DIN.x0, 1, 6.95, { inset: .3 }); wall(P, 'dinWall', DIN.x1, 1, 6.95, { inset: .3, face: -1, holes: KIT });
    as('Ceiling', 'view'); floor(P, ['dinDark', 'dinDark'], DIN.x0, DIN.x1, 6.92, { inset: .3, holes: [...SKY, STAIR] });
    as('Ribs and beams'); for (let i = 0; i <= 9; i++) { const x = -17.8 + i * 3.7 - (i === 9 ? .1 : 0); for (const s of [1, -1]) { path(P, 'dinTrim', [1, 3, 5, 5.9].map(yy => side(x, yy, s, .45)), .2, 5); beam(P, 'gold', side(x, 5.9, s, .5), V(x, 6.75, s * 6.4), .14, 4); const p = side(x, 4.4, s, .75); ball(P, 'lamp', .2, p.x, p.y, p.z); cyl(P, 'gold', .14, .04, .25, p.x, p.y - .25, p.z, 5); }
      const skyHere = SKY.some(h => x > h.x0 && x < h.x1) || (x > STAIR.x0 && x < STAIR.x1); if (skyHere) for (const s of [1, -1]) box(P, 'dinTrim', .3, .28, 5.6, x, 6.76, s * 4.7); else box(P, 'dinTrim', .3, .28, 15.6, x, 6.76, 0); }
    as('Gold rail'); for (const s of [1, -1]) path(P, 'gold', hullPts(DIN.x0, DIN.x1, 2.35, s, .38), .06, 4);
    as('Carpet runner'); box(P, 'rug', 26.2, .04, 1.9, -3.85, y + .03, 0); for (const z of [-.95, .95]) box(P, 'gold', 26.2, .05, .07, -3.85, y + .03, z);
    for (const s of [1, -1]) { for (const x of [-12.4, -5.6, 1.2]) { table(x, s * 2.75, 5.8); for (let k = 0; k < 6; k++) { const cx = x - 2.35 + k * .94; for (const q of [1, -1]) { chair(cx, s * 2.75 + q * .92, q > 0 ? 0 : Math.PI); setting(cx, s * 2.75 + q * .38, q); } } for (const k of [-1.9, 0, 1.9]) candle(x + k, s * 2.75); }
      for (let i = 0; i < 6; i++) { const x = -14 + i * 3.7, z = s * 5.55; cyl(P, 'cloth', .75, .75, .06, x, y + .8, z, 14); cyl(P, 'cloth', .75, .82, .35, x, y + .62, z, 14); cyl(P, 'wood', .1, .3, .75, x, y + .38, z, 6); chair(x - 1.05, z, -Math.PI / 2); chair(x + 1.05, z, Math.PI / 2); setting(x - .4, z, 1); setting(x + .4, z, 1); candle(x, z); } }
    as('Grand staircase'); { // the grand staircase: down from the entrance hall to a landing, then round both sides into the hall
      const L = 4, a = STAIR.x0, b = 14.4, c = 15.95, run = (x0, y0, x1, y1, z, w) => { stairs(P, x0, y0, x1, y1, z, w, ['cloth', 'dinTrim']); const n = Math.round(Math.abs(y1 - y0) / .3); for (let k = 0; k < n; k++) box(P, 'cushion', Math.abs(x1 - x0) / n - .03, .03, w * .55, lerp(x0, x1, (k + .5) / n), y0 + (y1 - y0) / n * (k + 1) + .015, z); };
      run(b, L, a, 7, 0, 2.4); for (const s of [1, -1]) { run(a, y, b, L, s * 2.75, 1.4); rail(P, [V(b, L, s * 3.52), V(c, L, s * 3.52)], { gap: .6 }); rail(P, [V(b, L, s * 1.3), V(b, L, s * 1.98)], { gap: .4 }); for (const x of [b + .15, c - .2]) cyl(P, 'dinTrim', .1, .14, L - y, x, (L + y) / 2 - .1, s * 3.4, 7); }
      box(P, 'dinTrim', c - b, .2, 7.1, (b + c) / 2, L - .12, 0); box(P, 'cloth', c - b, .03, 7.1, (b + c) / 2, L - .005, 0); box(P, 'cushion', .8, .03, 5.4, (b + c) / 2, L + .02, 0);
      sun(P, new THREE.Matrix4().compose(V(15.86, 5.05, 0), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, -Math.PI / 2, 0)), V(1, 1, 1)), .95); for (const s of [1, -1]) { ball(P, 'lamp', .14, 15.78, 5.7, s * 1.7); cyl(P, 'gold', .1, .03, .16, 15.78, 5.53, s * 1.7, 6); } }
    as('Buffet'); for (const s of [1, -1]) { box(P, 'wood', 5.5, 1, .9, 11.5, y + .5, s * 5.9); box(P, 'gold', 5.7, .08, 1.05, 11.5, y + 1.04, s * 5.9); for (let i = 0; i < 7; i++) { const x = 9.2 + i * .76; if (i % 3 === 0) { cyl(P, 'gold', .34, .34, .05, x, y + 1.12, s * 5.9, 10); ball(P, 'house', .28, x, y + 1.15, s * 5.9, .8); } else if (i % 3 === 1) { cyl(P, 'dinTrim', .28, .2, .16, x, y + 1.16, s * 5.9, 8); for (const [a, b, m] of [[-.1, 0, 'cushion'], [.1, .06, 'gold'], [0, -.1, 'pink']]) ball(P, m, .11, x + a, y + 1.28, s * 5.9 + b, 1, 0); } else { cyl(P, 'book3', .05, .1, .45, x, y + 1.3, s * 5.9, 6); } } }
    // a small stage against the aft wall
    as('Stage and curtains'); box(P, 'wood', 1.5, .35, 7, -17.1, y + .17, 0); box(P, 'gold', .08, .08, 7, -16.34, y + .36, 0); sun(P, new THREE.Matrix4().compose(V(-17.85, 3.3, 0), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI / 2, 0)), V(1, 1, 1)), 2.1); for (const s of [1, -1]) { box(P, 'cushion', .16, 5, 1.1, -17.7, 4.2, s * 3.1); box(P, 'cushion', .2, 4.9, .5, -17.6, 4.2, s * 3.8); }
    as('Piano'); { const b = new THREE.Matrix4().makeRotationY(.35).setPosition(-17.05, y + .35, 2.2); box(P, 'night', .75, 1.1, 1.5, 0, .55, 0, 0, 0, 0, b); box(P, 'house', .3, .06, 1.35, .5, .72, 0, 0, 0, 0, b); box(P, 'night', .36, .08, 1.45, .5, .66, 0, 0, 0, 0, b); }
    const chandelier = named('Chandelier', (x, z, r, yy) => { beam(P, 'gold', V(x, 6.8, z), V(x, yy, z), .04, 4); const g = new THREE.TorusGeometry(r, .06, 4, 16); g.rotateX(Math.PI / 2); g.translate(x, yy, z); put(P, 'gold', g); cyl(P, 'gold', .1, .22, .3, x, yy, z, 6); const n = Math.round(r * 8); for (let i = 0; i < n; i++) { const a = i / n * 6.283, cx = x + r * Math.cos(a), cz = z + r * Math.sin(a); if (i % 2 === 0) beam(P, 'gold', V(x, yy + .4, z), V(cx, yy, cz), .025, 4); cyl(P, 'cloth', .04, .04, .2, cx, yy + .14, cz, 5); ball(P, 'flame', .09, cx, yy + .34, cz, 1.4, 0); } });
    for (const x of [-12.4, -5.6, 1.2]) for (const s of [1, -1]) chandelier(x, s * 3.6, 1, 5);
    as('Chandelier'); for (const h of SKY) { const x = (h.x0 + h.x1) / 2; beam(P, 'gold', V(x, 8.9, 0), V(x, 6.8, 0), .04, 4); chandelier(x, 0, 1.4, 5.3); }
  }

  /* ================= KITCHEN, forward of the dining hall ================= */
  { const P = 'Kitchen', y = 1.03, x0 = 16.25, x1 = 24.95, T = 3.98, r = dice(9), wz = (x, h, off, s) => s * (halfW(x, h) - off);
    as('Floor tiles', 'view'); { const out = { kitTile: [], kitTileB: [] }; for (let i = 0; i < 12; i++) for (let k = -10; k < 10; k++) { const a = lerp(16, x1, i / 12), b = lerp(16, x1, (i + 1) / 12), wa = halfW(a, 1) - .3, wb = halfW(b, 1) - .3, c = (z, w) => clamp(z, -w, w), p = k * .75, q = p + .75; quad(out[(i + k) & 1 ? 'kitTile' : 'kitTileB'], V(a, y, c(q, wa)), V(b, y, c(q, wb)), V(b, y, c(p, wb)), V(a, y, c(p, wa))); } for (const m in out) tris(P, m, out[m]); }
    as('Walls', 'view'); skin(P, (j, cy) => cy < 2.1 ? 'kitDark' : 'kitWall', { x0: 16, x1, y0: 1, y1: 2, inset: .5 }); // boarding below the portholes
    as('Walls', 'view'); skin(P, 'kitWall', { x0: 16, x1, y0: 3.05, y1: T, inset: .5 }); floor(P, ['kitDark', 'kitDark'], 16, x1, T, { inset: .3 });
    as('Gold rail'); for (const s of [1, -1]) for (const h of [2, 3.05]) path(P, 'gold', [16, 19, 22, x1].map(x => side(x, h, s, .47)), .05, 4);
    as('Walls', 'view'); wall(P, 'kitWall', x0, 1, T, { inset: .3, holes: KIT }); wall(P, 'kitTile', x1, 1, T, { inset: .3, face: -1 });
    as('Doors and hatches'); for (const h of KIT) { const c = [[h.y0, h.z0], [h.y0, h.z1], [h.y1, h.z1], [h.y1, h.z0]]; c.forEach((a, i) => { const b = c[(i + 1) % 4]; if (i || h.y0 > 1.5) { quads(P, 'gold', [[V(16, a[0], a[1]), V(x0, a[0], a[1]), V(x0, b[0], b[1]), V(16, b[0], b[1])]]); for (const x of [15.97, x0 + .03]) beam(P, 'gold', V(x, a[0], a[1]), V(x, b[0], b[1]), .06, 4); } });
      if (h.y0 > 1.5) { box(P, 'kitTop', .9, .07, 1.6, 16.12, h.y0, (h.z0 + h.z1) / 2); for (const k of [-.45, .05]) { cyl(P, 'kitTile', .2, .15, .03, 16.2, h.y0 + .06, (h.z0 + h.z1) / 2 + k, 10); ball(P, k < 0 ? 'bread' : 'weed', .11, 16.2, h.y0 + .12, (h.z0 + h.z1) / 2 + k, .7, 0); } cyl(P, 'gold', .02, .13, .1, 16.05, h.y0 + .09, (h.z0 + h.z1) / 2 + .5, 8); }
      else { const s = Math.sign(h.z0), hinge = s * 4, m = new THREE.Matrix4().makeRotationY(s * -.95).setPosition(x0, 1, hinge); box(P, 'dinTrim', .08, 2.3, 1.3, 0, 1.2, -s * .66, 0, 0, 0, m); const g = new THREE.TorusGeometry(.24, .04, 5, 12); g.rotateY(Math.PI / 2); g.translate(0, 1.75, -s * .66); g.applyMatrix4(m); put(P, 'gold', g); cyl(P, 'steel', .22, .22, .1, 0, 0, 0, 12, m.clone().multiply(new THREE.Matrix4().makeRotationZ(Math.PI / 2).setPosition(0, 1.75, -s * .66))); } }
    // ---- the range, along the forward wall
    as('Stove'); const X = 24.3; box(P, 'iron', 1.1, .85, 4.6, X, y + .43, 0); box(P, 'steel', 1.2, .07, 4.7, X, y + .88, 0); for (const z of [-1.7, -.57, .57, 1.7]) { box(P, 'kitDark', .04, .5, .95, X - .56, y + .4, z); box(P, 'gold', .06, .04, .7, X - .6, y + .6, z); for (const k of [-.25, 0, .25]) ball(P, 'gold', .035, X - .6, y + .78, z + k, 1, 0); }
    for (const z of [-1.8, -.9, 0, .9, 1.8]) for (const q of [-.27, .27]) { cyl(P, 'iron', .19, .19, .04, X + q, y + .93, z, 10); for (let i = 0; i < 5; i++) { const a = i * 1.257; ball(P, 'flame', .035, X + q + .13 * Math.cos(a), y + .97, z + .13 * Math.sin(a), 1.6, 0); } }
    const pot = named('Pots and pans', (m, R, h, x, yy, z, lid) => { cyl(P, m, R, R * .92, h, x, yy + h / 2, z, 12); for (const k of [-1, 1]) box(P, 'iron', .08, .04, .1, x, yy + h * .8, z + k * (R + .04)); if (lid) { cyl(P, m, R * .3, R * 1.02, .06, x, yy + h + .03, z, 12); ball(P, 'gold', .04, x, yy + h + .08, z, 1, 0); } else cyl(P, lid === 0 ? 'tomato' : 'bread', R * .88, R * .88, .02, x, yy + h - .02, z, 12); });
    pot('copper', .26, .42, X + .2, y + 1, -1.8, 1); pot('steel', .22, .3, X - .27, y + 1, -.9, 0); pot('copper', .2, .22, X + .27, y + 1, 0); pot('copper', .3, .34, X, y + 1, .95, 1); cyl(P, 'iron', .24, .18, .07, X - .2, y + 1.03, 1.8, 12); box(P, 'iron', .4, .03, .05, X - .6, y + 1.06, 1.8);
    as('Copper hood'); { const o = [], a = [[X - .75, y + 1.95], [X + .62, y + 1.95], [X + .62, T], [X + .1, T]]; for (const [z, k] of [[-2.35, 1], [2.35, -1]]) quad(o, ...a.map(([x, h], i) => V(x, h, i > 1 ? z + k * .9 : z))); quad(o, V(a[0][0], a[0][1], -2.35), V(a[0][0], a[0][1], 2.35), V(a[3][0], T, 1.45), V(a[3][0], T, -1.45)); tris(P, 'copper', o); path(P, 'gold', [V(X + .6, y + 1.95, -2.35), V(X - .75, y + 1.95, -2.35), V(X - .75, y + 1.95, 2.35), V(X + .6, y + 1.95, 2.35)], .06, 4); }
    // ---- brick bread oven beside it
    as('Bread oven'); { const z = 3.75, W = 1.7; for (let k = 0; k < 9; k++) box(P, k % 2 ? 'brick' : 'brickB', 1.2, .3, W, X, y + .15 + k * .3, z); const f = (m, w, h, dx) => { const sh = new THREE.Shape(); sh.moveTo(-w, 0); sh.lineTo(-w, h - w); sh.absarc(0, h - w, w, Math.PI, 0, true); sh.lineTo(w, 0); const g = new THREE.ShapeGeometry(sh, 8); g.rotateY(-Math.PI / 2); g.translate(X - .6 - dx, y + 1, z); put(P, m, g); }; f('sand', .55, .95, .02); f('night', .43, .8, .035); f('lampGold', .3, .42, .05); box(P, 'kitTop', .35, .08, 1.3, X - .7, y + .98, z); for (const k of [-.3, .1]) ball(P, 'bread', .14, X - .72, y + 1.1, z + k, .65, 0); box(P, 'wood', .06, 1.9, .06, X - .75, y + 1, z + .78, 0, 0, .12); }
    // ---- cold store door on the other side
    as('Cold store'); { const z = -3.7; box(P, 'steel', .7, 2.5, 1.5, X + .2, y + 1.25, z); box(P, 'kitTileB', .06, 2.2, 1.2, X - .18, y + 1.25, z); box(P, 'gold', .1, .5, .08, X - .24, y + 1.25, z + .45); for (const k of [.5, 2]) box(P, 'gold', .08, .12, .3, X - .22, y + k, z - .55); }
    // ---- worktop down the middle, pots hanging over it
    as('Worktop'); { const cx = 20.1, L = 4.2; box(P, 'wood', L, .1, 1.5, cx, y + .9, 0); box(P, 'kitTop', L + .1, .06, 1.6, cx, y + .97, 0); box(P, 'kitDark', L - .3, .08, 1.2, cx, y + .25, 0); for (const i of [-1, 1]) for (const k of [-1, 1]) box(P, 'wood', .14, .88, .14, cx + i * (L / 2 - .15), y + .44, k * .6); for (let i = 0; i < 4; i++) { cyl(P, ['copper', 'steel'][i % 2], .26, .2, .24, cx - 1.4 + i * .95, y + .41, (i % 2 - .5) * .3, 10); }
      as('Chopping boards and food'); const t = y + 1; box(P, 'sack', .7, .05, .45, 18.8, t + .02, .3); for (const [x, z, m] of [[18.6, .25, 'tomato'], [18.75, .42, 'tomato'], [18.95, .2, 'weed'], [19, .42, 'coral2']]) ball(P, m, .08, x, t + .1, z, .9, 0); box(P, 'steel', .3, .015, .07, 19.02, t + .055, .31, .4); box(P, 'iron', .14, .03, .04, 19.22, t + .06, .22, .4);
      box(P, 'sack', .8, .05, .4, 20.1, t + .02, -.4); { const g = new THREE.IcosahedronGeometry(.2, 0); g.scale(1.5, .3, .6); g.translate(20.08, t + .1, -.4); put(P, 'coral1', g); tris(P, 'coral1', [20.36, t + .1, -.4, 20.52, t + .1, -.52, 20.52, t + .1, -.28]); }
      as('Bowls and dough'); ball(P, 'kitTop', .2, 21, t + .08, .25, .55, 1); beam(P, 'wood', V(21.3, t + .06, .05), V(21.4, t + .06, .55), .05, 6); cyl(P, 'book3', .3, .16, .2, 21.6, t + .1, -.35, 12); for (const [a, b, m] of [[-.09, 0, 'tomato'], [.09, .05, 'butter'], [0, -.1, 'leaf']]) ball(P, m, .1, 21.6 + a, t + .22, -.35 + b, 1, 0); for (let i = 0; i < 5; i++) cyl(P, i % 2 ? 'kitTileB' : 'cloth', .2, .16, .03, 19.6, t + .02 + i * .03, .45, 10);
      as('Pan rack'); for (const z of [-.45, .45]) beam(P, 'gold', V(18.2, 3.45, z), V(22, 3.45, z), .035, 5); for (const x of [18.2, 20.1, 22]) { beam(P, 'gold', V(x, 3.45, -.45), V(x, 3.45, .45), .035, 5); for (const z of [-.45, .45]) beam(P, 'gold', V(x, 3.45, z), V(x, T, z), .02, 4); }
      for (let i = 0; i < 9; i++) { const x = 18.45 + i * .41, z = i % 2 ? .45 : -.45, m = i % 3 === 1 ? 'steel' : 'copper', R = .13 + (i % 3) * .035; beam(P, 'iron', V(x, 3.43, z), V(x, 3.14, z), .018, 4); const g = new THREE.CylinderGeometry(R, R * .85, .1, 10); g.rotateX(Math.PI / 2); g.translate(x, 3.14 - R, z); put(P, m, g); } }
    // ---- side counters: washing-up to port, stores to starboard
    as('Side counters'); const xs = [17, 18.9, 20.8, 22.7]; for (const s of [1, -1]) { for (let i = 0; i < 3; i++) { const a = xs[i], b = xs[i + 1], A = V(a, 0, wz(a, 1.1, .85, s)), B = V(b, 0, wz(b, 1.1, .85, s)), m = new THREE.Matrix4().makeBasis(B.clone().sub(A).normalize(), V(0, 1, 0), V(-(B.z - A.z), 0, B.x - A.x).normalize()).setPosition((a + b) / 2, y, (A.z + B.z) / 2); // follows the curve of the hull
        box(P, 'kitDark', 1.9, .86, .8, 0, .43, 0, 0, 0, 0, m); box(P, 'kitTop', 1.95, .07, .95, 0, .9, 0, 0, 0, 0, m); for (const k of [-.46, .46]) { box(P, 'kitWall', .8, .62, .04, k, .45, -s * .41, 0, 0, 0, m); box(P, 'gold', .2, .04, .04, k, .68, -s * .45, 0, 0, 0, m); }
        if (s < 0) { if (i < 2) { box(P, 'steel', 1.2, .05, .62, 0, .95, 0, 0, 0, 0, m); box(P, 'book3', 1, .055, .46, 0, .953, 0, 0, 0, 0, m); for (let k = 0; k < 5; k++) ball(P, 'cloth', .07, (a + b) / 2 - .35 + k * .17, y + 1, (A.z + B.z) / 2 + (k % 2 - .5) * .15, .8, 0); box(P, 'gold', .05, .4, .05, 0, 1.12, -s * -.36, 0, 0, 0, m); box(P, 'gold', .05, .05, .3, 0, 1.32, -s * -.24, 0, 0, 0, m); } else for (let k = 0; k < 8; k++) cyl(P, k % 2 ? 'cloth' : 'kitTileB', .19, .19, .03, 0, 0, 0, 10, m.clone().multiply(new THREE.Matrix4().makeRotationZ(1.4).setPosition(-.6 + k * .16, 1.14, 0))); }
        else for (let k = 0; k < 5; k++) { const jar = ['tomato', 'butter', 'leaf', 'coral3', 'copper'][(k + i) % 5], q = V(-.7 + k * .34, 0, .1).applyMatrix4(m); cyl(P, jar, .11, .11, .24 + (k % 2) * .1, q.x, y + 1.06 + (k % 2) * .05, q.z, 8); cyl(P, 'gold', .09, .09, .05, q.x, y + 1.22 + (k % 2) * .1, q.z, 8); } }
      as('Shelves and jars'); const z1 = wz(17.3, 3.2, .72, s), z2 = wz(22.5, 3.2, .72, s), yy = 3.12; quads(P, 'wood', [[V(17.2, yy, z1), V(22.6, yy, z2), V(22.6, yy, z2 + s * .32), V(17.2, yy, z1 + s * .32)], [V(17.2, yy, z1), V(22.6, yy, z2), V(22.6, yy - .07, z2), V(17.2, yy - .07, z1)]]); for (let i = 0; i < 15; i++) { const x = 17.4 + i * .36, z = lerp(z1, z2, (x - 17.2) / 5.4) + s * .15; if (i % 4 === 3) for (let k = 0; k < 4; k++) cyl(P, 'cloth', .14, .1, .05, x, yy + .03 + k * .05, z, 8); else cyl(P, ['copper', 'kitTileB', 'cushion', 'butter', 'book3'][(i + (s > 0 ? 2 : 0)) % 5], .1, .1, .2 + r() * .16, x, yy + .14, z, 7); } }
    // ---- stores: barrels, sacks and crates in the corners, garlic and herbs from the beams
    as('Barrels and sacks'); const barrel = (x, z) => { cyl(P, 'wood', .36, .3, .42, x, y + .21, z, 10); cyl(P, 'wood', .3, .36, .42, x, y + .63, z, 10); for (const h of [.12, .42, .72]) cyl(P, 'gold', h === .42 ? .375 : .345, h === .42 ? .375 : .345, .05, x, y + h, z, 10); };
    as('Barrels and sacks'); barrel(23.3, -4.35); for (const [x, z] of [[17, 1.95], [17, -1.95]]) { ball(P, 'sack', .34, x - .1, y + .3, z, 1, 1); cyl(P, 'sack', .16, .08, .14, x - .1, y + .66, z, 7); } box(P, 'bread', .7, .5, .6, 17, y + .25, .2); for (let i = 0; i < 6; i++) ball(P, i % 2 ? 'tomato' : 'leaf', .11, 16.8 + (i % 3) * .2, y + .54, .08 + (i > 2) * .24, 1, 0);
    as('Beams, herbs and garlic'); for (const x of [16.9, 23]) { box(P, 'kitWall', .22, .18, halfW(x, 3.9) * 2 - .9, x, T - .1, 0); } for (let i = 0; i < 8; i++) { const z = (i < 4 ? -1 : 1) * (1.3 + (i % 4) * .4), L = .35 + (i % 3) * .1; beam(P, 'rope', V(16.9, 3.8, z), V(16.9, 3.8 - L * .4, z), .015, 3); if (i % 2) for (let k = 0; k < 3; k++) ball(P, 'cloth', .075, 16.9 + (k % 2) * .04, 3.8 - L * .4 - k * .11, z, 1, 0); else { const g = new THREE.ConeGeometry(.12, .34, 6); g.translate(16.9, 3.8 - L * .4 - .15, z); put(P, 'weed', g); } }
    as('Pendant lamps'); for (const s of [1, -1]) for (const x of [18.6, 21.8]) { beam(P, 'gold', V(x, T, s * 2.6), V(x, 3.62, s * 2.6), .025, 4); cyl(P, 'gold', .06, .28, .16, x, 3.58, s * 2.6, 8); ball(P, 'lamp', .13, x, 3.48, s * 2.6); }
  }

  /* ================= LIBRARY ================= */
  { const P = 'Library', y = 7, r = dice(77), BK = [1, 2, 3, 4, 5, 6, 7, 8].map(n => 'book' + n);
    as('Floor', 'view'); const T = 11.4; floor(P, ['libFloor', 'libFloorB'], 'S', -20, y, { inset: .3, plank: 1.1 }); floor(P, ['libWall', 'libWall'], 'S', -20.2, T, { inset: .3 });
    as('Walls', 'view'); skin(P, 'libWall', { x0: 'S', x1: -20.3, y0: 7, y1: T, inset: .35, wins: libWin }); wall(P, 'libWall', -20.3, 7, T, { inset: .3, holes: front, face: -1 }); stern('libWall', 7, T, sternWin, .35, .3, P);
    as('Window and door frames'); { const h = front[0]; quads(P, 'window', [[V(-20, h.y0, h.z0), V(-20.3, h.y0, h.z0), V(-20.3, h.y1, h.z0), V(-20, h.y1, h.z0)], [V(-20, h.y0, h.z1), V(-20.3, h.y0, h.z1), V(-20.3, h.y1, h.z1), V(-20, h.y1, h.z1)], [V(-20, h.y1, h.z0), V(-20.3, h.y1, h.z0), V(-20.3, h.y1, h.z1), V(-20, h.y1, h.z1)]]); }
    for (const w of sternWin) path(P, 'window', w.map(([z, yy]) => V(Xs(yy) + .4, yy, z)), .13, 5);
    // One bookcase from a to b (floor points), books filling it at random but the same every time
    const bookcase = (a, b, y0, rows, dep = .55, face) => { const L = a.distanceTo(b), X = b.clone().sub(a).normalize(), Z = V(-X.z, 0, X.x), ctr = face || V(-31, 0, 0); if (Z.dot(ctr.clone().sub(a).setY(0)) < 0) Z.negate(); const m = new THREE.Matrix4().makeBasis(X, V(0, 1, 0), Z).setPosition(a.x, y0, a.z), rh = .52, H = rows * rh + .2; // mirrored frames are fine, both sides are drawn
      as('Bookcases'); box(P, 'shelfBack', L, H, .06, L / 2, H / 2, .03, 0, 0, 0, m); for (const x of [0, L]) box(P, 'window', .14, H + .1, dep + .08, x, H / 2, dep / 2, 0, 0, 0, m); box(P, 'window', L + .3, .18, dep + .2, L / 2, H + .05, dep / 2, 0, 0, 0, m);
      as('Books'); const out = {}, add = (mat, x, yy, w, h, d) => { const o = out[mat] ||= [], z0 = .1, z1 = .1 + d, p = (i, j, k) => V(x + i * w, yy + j * h, k ? z1 : z0).applyMatrix4(m); quad(o, p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)); quad(o, p(0, 1, 1), p(1, 1, 1), p(1, 1, 0), p(0, 1, 0)); quad(o, p(0, 0, 0), p(0, 0, 1), p(0, 1, 1), p(0, 1, 0)); quad(o, p(1, 0, 1), p(1, 0, 0), p(1, 1, 0), p(1, 1, 1)); };
      as('Bookcases'); for (let k = 0; k < rows; k++) { box(P, 'shelf', L - .1, .06, dep, L / 2, .1 + k * rh, dep / 2, 0, 0, 0, m); let x = .1; while (x < L - .2) { const w = .07 + r() * .1, h = .27 + r() * .16, d = dep - .24 + r() * .1; if (r() < .06) { x += .18 + r() * .25; continue; } if (x + w > L - .08) break; const c = BK[r() * 8 | 0]; add(c, x, .13 + k * rh, w, h, d); if (r() < .22) add('butter', x + .002, .13 + k * rh + h * .7, w - .004, .035, d + .006); x += w + .008; } }
      as('Books'); for (const c in out) tris(P, c, out[c]); };
    const ladder = named('Ladder', (x, z0, y0, h, s) => { for (const k of [-.28, .28]) beam(P, 'ladder', V(x + k, y0, z0 - s * .9), V(x + k, y0 + h, z0), .045, 4); for (let i = 1; i < h / .32; i++) { const t = i * .32 / h; beam(P, 'ladder', V(x - .28, y0 + h * t, z0 - s * .9 * (1 - t)), V(x + .28, y0 + h * t, z0 - s * .9 * (1 - t)), .035, 4); } });
    const bays = [[-43.2, -39.5], [-37.5, -34], [-32, -28.5], [-26.5, -21]];
    for (const s of [1, -1]) { for (const [a, b] of bays) bookcase(side(a, 11.3, s, .42).setY(0), side(b, 11.3, s, .42).setY(0), y, 7);
      bookcase(V(-20.4, 0, s * 2.1), V(-20.4, 0, s * 6.9), y, 7);
      for (const x of [-32.4, -29.4, -26.4]) for (const q of [1, -1]) bookcase(V(x, 0, s * 3), V(x, 0, s * 5.4), y, 6, .42, V(x + q, 0, s * 4)); // free-standing stacks
      as('Shelf lamps'); for (const x of [-32.4, -29.4, -26.4]) { ball(P, 'lamp', .2, x, y + 3.75, s * 3.1); cyl(P, 'gold', .05, .15, .2, x, y + 3.5, s * 3.1, 6); }
      ladder(-36.5, s * (halfW(-36.5, 10.5) - 1), y, 3.5, s); ladder(-24.5, s * (halfW(-24.5, 10.5) - 1), y, 3.5, s); }
    as('Round seat'); cyl(P, 'cushion', 1.25, 1.25, .16, -30, y + .55, 0, 12); cyl(P, 'window', 1.15, 1.2, .5, -30, y + .25, 0, 12); // round seat about the mast
    // furniture
    as('Rug'); box(P, 'rug', 9, .04, 6, -37.6, y + .03, 0); box(P, 'pink', 8.6, .045, .12, -37.6, y + .032, 2.75); box(P, 'pink', 8.6, .045, .12, -37.6, y + .032, -2.75);
    as('Window seat'); box(P, 'window', .9, .55, 8.6, -43.3, y + .28, 0); box(P, 'cushion', .85, .16, 8.5, -43.3, y + .63, 0); for (const z of [-3.6, -1.2, 1.2, 3.6]) pillow(P, z > 0 ? 'book3' : 'pink', .6, .28, .58, -43.45, y + .98, z, .2 * z, 0, -1.2);
    const lamp = named('Reading lamp', (x, yy, z) => { cyl(P, 'gold', .04, .16, .45, x, yy + .22, z, 6); cyl(P, 'lamp', .12, .3, .3, x, yy + .55, z, 7); });
    const pile = named('Book piles', (x, yy, z) => { for (let i = 0; i < 3; i++) box(P, BK[r() * 8 | 0], .42 - i * .05, .1, .3, x, yy + .05 + i * .1, z, r()); });
    const seat = named('Reading chair', (x, z, ry) => { const b = new THREE.Matrix4().makeRotationY(ry).setPosition(x, y, z); box(P, 'cushion', .83, .45, .84, 0, .33, 0, 0, 0, 0, b); box(P, 'cushion', .83, .85, .22, 0, .85, .4, 0, .15, 0, b); for (const s of [1, -1]) box(P, 'rug', .2, .7, .9, s * .52, .4, 0, 0, 0, 0, b); });
    as('Reading tables'); for (const s of [1, -1]) { box(P, 'wood', 3.6, .12, 1.3, -37.4, y + .82, s * 1.6); for (const k of [-1.5, 1.5]) box(P, 'shelf', .16, .8, 1, -37.4 + k, y + .4, s * 1.6); lamp(-38.5, y + .88, s * 1.6); lamp(-36.3, y + .88, s * 1.6); pile(-37.4, y + .88, s * 1.7); box(P, 'house', .5, .03, .38, -36.9, y + .9, s * 1.35, .4); for (const k of [-1, 0, 1]) { const b = new THREE.Matrix4().makeRotationY(s > 0 ? 0 : Math.PI).setPosition(-37.4 + k * 1.1, y, s * 2.55); box(P, 'ladder', .46, .08, .46, 0, .48, 0, 0, 0, 0, b); box(P, 'ladder', .46, .55, .07, 0, .85, .22, 0, 0, 0, b); for (const i of [-1, 1]) for (const j of [-1, 1]) box(P, 'shelf', .05, .45, .05, i * .19, .22, j * .19, 0, 0, 0, b); } seat(-41.6, s * 2.6, s > 0 ? 2.4 : .7); }
    as('Globe of Aeterra'); { // Aeterra: one side always light, one side always dark. The whole thing turns (the Globe part), and both moons stay side by side over the dark half
      const gx = -33.9, gy = y + 1.75; cyl(P, 'gold', .1, .5, .9, gx, y + .45, 0, 8); const ring = new THREE.TorusGeometry(1.12, .035, 4, 28); ring.translate(gx, gy, 0); put(P, 'gold', ring); // the stand and its upright hoop keep still
      const G = 'Globe', half = (m, a) => { const g = new THREE.SphereGeometry(.8, 14, 10, 0, Math.PI); g.rotateY(a); g.translate(gx, gy, 0); put(G, m, g); }; half('book3', 0); half('night', Math.PI);
      const land = (lon, lat, r, m) => { const d = V(Math.sin(lon) * Math.cos(lat), Math.sin(lat), Math.cos(lon) * Math.cos(lat)), g = new THREE.CircleGeometry(r, 7); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 0, 1), d)); g.translate(gx + d.x * .8, gy + d.y * .8, d.z * .8); put(G, m, g); };
      for (const [a, b, r] of [[-.7, .35, .26], [-.3, .15, .17], [.6, -.3, .24], [.95, .3, .16], [.15, .75, .15]]) land(a, b, r, 'butter'); for (const [a, b, r] of [[2.4, .3, .24], [2.8, -.25, .2], [3.7, .1, .26], [4.1, -.4, .15]]) land(a, b, r, 'chDark');
      for (const [a, r, m] of [[Math.PI - .17, .15, 'house'], [Math.PI + .17, .12, 'lamp']]) { const p = V(Math.sin(a) * 1.02, .2, Math.cos(a) * 1.02); ball(G, m, r, gx + p.x, gy + p.y, p.z, 1, 1); beam(G, 'gold', V(gx + p.x * .78, gy + .16, p.z * .78), V(gx + p.x * .9, gy + .19, p.z * .9), .012, 4); }
      for (const e of [-1, 1]) cyl(G, 'gold', .04, .04, .34, gx, gy + e * .95, 0, 6); }
    as('Map table'); { const x = -23.4, z = -3.9; box(P, 'wood', 1.5, .1, 2.8, x, y + .85, z); for (const k of [-1.2, 1.2]) box(P, 'shelf', 1.2, .8, .16, x, y + .4, z + k); box(P, 'house', .8, .02, 1.1, x, y + .92, z - .3, .15); box(P, 'book3', .3, .022, .5, x + .05, y + .925, z - .3, .5); box(P, 'cloth', .6, .02, .5, x + .1, y + .92, z + .75, -.2); lamp(x - .5, y + .9, z + 1.1); }
    as('Side table'); seat(-23.4, 3.1, -.6); seat(-23.4, 5.2, 3.7); cyl(P, 'wood', .4, .4, .06, -22.4, y + .6, 4.2, 10); cyl(P, 'gold', .05, .2, .6, -22.4, y + .3, 4.2, 6); lamp(-22.4, y + .62, 4.2);
    as('Chandelier'); for (const x of [-40, -36.4, -23.6]) { const h = 10.3; beam(P, 'gold', V(x, 11.3, 0), V(x, h, 0), .04, 4); const g = new THREE.TorusGeometry(.85, .06, 4, 14); g.rotateX(Math.PI / 2); g.translate(x, h, 0); put(P, 'gold', g); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; ball(P, 'lamp', .16, x + .85 * Math.cos(a), h + .16, .85 * Math.sin(a)); beam(P, 'gold', V(x, h + .5, 0), V(x + .85 * Math.cos(a), h, .85 * Math.sin(a)), .025, 4); } }
    as('Ceiling beams'); for (const x of [-42, -38, -34, -30, -26, -22]) box(P, 'window', .28, .28, halfW(x, 11.3) * 2 - 1, x, 11.25, 0);
  }

  /* ================= APOLLO'S QUARTERS, above the library ================= */
  { const P = 'ApolloQuarters', y = APOLLO, T = 15.85, F = ['apFloorA', 'apFloorB'], at = (x, z, r) => new THREE.Matrix4().makeRotationY(r).setPosition(x, y, z);
    as('Floor', 'view'); floor(P, F, 'S', -20, y, { inset: .3, plank: 1.1 }); floor(P, ['apDark', 'apDark'], 'S', -20.2, T, { inset: .3 });
    as('Walls', 'view'); skin(P, (j, cy) => cy < 12.5 ? 'apDark' : 'apWall', { x0: 'S', x1: -20.3, y0: y, y1: T, inset: .35, wins: libWin }); wall(P, 'apWall', -20.3, y, T, { inset: .3, holes: front, face: -1 }); stern('apWall', y, T, apWin, .35, .3, P);
    as('Window frames'); for (const w of apWin) path(P, 'apAccent', w.map(([z, yy]) => V(Xs(yy) + .4, yy, z)), .12, 5);
    as('Walls', 'view'); wall(P, 'apWall', -27, y, T, { inset: .3, holes: [{ z0: -1.1, z1: 1.1, y0: y, y1: 14.5 }, { z0: -7, z1: -1.5, y0: 12.4, y1: 15.1 }] }); for (const x of [-27.06, -26.94]) path(P, 'gold', [V(x, y, -1.15), V(x, 14.55, -1.15), V(x, 14.55, 1.15), V(x, y, 1.15)], .1, 4);
    as('Ceiling beams'); for (const x of [-42, -37.8, -33.6, -29.4, -23.6]) box(P, 'apTrim', .28, .28, halfW(x, 15.7) * 2 - 1, x, T - .13, 0);
    as('Gold rail and lamps'); for (const s of [1, -1]) { path(P, 'gold', hullPts(-43.6, -20.5, 12.5, s, .38), .05, 4); for (const x of [-41, -35.75, -30.25, -24.6]) { const p = side(x, 14.4, s, .65); if (s > 0 || x !== -35.75) { ball(P, 'lamp', .18, p.x, p.y, p.z); cyl(P, 'gold', .12, .04, .22, p.x, p.y - .22, p.z, 5); } } }
    as('Rug'); box(P, 'apCloth', 9, .04, 5, -37.6, y + .03, 0); for (const z of [-2.3, 2.3]) box(P, 'gold', 8.6, .05, .08, -37.6, y + .03, z);
    // desk before the great window, high-backed chair behind it
    as('Desk'); box(P, 'apTrim', 1.3, .12, 3.4, -41, y + .86, 0); for (const z of [-1.25, 1.25]) box(P, 'apDark', 1.1, .82, .7, -41, y + .41, z); box(P, 'apDark', .08, .6, 1.9, -40.5, y + .52, 0); box(P, 'house', .5, .02, .4, -41.1, y + .93, -.2, .2); box(P, 'house', .5, .02, .4, -40.9, y + .935, .3, -.3); for (let i = 0; i < 3; i++) box(P, ['book1', 'apAccent', 'book2'][i], .4, .1, .55, -41, y + .97 + i * .1, 1.25, i * .2); cyl(P, 'gold', .04, .16, .45, -41, y + 1.14, -1.3, 6); cyl(P, 'lamp', .13, .3, .3, -41, y + 1.47, -1.3, 7);
    as('High-backed chair'); box(P, 'apAccent', .8, .16, .9, -42.4, y + .55, 0); box(P, 'apAccent', .2, 1.5, .95, -42.85, y + 1.2, 0); box(P, 'gold', .24, .1, 1.05, -42.85, y + 1.98, 0); for (const z of [-.5, .5]) box(P, 'gold', .75, .08, .1, -42.4, y + .88, z); box(P, 'apDark', .5, .5, .5, -42.4, y + .25, 0);
    // four-poster bed
    as('Four-poster bed'); { const x = -35.75, z = 4.7; box(P, 'apDark', 2.9, .5, 3.4, x, y + .3, z); box(P, 'apAccent', 2.7, .3, 3.1, x, y + .68, z - .1); box(P, 'apLight', 2.72, .1, .8, x, y + .84, z + .45); for (const k of [-.65, .65]) pillow(P, 'cloth', 1.12, .36, .7, x + k, y + .98, z + 1.12, 0, -.2); box(P, 'apTrim', 2.9, 1.7, .16, x, y + .95, z + 1.72); for (const i of [-1, 1]) for (const j of [-1, 1]) { cyl(P, 'gold', .07, .09, 3.1, x + i * 1.42, y + 1.55, z + j * 1.65, 6); } box(P, 'apCloth', 3.1, .14, 3.6, x, y + 3.12, z); for (const i of [-1, 1]) { box(P, 'apCloth', .14, 2.9, .6, x + i * 1.45, y + 1.65, z + 1.35); box(P, 'apCloth', .14, 2.9, .4, x + i * 1.45, y + 1.65, z - 1.45); } box(P, 'gold', 3.14, .06, .06, x, y + 3.02, z - 1.8); }
    // his sword, on the wall above a sideboard
    as('Sword and sideboard'); { const w = halfW(-35.75, 13.8) - .5, z = -w; box(P, 'apTrim', 3, .9, .75, -35.75, y + .45, z + .15); box(P, 'gold', 3.1, .06, .85, -35.75, y + .93, z + .15); box(P, 'apDark', 2.7, .9, .08, -35.75, 13.9, z); beam(P, 'gold', V(-37, 13.9, z + .1), V(-36.7, 13.9, z + .1), .06, 5); beam(P, 'apDark', V(-36.95, 13.9, z + .12), V(-36.65, 13.9, z + .12), .05, 5); box(P, 'gold', .08, .5, .12, -36.6, 13.9, z + .12); box(P, 'steel', 1.9, .1, .03, -35.6, 13.9, z + .13); tris(P, 'steel', [-34.65, 13.95, z + .13, -34.65, 13.85, z + .13, -34.35, 13.9, z + .13]); cyl(P, 'book3', .08, .14, .4, -34.8, y + 1.16, z + .2, 6); for (const x of [-36.6, -36.35]) cyl(P, 'glass', .07, .04, .18, x, y + 1.05, z + .25, 6); }
    as('Bookcase'); for (const s of [1]) { box(P, 'apTrim', 3, 3.2, .5, -29.2, y + 1.6, s * (halfW(-29.2, 14.8) - .75)); for (let k = 0; k < 5; k++) for (let i = 0; i < 16; i++) if ((i * 7 + k * 3 + s) % 9) box(P, ['book1', 'apAccent', 'book5', 'apLight', 'book2'][(i * 3 + k) % 5], .13, .38 + (i * 5 % 3) * .04, .08, -30.5 + i * .173, y + .45 + k * .6, s * (halfW(-29.2, 14.8) - 1.02)); }
    as('Aquarium'); aquarium(y);
    // front room: sofas, and the island he is planning, as a model on a table
    as('Rug'); box(P, 'apCloth', 5, .04, 9, -23.6, y + .03, 0);
    { // his dining set, beside the aquarium: a round table laid for four
      as('Dining set'); const x = -23.7, z = -3.5, t = y + .8; cyl(P, 'apTrim', 1.75, 1.75, .025, x, y + .02, z, 24); cyl(P, 'gold', 1.6, 1.6, .03, x, y + .022, z, 24); cyl(P, 'apAccent', 1.54, 1.54, .035, x, y + .024, z, 24);
      cyl(P, 'apDark', .12, .2, .72, x, y + .4, z, 8); cyl(P, 'apDark', .5, .58, .08, x, y + .08, z, 10); cyl(P, 'apDark', 1.02, 1.02, .07, x, t - .03, z, 20); cyl(P, 'cloth', .98, .98, .03, x, t + .015, z, 20); cyl(P, 'apAccent', .42, .42, .012, x, t + .037, z, 16);
      for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + Math.PI / 4, b = new THREE.Matrix4().makeRotationY(a).setPosition(x + Math.sin(a) * 1.18, y, z + Math.cos(a) * 1.18); box(P, 'cushion', .5, .1, .48, 0, .49, 0, 0, 0, 0, b); box(P, 'apTrim', .54, .06, .52, 0, .41, 0, 0, 0, 0, b); box(P, 'cushion', .46, .58, .07, 0, .87, .235, 0, 0, 0, b); box(P, 'gold', .54, .07, .1, 0, 1.2, .235, 0, 0, 0, b); for (const q of [-.25, .25]) { box(P, 'apTrim', .05, .78, .06, q, .8, .235, 0, 0, 0, b); for (const k of [-.2, .22]) box(P, 'apTrim', .055, .39, .055, q * .9, .195, k, 0, 0, 0, b); }
        const p = (r, o = 0) => [x + Math.sin(a) * r + Math.cos(a) * o, z + Math.cos(a) * r - Math.sin(a) * o], [u, v] = p(.7), [g, h] = p(.5, .27), [f, e] = p(.7, -.24), [k, l] = p(.7, .22); cyl(P, 'gold', .19, .17, .012, u, t + .04, v, 14); cyl(P, 'house', .155, .12, .022, u, t + .058, v, 14); cyl(P, 'glass', .06, .025, .12, g, t + .19, h, 7); cyl(P, 'gold', .01, .045, .11, g, t + .08, h, 6); box(P, 'steel', .018, .012, .2, f, t + .04, e, a); box(P, 'steel', .018, .012, .2, k, t + .04, l, a); }
      cyl(P, 'gold', .05, .13, .2, x, t + .13, z, 7); beam(P, 'gold', V(x - .22, t + .22, z), V(x + .22, t + .22, z), .018, 5); for (const [q, h] of [[-.22, .16], [0, .24], [.22, .16]]) { cyl(P, 'cloth', .026, .026, h, x + q, t + .23 + h / 2, z, 6); ball(P, 'flame', .035, x + q, t + .27 + h, z, 1.6, 0); }
      cyl(P, 'apAccent', .09, .13, .2, x + .1, t + .13, z + .3, 8); for (let i = 0; i < 5; i++) ball(P, ['pink', 'coral2', 'leaf'][i % 3], .07, x + .1 + Math.cos(i * 1.26) * .08, t + .3 + i % 2 * .05, z + .3 + Math.sin(i * 1.26) * .08, 1, 0); }
    as('Sofas and low table'); for (const [x, r] of [[-25.7, -Math.PI / 2], [-21.6, Math.PI / 2]]) { const b = at(x, 3.8, r); box(P, 'apAccent', 2.6, .4, .95, 0, .32, 0, 0, 0, 0, b); box(P, 'apAccent', 2.6, .7, .25, 0, .8, .4, 0, .12, 0, b); for (const k of [-1.35, 1.35]) box(P, 'apTrim', .22, .7, .95, k, .4, 0, 0, 0, 0, b); } box(P, 'gold', .9, .08, 1.5, -23.6, y + .5, 3.8); box(P, 'apDark', .5, .46, .9, -23.6, y + .23, 3.8); ball(P, 'lamp', .16, -23.6, y + .7, 3.8);
    as('Chandelier'); for (const x of [-37.8, -23.6]) { const h = 14.7; beam(P, 'gold', V(x, T, 0), V(x, h, 0), .04, 4); const g = new THREE.TorusGeometry(.9, .06, 4, 14); g.rotateX(Math.PI / 2); g.translate(x, h, 0); put(P, 'gold', g); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3, X = x + .9 * Math.cos(a), Z = .9 * Math.sin(a); beam(P, 'gold', V(x, h + .5, 0), V(X, h, Z), .025, 4); cyl(P, 'cloth', .05, .05, .2, X, h + .14, Z, 5); ball(P, 'flame', .1, X, h + .35, Z, 1.4, 0); } }
  }

  /* ================= CHARLOTTE'S QUARTERS, the captain's cabin above Apollo's ================= */
  { const P = 'CharlotteQuarters', y = QUARTER + .05, T = POOP - .1;
    as('Floor', 'view'); floor(P, ['chFloorA', 'chFloorB'], 'S', -35, y, { inset: .3, plank: 1 }); floor(P, ['chDark', 'chDark'], 'S', -35.2, T, { inset: .3 });
    as('Walls', 'view'); skin(P, (j, cy) => cy < 16.95 ? 'chDark' : 'chWall', { x0: 'S', x1: -35.2, y0: y, y1: T, inset: .35, wins: chWin }); wall(P, 'chWall', -35.2, y, T, { inset: .3, face: -1 }); stern('chWall', y, T, capWin, .35, .3, P);
    as('Door'); box(P, 'chTrim', .08, 2.5, 1.6, -35.28, 17.3, 0); path(P, 'gold', [V(-35.3, y, -.85), V(-35.3, 18.6, -.85), V(-35.3, 18.6, .85), V(-35.3, y, .85)], .07, 4);
    as('Window frames'); for (const w of capWin) path(P, 'chAccent', w.map(([z, yy]) => V(Xs(yy) + .4, yy, z)), .08, 5); for (const s of [1, -1]) path(P, 'chAccent', hullPts(-44.6, -35.4, 16.95, s, .38), .05, 4);
    as('Ceiling beams'); for (const x of [-44, -41.6, -39, -36.4]) box(P, 'chTrim', .22, .22, halfW(x, 19.3) * 2 - 1, x, T - .1, 0);
    as('Round rug'); cyl(P, 'chTrim', 2.7, 2.7, .04, -40, y + .02, 0, 20); cyl(P, 'chLight', 2.4, 2.4, .045, -40, y + .022, 0, 20); cyl(P, 'chTrim', 2.2, 2.2, .05, -40, y + .024, 0, 20);
    // tarot desk: Charlotte sits with her back to the stern windows, Alex sits across from her
    as('Tarot desk'); const top = y + .82; box(P, 'wood', 1.35, .1, 2.9, -40, top - .05, 0); for (const k of [-1.15, 1.15]) { box(P, 'chDark', 1.15, .74, .5, -40, y + .37, k); for (const q of [.2, .46]) for (const f of [-1, 1]) { box(P, 'chTrim', .03, .2, .4, -40 + f * .58, y + q, k); ball(P, 'gold', .03, -40 + f * .61, y + q, k, 1, 0); } }
    box(P, 'chDark', 1.38, .012, 2.02, -40, top + .006, 0); for (const f of [-1, 1]) { box(P, 'chDark', .012, .34, 2.02, -40 + f * .685, top - .16, 0); box(P, 'gold', .02, .05, 2.04, -40 + f * .69, top - .32, 0); } for (const k of [-.98, .98]) box(P, 'gold', 1.38, .014, .03, -40, top + .007, k);
    const moon = (m, R, at, turn) => { const sh = new THREE.Shape(), a0 = .75; sh.absarc(0, 0, R, a0, Math.PI * 2 - a0, false); const cx = R * .42, cy = R * Math.sin(a0), rr = Math.hypot(R * Math.cos(a0) - cx, cy), b = Math.atan2(cy, R * Math.cos(a0) - cx); sh.absarc(cx, 0, rr, Math.PI * 2 - b, b, true); const g = new THREE.ExtrudeGeometry(sh, { depth: R * .14, bevelEnabled: false, curveSegments: 14 }); g.rotateY(turn); g.translate(...at); put(P, m, g); };
    const deskChair = named('Desk chairs', (x, turn, high, a, b) => { const m = new THREE.Matrix4().makeRotationY(turn).setPosition(x, y, 0); box(P, a, .62, .12, .6, 0, .5, 0, 0, 0, 0, m); box(P, b, .64, high, .1, 0, .5 + high / 2, .3, 0, 0, 0, m); box(P, a, .46, high - .3, .04, 0, .55 + high / 2, .24, 0, 0, 0, m); for (const i of [-1, 1]) for (const k of [-1, 1]) box(P, b, .07, .46, .07, i * .26, .23, k * .24, 0, 0, 0, m); });
    as('Desk chairs and moons'); deskChair(-41.35, -Math.PI / 2, 1.25, 'chAccent', 'chTrim'); moon('gold', .24, [-41.68, y + 1.98, 0], Math.PI / 2); deskChair(-38.6, Math.PI / 2, .75, 'book3', 'wood');
    moon('gold', .62, [Xs(18.2) + .42, 18.1, 0], Math.PI / 2); // crescent on the wall behind her
    // the rest of the deck face down, a fan of cards, candles
    as('Tarot deck'); for (let i = 0; i < 7; i++) box(P, i % 2 ? 'cloth' : 'chTrim', .3, .012, .22, -40.32, top + .02 + i * .012, .62, .06 * (i % 3) - .06);
    for (let i = 0; i < 6; i++) { const a = -.5 + i * .2; box(P, i % 2 ? 'chAccent' : 'chTrim', .3, .008, .2, -40.34 + Math.cos(a) * .1, top + .02 + i * .004, -.62 + a * .34, a * .7); }
    as('Candles'); for (const [x, z, h] of [[-40.3, -1.2, .3], [-40.05, -1.3, .2], [-40.3, 1.2, .24], [-40.05, 1.3, .34]]) { cyl(P, 'gold', .09, .1, .03, x, top + .015, z, 8); cyl(P, 'cloth', .05, .055, h, x, top + h / 2 + .02, z, 7); ball(P, 'flame', .045, x, top + h + .09, z, 1.7, 0); }
    // chart framed by the door, compass and spyglass on the chest
    as('Star chart'); box(P, 'gold', .05, 1.15, 1.65, -35.29, 17.75, 2.1); box(P, 'house', .06, 1, 1.5, -35.31, 17.75, 2.1); for (const [dy, dz, h, w] of [[.12, -.3, .4, .5], [-.2, .3, .3, .55], [.25, .42, .2, .25]]) box(P, 'book3', .07, h, w, -35.315, 17.75 + dy, 2.1 + dz);
    as('Compass'); { const z = -(halfW(-38.9, 16.4) - .8); cyl(P, 'gold', .12, .12, .07, -38.35, y + .84, z + .1, 10); }
    // bed under the port-side stern window
    as('Bed'); { const x = -43.2, z = 3.6; box(P, 'chDark', 3, .5, 2.3, x, y + .28, z); box(P, 'chAccent', 2.8, .3, 2.1, x + .05, y + .64, z); box(P, 'chLight', .7, .1, 2.14, x + .1, y + .78, z); for (const k of [-.5, .5]) pillow(P, 'cloth', .62, .34, .95, x - 1.08, y + .9, z + k, 0, 0, .14); box(P, 'chTrim', .16, 1.3, 2.4, x - 1.5, y + .8, z); box(P, 'chTrim', .14, .7, 2.4, x + 1.5, y + .5, z); }
    // dressing table and mirror, wardrobe, captain's coat and hat
    as('Dressing table'); { const x = -43.6, z = -3.6; box(P, 'wood', .8, .1, 2, x, y + .8, z); for (const k of [-.85, .85]) box(P, 'chDark', .7, .75, .25, x, y + .38, z + k); const g = new THREE.CylinderGeometry(.55, .55, .06, 16); g.rotateZ(Math.PI / 2); g.translate(x - .2, y + 1.5, z); put(P, 'steel', g); const t = new THREE.TorusGeometry(.57, .06, 5, 16); t.rotateY(Math.PI / 2); t.translate(x - .18, y + 1.5, z); put(P, 'gold', t); for (const k of [-.75, .75]) ball(P, 'lamp', .14, x, y + 1, z + k); cyl(P, 'chAccent', .34, .34, .14, x + .9, y + .5, z, 10); cyl(P, 'chDark', .1, .26, .44, x + .9, y + .22, z, 6); }
    as('Wardrobe'); box(P, 'chTrim', 1.1, 2.6, 1.8, -36, y + 1.3, 4.6); for (const k of [-.05, .05]) box(P, 'gold', .06, .4, .04, -36.58, y + 1.3, 4.6 + k); for (const k of [-.45, .45]) box(P, 'chWall', .04, 2.3, .8, -36.57, y + 1.3, 4.6 + k);
    as('Coat and hat'); { const x = -36.2, z = -3; cyl(P, 'gold', .05, .06, 1.9, x, y + .95, z, 6); cyl(P, 'gold', .3, .35, .06, x, y + .03, z, 8); cyl(P, 'chAccent', .22, .5, 1.1, x, y + 1.05, z, 8); cyl(P, 'gold', .23, .24, .08, x, y + 1.6, z, 8); cyl(P, 'chDark', .5, .5, .05, x, y + 1.9, z, 12); cyl(P, 'chDark', .22, .27, .25, x, y + 2.03, z, 10); cyl(P, 'gold', .28, .28, .06, x, y + 1.95, z, 10); }
    as('Chest and books'); box(P, 'wood', 1.6, .8, .6, -38.9, y + .4, -(halfW(-38.9, 16.4) - .8)); for (let i = 0; i < 7; i++) box(P, ['book1', 'book7', 'book3', 'chLight'][i % 4], .13, .4, .3, -39.5 + i * .16, y + 1, -(halfW(-38.9, 16.4) - .8));
    as('Hanging lamp'); beam(P, 'gold', V(-40, T, 0), V(-40, 18.7, 0), .04, 4); cyl(P, 'gold', .1, .42, .2, -40, 18.75, 0, 8); ball(P, 'lamp', .26, -40, 18.5, 0);
    for (const s of [1, -1]) { const p = side(-39, 18.3, s, .6); ball(P, 'lamp', .15, p.x, p.y, p.z); }
  }

  /* ================= MASTS, SAILS, RIGGING ================= */
  as('Masts and yards'); const sails = [], sail = (name, P, nu = 12, nv = 8) => { const pos = [], col = [], c = SAIL.map(h => new THREE.Color(h)), idx = []; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const { p, t } = P(i / nu, j / nv); pos.push(p.x, p.y, p.z); const f = clamp(t, 0, .999) * 3, k = f | 0, q = c[k].clone().lerp(c[k + 1], f - k); col.push(q.r, q.g, q.b); }
    for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i; idx.push(a, a + 1, a + nu + 2, a, a + nu + 2, a + nu + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx); g.computeVertexNormals(); sails.push([name, g]); };
  const square = (name, mx, y0, y1, w0, w1, t0, t1) => { const bulge = (y1 - y0) * .26; sail(name, (a, b) => { const y = lerp(y1, y0, b), s = a * 2 - 1, w = lerp(w1, w0, b), foot = b * b * (1 - s * s) * 1.1; return { p: V(mx + .55 + Math.sin(Math.PI * (b * .82 + .04)) * (1 - s * s * .75) * bulge, y + foot, s * w), t: lerp(t0, t1, b) }; });
    beam('Masts', 'mast', V(mx + .45, y1 + .12, -w1 - 1), V(mx + .45, y1 + .12, w1 + 1), .2, 6, .2); for (const s of [1, -1]) { ball('Masts', 'gold', .26, mx + .45, y1 + .12, s * (w1 + 1), 1, 0); beam('Rigging', 'rope', V(mx + .45, y1 + .12, s * w1), V(mx, y1 + 3.2, 0), .035, 3); } };
  const masts = [['Fore', 19, 13.4, 45, [[17.5, 27, 11.5, 10], [28.4, 36, 9.4, 7.4], [37.2, 42.6, 6.8, 5]]], ['Main', -4, KEEL + 5.6, 51, [[14.5, 27.5, 13, 11.6], [29, 39, 11, 8.6], [40.2, 47.6, 8, 5.8]]], ['Mizzen', -30, 7, 43, [[29.5, 36, 7.4, 6], [37, 41.2, 5.5, 4]]]];
  for (const [n, x, y0, y1, list] of masts) { const mid = y0 + (y1 - y0) * .6; beam('Masts', 'mast', V(x, n === 'Fore' ? 10.3 : y0, 0), V(x, mid, 0), .58, 10, .42); beam('Masts', 'mast', V(x, mid - 1.2, 0), V(x, y1, 0), .32, 8, .14); for (const y of [mid - 1.2, mid, list[0][1] + .8]) cyl('Masts', 'gold', .55, .55, .22, x, y, 0, 10); ball('Masts', 'gold', .35, x, y1, 0);
    list.forEach((s, i) => { const N = masts[1][4][0][0], T = 47.6; square(`${n} sail ${i + 1}`, x, s[0], s[1], s[2], s[3], (T - s[1]) / (T - N), (T - s[0]) / (T - N)); });
    const nest = list[0][1] + 1.1; cyl('Masts', 'castleA', 1.5, 1.05, .9, x, nest + .4, 0, 10); { const g = new THREE.TorusGeometry(1.5, .09, 4, 10); g.rotateX(Math.PI / 2); g.translate(x, nest + .86, 0); put('Masts', 'pink', g); }
    sail(n + ' pennant', (a, b) => { const l = 6.5; return { p: V(x + a * l, y1 - .6 - b * 1.5 * (1 - a * .85) - a * .3, Math.sin(a * 7 + x) * .45 * a), t: .2 + a * .5 }; }, 10, 2);
    // shrouds and ratlines
    const deck = n === 'Mizzen' ? qTop : waistTop; for (const s of [1, -1]) { const topP = V(x - .3, nest - .2, s * .6), feet = [-3.2, -1.9, -.6, .7].map(d => side(x + d - 1.2, deck(x + d - 1.2), s, -.15)); feet.forEach(f => { beam('Rigging', 'rope', f, topP, .05, 4); ball('Rigging', 'gold', .16, f.x, f.y + .15, f.z, 1, 0); }); for (let k = 1; k < 20; k++) { const t = k / 21; beam('Rigging', 'rope', feet[0].clone().lerp(topP, t), feet[3].clone().lerp(topP, t), .028, 3); } beam('Rigging', 'rope', V(x, y1 - 1, 0), V(x - .2, nest + .8, s * 1.4), .04, 3); } }
  // spanker on the mizzen
  { const tack = V(-30.7, 20.2, 0), throat = V(-30.7, 28, 0), clew = V(-45, 21.4, 0), peak = V(-41, 33, 0); beam('Masts', 'mast', V(-30, 20, 0), V(-46, 21.2, 0), .2, 6, .14); beam('Masts', 'mast', V(-30, 27.8, 0), V(-41.8, 33.6, 0), .18, 6, .12); sail('Spanker', (a, b) => { const p = throat.clone().lerp(peak, a).lerp(tack.clone().lerp(clew, a), b); p.z += Math.sin(Math.PI * a) * Math.sin(Math.PI * (b * .8 + .1)) * 1.6; return { p, t: .35 + b * .6 }; }); }
  // ---- control ropes: everything the crew hauls on to work the sails ----
  as('Pin racks'); { const P = 'ControlRopes', run = (...pts) => path(P, 'line', pts, .045, 4), block = p => ball(P, 'gold', .17, p.x, p.y, p.z, 1.3, 0);
    // where a rope is made fast: a pin with the spare rope coiled on it
    const pin = (x, y, z, turn = 0) => { cyl(P, 'gold', .05, .05, .5, x, y + .1, z, 5); const g = new THREE.TorusGeometry(.17, .05, 4, 10); g.scale(1, 1.45, 1); g.rotateY(turn); g.translate(x, y - .25, z); put(P, 'line', g); };
    const toRail = (from, x, s, top) => { const q = side(x, top(x), s, .12); q.y += .1; run(from, q); pin(q.x, q.y, q.z - s * .12); };
    const waist = x => x < -20 ? qTop(x) : x > 29 ? focTop(x) : waistTop(x), yard = (m, i, s) => V(m[1] + .45, m[4][i][1] + .12, s * (m[4][i][3] + .9)), clew = (m, i, s) => { const [y0, y1, w] = m[4][i]; return V(m[1] + .55 + Math.sin(Math.PI * .86) * .25 * (y1 - y0) * .26, y0, s * w); };
    // rack of pins at the foot of each mast
    const foot = { Fore: 13.52, Main: 7, Mizzen: 16 }, fall = {};
    for (const [n, x] of masts) { const y = foot[n]; for (const s of [1, -1]) { box(P, 'wood', 2, .14, .2, x, y + 1, s * 1.15); for (const k of [-.85, .85]) box(P, 'wood', .14, 1, .14, x + k, y + .5, s * 1.15); } let c = { 1: 0, '-1': 0 };
      fall[n] = (top, s) => { const px = x - .75 + .3 * (c[s]++ % 6); run(top, V(px, y + 1.1, s * 1.15)); pin(px, y + 1.05, s * 1.15); }; }
    for (const m of masts) { const [n, x, , , list] = m; for (const s of [1, -1]) list.forEach((q, i) => { const c = clew(m, i, s), arm = yard(m, i, s); block(c); block(arm);
      // sheets pull the bottom corners down; clewlines pull them back up to furl the sail
      if (i) { const under = yard(m, i - 1, s), near = V(under.x - .1, under.y - .25, s * .9); run(c, under, near); fall[n](near, s); }
      else if (n === 'Mizzen') toRail(c, -33, s, qTop);
      else { toRail(c, x - 8, s, waist); toRail(c, x + 7.5, s, waist); }
      const up = V(x + .2, q[1] - .1, s * .8); run(c, up); if (i < 2) fall[n](up, s);
      // braces swing the yard round to the wind
      if (n === 'Fore') { if (i) run(arm, V(-3.5, [0, 39.6, 48.4][i], s * .3)); else toRail(arm, 9, s, waist); }
      if (n === 'Main') { if (i) run(arm, V(-29.6, [0, 36.6, 41.8][i], s * .25)); else toRail(arm, -24.5, s, waist); }
      if (n === 'Mizzen') run(arm, V(-4.4, [28.3, 39.6][i], s * .35)); }); }
    for (const [n, tops] of [['Main', [28.3, 39.6]], ['Mizzen', [36.6]]]) for (const y of tops) for (const s of [1, -1]) { const x = n === 'Main' ? -4.3 : -30.3; block(V(x, y, s * .4)); fall[n](V(x, y, s * .4), s); }
    // buntlines run down the face of each square sail and gather it up to the yard
    for (const [, x, , , list] of masts) for (const [y0, y1, w0, w1] of list) for (const a of [.22, .41, .59, .78]) { const pts = []; for (let k = 0; k <= 8; k++) { const b = k / 8, h = a * 2 - 1; pts.push(V(x + .63 + Math.sin(Math.PI * (b * .82 + .04)) * (1 - h * h * .75) * (y1 - y0) * .26, lerp(y1, y0, b) + b * b * (1 - h * h) * 1.1, h * lerp(w1, w0, b))); } path(P, 'rope', pts, .03, 3); }
    // spanker: sheet and topping lift on the boom, guys on the gaff
    const boom = V(-45, 21.1, 0), peak = V(-41.6, 33.5, 0); block(boom); block(peak); run(boom, V(-30, 41.6, 0)); for (const s of [1, -1]) { for (const [a, x] of [[boom, -42.5], [peak, -39.5]]) { const q = side(x, POOP, s, .1); q.y += 1.1; run(a, q); pin(q.x, q.y, q.z - s * .1); } }
    // jib sheets, one each side
    const A = V(41, 10.6, 0), B = V(60, 18.5, 0); [[.95, 38], [.68, 35], [.42, 32]].forEach(([k, x], i) => { const f = A.clone().lerp(B, k), c = V(f.x - 14.5 + i * 2.6, f.y + 1.8 - i * .4, 0); block(c); for (const s of [1, -1]) toRail(c, x, s, focTop); });
  }
  // bowsprit, jibs, stays
  const sprit = V(60, 18.5, 0), root = V(41, 10.6, 0); beam('Masts', 'mast', root, sprit, .46, 8, .16); ball('Masts', 'gold', .3, 60, 18.5, 0); for (const k of [.35, .6]) { const p = root.clone().lerp(sprit, k); cyl('Masts', 'gold', .5, .5, .3, p.x, p.y, 0, 8); }
  [[.95, 41, .1, .95], [.68, 34, .2, 1], [.42, 27.5, .3, 1]].forEach(([k, h, t0, t1], i) => { const foot = root.clone().lerp(sprit, k), head = V(19.6, h, 0), clew = V(foot.x - 14.5 + i * 2.6, foot.y + 1.8 - i * .4, 0), hd = foot.clone().lerp(head, .74); beam('Rigging', 'rope', foot, head, .05, 4); sail('Jib ' + (i + 1), (a, b) => { const A = hd.clone().lerp(foot, b), B = hd.clone().lerp(clew, b), p = A.lerp(B, a); p.z += Math.sin(Math.PI * a) * Math.sin(Math.PI * b * .85) * 1.7; return { p, t: lerp(t0, t1, b) }; }); });
  beam('Rigging', 'rope', V(19, 44, 0), sprit, .05, 4); for (const [a, b] of [[V(-4, 50, 0), V(19, 36.5, 0)], [V(-4, 38, 0), V(19, 27, 0)], [V(-30, 42, 0), V(-4, 28.5, 0)], [V(-41.8, 33.6, 0), V(-30, 41.5, 0)], [sprit, V(43.6, 2.4, 0)], [root.clone().lerp(sprit, .6), V(44.4, 5, 0)]]) beam('Rigging', 'rope', a, b, .05, 4);
  for (const s of [1, -1]) beam('Rigging', 'rope', sprit, side(40, 10.8, s), .04, 4);
  // figurehead: the setting sun
  as('Figurehead sun'); sun('Figurehead', new THREE.Matrix4().compose(V(46.5, 9.2, 0), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI / 2, 0)), V(1, 1, 1)), 2.2); beam('Figurehead', 'gold', V(44.2, 6, 0), V(46.6, 9.3, 0), .3, 6, .45); for (const s of [1, -1]) path('Figurehead', 'gold', [V(46.3, 9.2, s * .4), V(44.2, 9.1, s * 1), side(41.5, 8.6, s, -.1), side(38.5, 8.2, s, -.1)], .14, 5);
  // anchors
  as('Anchors'); for (const s of [1, -1]) { const p = side(37.6, 6, s, -.35); beam('Rigging', 'rope', V(p.x, 9.6, side(37.6, 9.6, s, -.1).z), V(p.x, 6, p.z), .07, 4); beam('Hull', 'gold', V(p.x, 6.4, p.z), V(p.x, 3.9, p.z), .12, 5); path('Hull', 'gold', [V(p.x - 1, 4.9, p.z), V(p.x - .6, 4.1, p.z), V(p.x, 3.8, p.z), V(p.x + .6, 4.1, p.z), V(p.x + 1, 4.9, p.z)], .12, 5); beam('Hull', 'trim', V(p.x - .7, 6, p.z), V(p.x + .7, 6, p.z), .1, 4); }

  /* ================= LIFEBOATS ================= */
  as('Lifeboat'); for (const s of [1, -1]) [10.6, 16.6, 22.4].forEach(x => { const P = 'Lifeboats', cz = s * (halfW(x, 9) + .15), cy = 9.9, L = 2.4, o = [], c = [], S = 10, W = t => 1 * Math.sqrt(Math.max(0, 1 - t ** 4)) + .02; const pt = (t, a) => V(x + t * L, cy + (1 - Math.sin(a)) * 1.3 - 1.3 + t * t * .25, cz + Math.cos(a) * W(t));
    for (let i = 0; i < S; i++) { const t0 = i / S * 2 - 1, t1 = (i + 1) / S * 2 - 1; for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI, b = (k + 1) / 6 * Math.PI; quad(o, pt(t0, a), pt(t1, a), pt(t1, b), pt(t0, b)); } quad(c, pt(t0, 0).setY(cy + .05 + t0 * t0 * .25), pt(t1, 0).setY(cy + .05 + t1 * t1 * .25), V(x + t1 * L, cy + .45, cz), V(x + t0 * L, cy + .45, cz)); quad(c, pt(t0, Math.PI), pt(t1, Math.PI), V(x + t1 * L, cy + .45, cz), V(x + t0 * L, cy + .45, cz)); }
    tris(P, 'boat', o); tris(P, 'cushion', c); for (const k of [-1.7, 1.7]) { const w = s * (halfW(x + k, 7) - .3); path(P, 'trim', [V(x + k, 7, w), V(x + k, 11.2, w), V(x + k, 11.9, cz - s * .4), V(x + k, 11.8, cz)], .1, 5); beam(P, 'rope', V(x + k, 11.8, cz), V(x + k, 10.1, cz), .035, 3); } });

  /* ---- put it together: one named group per part, one mesh per colour ---- */
  const mats = {}, mat = n => mats[n] ||= (() => { const m = new THREE.MeshStandardMaterial({ name: n, roughness: .9, side: THREE.DoubleSide });
    if (n === 'fish') { m.vertexColors = true; return m; }
    if (n === 'tankWater') { m.color.set('#1a8fc4'); m.emissive.set('#0a6fa8'); m.transparent = true; m.opacity = .2; m.depthWrite = false; return m; }
    if (n === 'sail') { m.vertexColors = true; return m; }
    if (n === 'glass') { m.color.set('#9feaff'); m.transparent = true; m.opacity = .22; m.depthWrite = false; m.roughness = .1; return m; }
    if (n === 'lampGold') { m.color.set('#ffc46a'); m.emissive.set('#ff9f5a'); m.emissiveIntensity = .5; return m; }
    if (GLOW[n]) { m.color.set(GLOW[n]); m.emissive.set(GLOW[n]); return m; }
    if (!PAINT[n]) throw new Error('No paint called ' + n); m.color.set(PAINT[n]); return m; })();
  // painted objects: one mesh each, wearing their box of the sheet. Anything the sheet has no box for keeps its flat colours
  const worn = {}; for (const sheet in coats) for (const l in coats[sheet]) { const all = coats[sheet][l], paint = mats['paint ' + sheet] ||= new THREE.MeshStandardMaterial({ name: 'paint', map: painted[sheet], roughness: .9, side: THREE.DoubleSide }), made = dress(sheet, l, all.map(c => c[1]), paint, all.map(c => c[3])); if (made) for (const part in made) { made[part].userData.sheet = sheet; (worn[part] ||= []).push(made[part]); bins[part] ||= {}; } else for (const [mat, , g, part] of all) ((bins[part] ||= {})[mat] ||= []).push(g); }
  const ship = new THREE.Group(); ship.name = 'The_Sunset';
  for (const part in bins) { const g = new THREE.Group(); g.name = part; for (const m in bins[part]) { const mesh = new THREE.Mesh(mergeVertices(mergeGeometries(bins[part][m]), 1e-4), mat(m)); mesh.name = `${part}_${m}`; g.add(mesh); } for (const m of worn[part] || []) g.add(m); ship.add(g); }
  const SP = 'masts-and-sails', sailPiece = g => { const q = g.toNonIndexed(), c = q.attributes.color, p = piece('sail', 'net', q); if (c) p.tint = Float32Array.from(c.array); return p; };
  const sg = new THREE.Group(); sg.name = 'Sails'; for (const [n, g] of sails) { const l = 'Sail - ' + n; if (globalThis.UVLOG) globalThis.UVLOG.push({ sheet: SP, label: l, ...sailPiece(g) }); const m = (painted[SP] && dress(SP, l, [sailPiece(g)], mats['paint sail'] ||= new THREE.MeshStandardMaterial({ name: 'paintsail', map: painted[SP], side: THREE.DoubleSide }))) || new THREE.Mesh(g, mat('sail')); m.name = n.replace(/ /g, '_'); sg.add(m); } ship.add(sg);
  const fg = new THREE.Group(); fg.name = 'AquariumFish'; fishes.forEach(([g, w], i) => { const FS = 'apollos-quarters', l = 'Fish ' + (i % 4 + 1), fp = () => { const q = g.index ? g.toNonIndexed() : g, p = piece('fish', 'net', q); p.tint = Float32Array.from(q.attributes.color.array); return p; }; if (globalThis.UVLOG) globalThis.UVLOG.push({ sheet: FS, label: l, once: i < 4, ...fp() }); const m = (painted[FS] && dress(FS, l, [fp()], mats['paint ' + FS] ||= new THREE.MeshStandardMaterial({ name: 'paint', map: painted[FS], side: THREE.DoubleSide }))) || new THREE.Mesh(g, mat('fish')); m.name = 'Fish_' + (i + 1); m.userData.swim = w; swimTo(m, 0); fg.add(m); }); ship.add(fg);
  // the five face-up cards, one mesh each, in Charlotte's quarters
  const spread = new THREE.Group(); spread.name = 'TarotCards'; CARDS.forEach((n, i) => { const g = new THREE.PlaneGeometry(.27, .376); g.rotateX(-Math.PI / 2); g.rotateY(Math.PI / 2 + [.05, -.03, 0, .03, -.05][i]); g.translate(-39.78 - (i === 2 ? .05 : 0), QUARTER + .05 + .82 + .022, (2 - i) * .325);
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ name: 'card', color: cards[n] ? '#ffffff' : PAINT.chTrim, map: cards[n] || null, roughness: .8, side: THREE.DoubleSide, alphaTest: .5 })); m.name = 'Card_' + n[0].toUpperCase() + n.slice(1); spread.add(m); }); ship.add(spread);
  return ship;
}
