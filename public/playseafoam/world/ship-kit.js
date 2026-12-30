// The Sunset, built from code. 1 unit = 1 metre. Bow points to +x, up is +y, waterline is y = 0.
// This file holds the colours, the sizes and the building tools. ship.js builds the outside; each room is its own file in rooms/.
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

export const KEEL = -4.5, MAIN = 7, QUARTER = 16, POOP = 19.6, APOLLO = 11.7, FOC = 10;
export const V = (x, y, z) => new THREE.Vector3(x, y, z), lerp = (a, b, t) => a + (b - a) * t, clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const dice = s => () => (s = (s * 16807) % 2147483647) / 2147483647;

/* ---- hull shape ---- */
export const Xs = y => y > 2 ? -43 - .22 * (y - 2) : -43 + (2 - y) * .9;           // stern line
export const Xb = y => y < 8 ? 45 - .1 * (8 - y) ** 1.7 : 45 + .5 * (y - 8);        // bow line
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
// One toolbox per section: build things with it, then finish() turns them into meshes.
export function toolbox({ cards = {}, painted = {} } = {}) {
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
  const hullPts = (x0, x1, y, s, inset) => edges(x0, x1, 2, []).map(x => side(x, y, s, inset));
  function sun(part, m4, r) { // half sun and rays, the ship's emblem, drawn facing +z then placed by m4
    const g = new THREE.CylinderGeometry(r * .52, r * .58, .28, 18, 1, false, -Math.PI / 2, Math.PI); g.rotateX(Math.PI / 2); g.rotateZ(Math.PI); g.applyMatrix4(m4);
    g.computeBoundingBox(); put(part, 'lampGold', g);
    for (let i = 0; i < 9; i++) { const a = i / 8 * Math.PI, l = i % 2 ? r * .8 : r, w = .1; const p = (rr, aa, z) => V(Math.cos(aa) * rr, Math.sin(aa) * rr, z).applyMatrix4(m4);
      const A = p(r * .64, a - w, 0), B = p(r * .64, a + w, 0), T = p(l * 1.15, a, 0), C = p(r * .68, a, .22); const o = []; for (const q of [A, T, C, T, B, C, A, C, B, A, B, T]) o.push(q.x, q.y, q.z); tris(part, 'gold', o); }
  }

  /* ---- openings that the outside and the rooms have to agree on ---- */
  const KIT = [1, -1].flatMap(s => [[2.6, 4, 1, 3.4], [4.5, 6, 2.05, 3.2]].map(([a, b, y0, y1]) => ({ z0: Math.min(s * a, s * b), z1: Math.max(s * a, s * b), y0, y1 }))); // doors and serving hatches, dining hall to kitchen
  const DIN = { x0: -18, x1: 16 }, dinWin = [], libWin = [], chWin = [{ x0: -41.2, x1: -39.8, y0: 17, y1: 18.7 }, { x0: -38.2, x1: -36.8, y0: 17, y1: 18.7 }];
  for (let i = 0; i < 9; i++) dinWin.push({ x0: -16.8 + i * 3.7, x1: -14.6 + i * 3.7, y0: 2.6, y1: 5.6 });
  for (const x of [-38.5, -33, -27.5]) libWin.push({ x0: x - .8, x1: x + .8, y0: 8.7, y1: 10.8 }); // library, between the bookcases
  for (const x of [-38.5, -32, -23.6]) libWin.push({ x0: x - .8, x1: x + .8, y0: 12.5, y1: 15 }); // Apollo's, clear of the wall between his two rooms
  // two round portholes for every cabin, set evenly either side of the middle so no wall cuts through one
  const portWin = []; for (const [a, b] of [[-40, -18.3], [16.3, 38]]) for (let i = 0; i < 5; i++) for (const q of [-1.05, 1.05]) for (const [y, r] of [[5.1, .5], [2.5, .42]]) { const x = lerp(a, b, (i + .5) / 5) + q; if (x < 36 || y > 3) portWin.push({ x, y, r, x0: x - r, x1: x + r, y0: y - r, y1: y + r }); }
  const arch = (cx, y0, w, h) => { const r = w / 2, p = [[cx - r, y0]], n = 12; for (let i = 0; i <= n; i++) { const a = Math.PI - i / n * Math.PI; p.push([cx + r * Math.cos(a), y0 + h - r + r * Math.sin(a)]); } p.push([cx + r, y0]); return p; };
  const sternWin = [arch(0, 7.95, 4.4, 3.15), arch(-4.3, 8.1, 1.9, 2.7), arch(4.3, 8.1, 1.9, 2.7)], apWin = [arch(0, 12.6, 4.4, 2.9), arch(-4.3, 12.7, 1.9, 2.5), arch(4.3, 12.7, 1.9, 2.5)], capWin = [arch(-3.6, 17, 1.7, 2), arch(3.6, 17, 1.7, 2)], lowWin = [-4.6, -2.3, 0, 2.3, 4.6].map(z => arch(z, 3.6, 1.3, 2));
  const stern = (mat, y0, y1, holes, off, inset = 0, part = 'Hull') => { const sh = new THREE.Shape(), ys = edges(y0, y1, 1, []); ys.forEach((y, i) => sh[i ? 'lineTo' : 'moveTo'](-(halfW(Xs(y), y) - inset), y)); [...ys].reverse().forEach(y => sh.lineTo(halfW(Xs(y), y) - inset, y));
    for (const h of holes) sh.holes.push(new THREE.Path(h.map(p => new THREE.Vector2(...p)))); const g = new THREE.ShapeGeometry(sh), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, Xs(p.getY(i)) + off, p.getY(i), p.getX(i)); put(part, mat, g); };
  const frontWin = [-3.9, 2.1].map(z => ({ z0: z, z1: z + 1.8, y0: 12.6, y1: 14.7 })), front = [{ z0: -1.5, z1: 1.5, y0: 7, y1: 10.4 }, { z0: -.9, z1: .9, y0: APOLLO, y1: 14.4 }, ...frontWin]; // doors and windows in the stern's front wall
  const SKY = [{ x0: -14, x1: -7, z0: -1.8, z1: 1.8 }, { x0: -1, x1: 5, z0: -1.8, z1: 1.8 }], STAIR = { x0: 10.5, x1: 15.2, z0: -1.4, z1: 1.4 }, DOWN = { x0: 17.6, x1: 20.6, z0: -1, z1: 1 }; // openings over the two staircases in the entrance hall
  const H = { x0: 8, x1: 23.4 };

  /* ---- put it together: one named group per part, one mesh per colour. A step at a time, so the game can spread the work out. ---- */
  const mats = {}, mat = n => mats[n] ||= (() => { const m = new THREE.MeshStandardMaterial({ name: n, roughness: .9, side: THREE.DoubleSide });
    if (n === 'fish') { m.vertexColors = true; return m; }
    if (n === 'tankWater') { m.color.set('#1a8fc4'); m.emissive.set('#0a6fa8'); m.transparent = true; m.opacity = .2; m.depthWrite = false; return m; }
    if (n === 'sail') { m.vertexColors = true; return m; }
    if (n === 'glass') { m.color.set('#9feaff'); m.transparent = true; m.opacity = .22; m.depthWrite = false; m.roughness = .1; return m; }
    if (n === 'lampGold') { m.color.set('#ffc46a'); m.emissive.set('#ff9f5a'); m.emissiveIntensity = .5; return m; }
    if (GLOW[n]) { m.color.set(GLOW[n]); m.emissive.set(GLOW[n]); return m; }
    if (!PAINT[n]) throw new Error('No paint called ' + n); m.color.set(PAINT[n]); return m; })();
  const extra = []; // ready-made groups
  function* finish() {
    const worn = {}; for (const sheet in coats) for (const l in coats[sheet]) { const all = coats[sheet][l], paint = mats['paint ' + sheet] ||= new THREE.MeshStandardMaterial({ name: 'paint', map: painted[sheet], roughness: .9, side: THREE.DoubleSide }), made = dress(sheet, l, all.map(c => c[1]), paint, all.map(c => c[3])); if (made) for (const part in made) { made[part].userData.sheet = sheet; (worn[part] ||= []).push(made[part]); bins[part] ||= {}; } else for (const [mat, , g, part] of all) ((bins[part] ||= {})[mat] ||= []).push(g); }
    const made = {};
    for (const part in bins) { const g = made[part] = new THREE.Group(); g.name = part; for (const m in bins[part]) { const mesh = new THREE.Mesh(mergeVertices(mergeGeometries(bins[part][m]), 1e-4), mat(m)); mesh.name = `${part}_${m}`; g.add(mesh); delete bins[part][m]; yield; } for (const m of worn[part] || []) g.add(m); }
    for (const g of extra) made[g.name] = g;
    return made;
  }
  return { as, named, put, tris, quad, quads, box, pillow, cyl, ball, beam, path, edges, side, skin, glaze, floor, wall, rail, stairs, hullPts, sun, arch, stern, mat, mats, extra, painted, cards, KIT, DIN, dinWin, libWin, chWin, portWin, sternWin, apWin, capWin, lowWin, SKY, STAIR, DOWN, H, shaved, frontWin, front, finish };
}
