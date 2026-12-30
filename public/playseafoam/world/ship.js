// The outside of the Sunset: hull, decks, masts, sails and boats. This is always loaded.
// The rooms are in rooms/, one file each, and are fetched and built when Alex is near them. See SECTIONS in sections.js.
import * as THREE from 'three';
import { SAIL, KEEL, MAIN, QUARTER, POOP, APOLLO, FOC, V, lerp, clamp, Xs, Xb, halfW, toolbox } from './ship-kit.js';
import { dress, piece } from './paint.js';
export default function outside(T) {
  const { as, put, tris, quad, quads, box, pillow, cyl, ball, beam, path, edges, side, skin, glaze, floor, wall, rail, stairs, hullPts, sun, stern, mat, mats, extra, painted, dinWin, libWin, chWin, portWin, sternWin, apWin, capWin, lowWin, SKY, STAIR, DOWN, H, frontWin, front } = T;
  /* ================= HULL ================= */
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
  const D = ['deckA', 'deckB'];
  as('Deck planks', 'view'); floor('Decks', D, -20, 'B', MAIN, { holes: [...SKY, STAIR, DOWN] });
  floor('Decks', D, 'S', -20, QUARTER); floor('Decks', D, 'S', -35, POOP); floor('Decks', D, 29, 'B', FOC);
  as('Bosun store door'); wall('Decks', 'castleB', 29, 7, FOC); for (const s of [1, -1]) { box('Decks', 'wood', .1, 2, .72, 28.95, 8.02, s * .37); box('Decks', 'gold', .12, .06, .6, 28.93, 7.5, s * .37); box('Decks', 'gold', .12, .06, .6, 28.93, 8.6, s * .37); } path('Decks', 'gold', [V(28.92, 7, -.76), V(28.92, 9.08, -.76), V(28.92, 9.08, .76), V(28.92, 7, .76)], .08, 4); // the bosun's store, kept shut
  as('Stern front wall', 'view'); 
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
  const SP = 'masts-and-sails', sailPiece = g => { const q = g.toNonIndexed(), c = q.attributes.color, p = piece('sail', 'net', q); if (c) p.tint = Float32Array.from(c.array); return p; };
  const sg = new THREE.Group(); sg.name = 'Sails'; for (const [n, g] of sails) { const l = 'Sail - ' + n; if (globalThis.UVLOG) globalThis.UVLOG.push({ sheet: SP, label: l, ...sailPiece(g) }); const m = (painted[SP] && dress(SP, l, [sailPiece(g)], mats['paint sail'] ||= new THREE.MeshStandardMaterial({ name: 'paintsail', map: painted[SP], side: THREE.DoubleSide }))) || new THREE.Mesh(g, mat('sail')); m.name = n.replace(/ /g, '_'); sg.add(m); } extra.push(sg);
}

// The whole ship at once, for tools and exports. The game itself loads it in sections.
export async function buildShip(options = {}) {
  const ship = new THREE.Group(), rooms = await Promise.all(['below', 'lobby', 'crew', 'dining', 'kitchen', 'library', 'apollo', 'charlotte'].map(n => import(`./rooms/${n}.js`)));
  ship.name = 'The_Sunset'; for (const build of [outside, ...rooms.map(m => m.default)]) { const T = toolbox(options), run = build(T); if (run) while (!run.next().done); const work = T.finish(); let r; do r = work.next(); while (!r.done); ship.add(...Object.values(r.value)); }
  return ship;
}
export { PAINT, GLOW, SAIL, CARDS, halfW, swimTo, toolbox } from './ship-kit.js';
