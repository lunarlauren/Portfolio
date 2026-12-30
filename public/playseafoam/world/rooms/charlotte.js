// Charlotte's quarters and the tarot spread.
import * as THREE from 'three';
import { PAINT, CARDS, QUARTER, POOP, V, Xs, halfW } from '../ship-kit.js';
// The yields are breathing points: the game can build this room a little at a time while Alex walks.
export default function* build(T) {
  const { as, named, put, box, pillow, cyl, ball, beam, path, side, skin, floor, wall, hullPts, stern, extra, cards, chWin, capWin } = T;
  /* ================= CHARLOTTE'S QUARTERS, the captain's cabin above Apollo's ================= */
  { const P = 'CharlotteQuarters', y = QUARTER + .05, T = POOP - .1;
    yield; as('Floor', 'view'); floor(P, ['chFloorA', 'chFloorB'], 'S', -35, y, { inset: .3, plank: 1 }); floor(P, ['chDark', 'chDark'], 'S', -35.2, T, { inset: .3 });
    yield; as('Walls', 'view'); skin(P, (j, cy) => cy < 16.95 ? 'chDark' : 'chWall', { x0: 'S', x1: -35.2, y0: y, y1: T, inset: .35, wins: chWin }); wall(P, 'chWall', -35.2, y, T, { inset: .3, face: -1 }); stern('chWall', y, T, capWin, .35, .3, P);
    yield; as('Door'); box(P, 'chTrim', .08, 2.5, 1.6, -35.28, 17.3, 0); path(P, 'gold', [V(-35.3, y, -.85), V(-35.3, 18.6, -.85), V(-35.3, 18.6, .85), V(-35.3, y, .85)], .07, 4);
    yield; as('Window frames'); for (const w of capWin) path(P, 'chAccent', w.map(([z, yy]) => V(Xs(yy) + .4, yy, z)), .08, 5); for (const s of [1, -1]) path(P, 'chAccent', hullPts(-44.6, -35.4, 16.95, s, .38), .05, 4);
    yield; as('Ceiling beams'); for (const x of [-44, -41.6, -39, -36.4]) box(P, 'chTrim', .22, .22, halfW(x, 19.3) * 2 - 1, x, T - .1, 0);
    yield; as('Round rug'); cyl(P, 'chTrim', 2.7, 2.7, .04, -40, y + .02, 0, 20); cyl(P, 'chLight', 2.4, 2.4, .045, -40, y + .022, 0, 20); cyl(P, 'chTrim', 2.2, 2.2, .05, -40, y + .024, 0, 20);
    // tarot desk: Charlotte sits with her back to the stern windows, Alex sits across from her
    yield; as('Tarot desk'); const top = y + .82; box(P, 'wood', 1.35, .1, 2.9, -40, top - .05, 0); for (const k of [-1.15, 1.15]) { box(P, 'chDark', 1.15, .74, .5, -40, y + .37, k); for (const q of [.2, .46]) for (const f of [-1, 1]) { box(P, 'chTrim', .03, .2, .4, -40 + f * .58, y + q, k); ball(P, 'gold', .03, -40 + f * .61, y + q, k, 1, 0); } }
    box(P, 'chDark', 1.38, .012, 2.02, -40, top + .006, 0); for (const f of [-1, 1]) { box(P, 'chDark', .012, .34, 2.02, -40 + f * .685, top - .16, 0); box(P, 'gold', .02, .05, 2.04, -40 + f * .69, top - .32, 0); } for (const k of [-.98, .98]) box(P, 'gold', 1.38, .014, .03, -40, top + .007, k);
    const moon = (m, R, at, turn) => { const sh = new THREE.Shape(), a0 = .75; sh.absarc(0, 0, R, a0, Math.PI * 2 - a0, false); const cx = R * .42, cy = R * Math.sin(a0), rr = Math.hypot(R * Math.cos(a0) - cx, cy), b = Math.atan2(cy, R * Math.cos(a0) - cx); sh.absarc(cx, 0, rr, Math.PI * 2 - b, b, true); const g = new THREE.ExtrudeGeometry(sh, { depth: R * .14, bevelEnabled: false, curveSegments: 14 }); g.rotateY(turn); g.translate(...at); put(P, m, g); };
    const deskChair = named('Desk chairs', (x, turn, high, a, b) => { const m = new THREE.Matrix4().makeRotationY(turn).setPosition(x, y, 0); box(P, a, .62, .12, .6, 0, .5, 0, 0, 0, 0, m); box(P, b, .64, high, .1, 0, .5 + high / 2, .3, 0, 0, 0, m); box(P, a, .46, high - .3, .04, 0, .55 + high / 2, .24, 0, 0, 0, m); for (const i of [-1, 1]) for (const k of [-1, 1]) box(P, b, .07, .46, .07, i * .26, .23, k * .24, 0, 0, 0, m); });
    yield; as('Desk chairs and moons'); deskChair(-41.35, -Math.PI / 2, 1.25, 'chAccent', 'chTrim'); moon('gold', .24, [-41.68, y + 1.98, 0], Math.PI / 2); deskChair(-38.6, Math.PI / 2, .75, 'book3', 'wood');
    moon('gold', .62, [Xs(18.2) + .42, 18.1, 0], Math.PI / 2); // crescent on the wall behind her
    // the rest of the deck face down, a fan of cards, candles
    yield; as('Tarot deck'); for (let i = 0; i < 7; i++) box(P, i % 2 ? 'cloth' : 'chTrim', .3, .012, .22, -40.32, top + .02 + i * .012, .62, .06 * (i % 3) - .06);
    for (let i = 0; i < 6; i++) { const a = -.5 + i * .2; box(P, i % 2 ? 'chAccent' : 'chTrim', .3, .008, .2, -40.34 + Math.cos(a) * .1, top + .02 + i * .004, -.62 + a * .34, a * .7); }
    yield; as('Candles'); for (const [x, z, h] of [[-40.3, -1.2, .3], [-40.05, -1.3, .2], [-40.3, 1.2, .24], [-40.05, 1.3, .34]]) { cyl(P, 'gold', .09, .1, .03, x, top + .015, z, 8); cyl(P, 'cloth', .05, .055, h, x, top + h / 2 + .02, z, 7); ball(P, 'flame', .045, x, top + h + .09, z, 1.7, 0); }
    // chart framed by the door, compass and spyglass on the chest
    yield; as('Star chart'); box(P, 'gold', .05, 1.15, 1.65, -35.29, 17.75, 2.1); box(P, 'house', .06, 1, 1.5, -35.31, 17.75, 2.1); for (const [dy, dz, h, w] of [[.12, -.3, .4, .5], [-.2, .3, .3, .55], [.25, .42, .2, .25]]) box(P, 'book3', .07, h, w, -35.315, 17.75 + dy, 2.1 + dz);
    yield; as('Compass'); { const z = -(halfW(-38.9, 16.4) - .8); cyl(P, 'gold', .12, .12, .07, -38.35, y + .84, z + .1, 10); }
    // bed under the port-side stern window
    yield; as('Bed'); { const x = -43.2, z = 3.6; box(P, 'chDark', 3, .5, 2.3, x, y + .28, z); box(P, 'chAccent', 2.8, .3, 2.1, x + .05, y + .64, z); box(P, 'chLight', .7, .1, 2.14, x + .1, y + .78, z); for (const k of [-.5, .5]) pillow(P, 'cloth', .62, .34, .95, x - 1.08, y + .9, z + k, 0, 0, .14); box(P, 'chTrim', .16, 1.3, 2.4, x - 1.5, y + .8, z); box(P, 'chTrim', .14, .7, 2.4, x + 1.5, y + .5, z); }
    // dressing table and mirror, wardrobe, captain's coat and hat
    yield; as('Dressing table'); { const x = -43.6, z = -3.6; box(P, 'wood', .8, .1, 2, x, y + .8, z); for (const k of [-.85, .85]) box(P, 'chDark', .7, .75, .25, x, y + .38, z + k); const g = new THREE.CylinderGeometry(.55, .55, .06, 16); g.rotateZ(Math.PI / 2); g.translate(x - .2, y + 1.5, z); put(P, 'steel', g); const t = new THREE.TorusGeometry(.57, .06, 5, 16); t.rotateY(Math.PI / 2); t.translate(x - .18, y + 1.5, z); put(P, 'gold', t); for (const k of [-.75, .75]) ball(P, 'lamp', .14, x, y + 1, z + k); cyl(P, 'chAccent', .34, .34, .14, x + .9, y + .5, z, 10); cyl(P, 'chDark', .1, .26, .44, x + .9, y + .22, z, 6); }
    yield; as('Wardrobe'); box(P, 'chTrim', 1.1, 2.6, 1.8, -36, y + 1.3, 4.6); for (const k of [-.05, .05]) box(P, 'gold', .06, .4, .04, -36.58, y + 1.3, 4.6 + k); for (const k of [-.45, .45]) box(P, 'chWall', .04, 2.3, .8, -36.57, y + 1.3, 4.6 + k);
    yield; as('Coat and hat'); { const x = -36.2, z = -3; cyl(P, 'gold', .05, .06, 1.9, x, y + .95, z, 6); cyl(P, 'gold', .3, .35, .06, x, y + .03, z, 8); cyl(P, 'chAccent', .22, .5, 1.1, x, y + 1.05, z, 8); cyl(P, 'gold', .23, .24, .08, x, y + 1.6, z, 8); cyl(P, 'chDark', .5, .5, .05, x, y + 1.9, z, 12); cyl(P, 'chDark', .22, .27, .25, x, y + 2.03, z, 10); cyl(P, 'gold', .28, .28, .06, x, y + 1.95, z, 10); }
    yield; as('Chest and books'); box(P, 'wood', 1.6, .8, .6, -38.9, y + .4, -(halfW(-38.9, 16.4) - .8)); for (let i = 0; i < 7; i++) box(P, ['book1', 'book7', 'book3', 'chLight'][i % 4], .13, .4, .3, -39.5 + i * .16, y + 1, -(halfW(-38.9, 16.4) - .8));
    yield; as('Hanging lamp'); beam(P, 'gold', V(-40, T, 0), V(-40, 18.7, 0), .04, 4); cyl(P, 'gold', .1, .42, .2, -40, 18.75, 0, 8); ball(P, 'lamp', .26, -40, 18.5, 0);
    for (const s of [1, -1]) { const p = side(-39, 18.3, s, .6); ball(P, 'lamp', .15, p.x, p.y, p.z); }
  }
  // the five face-up cards, one mesh each
  const spread = new THREE.Group(); spread.name = 'TarotCards'; CARDS.forEach((n, i) => { const g = new THREE.PlaneGeometry(.27, .376); g.rotateX(-Math.PI / 2); g.rotateY(Math.PI / 2 + [.05, -.03, 0, .03, -.05][i]); g.translate(-39.78 - (i === 2 ? .05 : 0), QUARTER + .05 + .82 + .022, (2 - i) * .325);
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ name: 'card', color: cards[n] ? '#ffffff' : PAINT.chTrim, map: cards[n] || null, roughness: .8, side: THREE.DoubleSide, alphaTest: .5 })); m.name = 'Card_' + n[0].toUpperCase() + n.slice(1); spread.add(m); }); extra.push(spread);
}
