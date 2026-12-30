// The crew cabins below deck, the passages between them, and the crew passage.
import * as THREE from 'three';
import { V, lerp, halfW } from '../ship-kit.js';
// The yields are breathing points: the game can build this room a little at a time while Alex walks.
export default function* build(T) {
  const { as, put, quads, box, pillow, cyl, ball, beam, path, floor, wall, DOWN } = T;
  // below-deck cabins, two storeys, fore and aft of the dining hall
  as('Floors and walls', 'view'); for (const [a, b] of [[-40, -18.3], [16.3, 38]]) { for (const y of [1, 4.05]) { floor('Cabins', ['deckB', 'deckA'], a, b, y, { inset: .2 }); const n = 5; for (let i = 0; i < n; i++) { const x0 = lerp(a, b, i / n), x1 = lerp(a, b, (i + 1) / n), xm = (x0 + x1) / 2; for (const s of [1, -1]) { const w = Math.min(halfW(x0, y), halfW(x1, y)) - .4; if (w < 2.6 || (y === 1 && a > 0 && i < 2)) continue; // the kitchen takes two bays
        const home = y > 4 && a > 0 && i === 1 && s > 0; // Alex and Jack's room is furnished further down
        const wl = halfW(x0, y + .1) - .3; if (i) quads('Cabins', 'cabin', [[V(x0, y, s * 1), V(x0, y, s * wl), V(x0, y + 2.9, s * (halfW(x0, y + 2.9) - .2)), V(x0, y + 2.9, s * 1)]]);
        quads('Corridors', 'cabin', [[V(x0, y, s), V(xm - .5, y, s), V(xm - .5, y + 2.9, s), V(x0, y + 2.9, s)], [V(xm + .5, y, s), V(x1, y, s), V(x1, y + 2.9, s), V(xm + .5, y + 2.9, s)], [V(xm - .5, y + 2.1, s), V(xm + .5, y + 2.1, s), V(xm + .5, y + 2.9, s), V(xm - .5, y + 2.9, s)]]);
        if (home) continue;
        as('Bunks and lockers'); box('Cabins', 'bunk', 2, .5, 1.1, xm - .4, y + .35, s * (w - .7)); pillow('Cabins', 'cloth', .5, .24, .82, xm - 1.1, y + .67, s * (w - .7)); box('Cabins', 'wood', .9, .8, .5, xm + 1.35, y + .4, s * (w - .4)); ball('Cabins', 'lamp', .14, xm + 1.35, y + .95, s * (w - .4)); as('Floors and walls', 'view'); } } } floor('Cabins', ['cabin', 'cabin'], a, b, 6.9, { inset: .2, holes: [DOWN] }); }
  { // the passage between the crew cabins: doors, lamps, a runner
    yield; as('Carpet runner'); const P = 'Hallway', y = 4.05; box(P, 'rug', 21.4, .03, 1, 27.1, y + .02, 0); for (const z of [-.46, .46]) box(P, 'gold', 21.4, .035, .04, 27.1, y + .02, z);
    yield; as('Cabin doors'); for (let i = 0; i < 5; i++) { const xm = lerp(16.3, 38, (i + .5) / 5), x0 = lerp(16.3, 38, i / 5); for (const s of [1, -1]) { const mine = i === 1 && s > 0; box(P, mine ? 'dinTrim' : 'castleA', .96, 2.08, .07, xm, y + 1.05, s * 1.03); for (const h of [.55, 1.5]) box(P, mine ? 'dinWall' : 'castleB', .66, .7, .09, xm, y + h, s * 1.03); ball(P, 'gold', .05, xm + .36, y + 1.02, s * .97, 1, 0); path(P, 'gold', [V(xm - .52, y, s * .98), V(xm - .52, y + 2.12, s * .98), V(xm + .52, y + 2.12, s * .98), V(xm + .52, y, s * .98)], .045, 4); box(P, 'gold', .2, .12, .03, xm, y + 1.75, s * .97); if (i < 5) { ball(P, 'lamp', .11, xm - 1.5, y + 1.95, s * .86, 1, 1); cyl(P, 'gold', .08, .02, .14, xm - 1.5, y + 1.8, s * .86, 5); } }
      as('Walls', 'view'); for (const s of [1, -1]) quads(P, 'cabin', [[V(x0, y, s * .995), V(xm - .5, y, s * .995), V(xm - .5, y + 2.9, s * .995), V(x0, y + 2.9, s * .995)], [V(xm + .5, y, s * .995), V(x0 + 4.34, y, s * .995), V(x0 + 4.34, y + 2.9, s * .995), V(xm + .5, y + 2.9, s * .995)], [V(xm - .5, y + 2.1, s * .995), V(xm + .5, y + 2.1, s * .995), V(xm + .5, y + 2.9, s * .995), V(xm - .5, y + 2.9, s * .995)]]);
      as('Beams and panelling'); if (i) for (const s of [1, -1]) box(P, 'chTrim', .12, 2.8, .08, x0, y + 1.4, s * .97); if (i) box(P, 'chTrim', .16, .16, 2, x0 + 2, y + 2.78, 0); }
    for (const s of [1, -1]) { box(P, 'chTrim', 21.6, .07, .05, 27.15, y + .9, s * .98); box(P, 'chDark', 21.6, .12, .05, 27.15, y + .06, s * .98); }
    yield; as('End wall and clock'); box(P, 'cabin', .08, 2.9, 2, 16.32, y + 1.45, 0); box(P, 'wood', .1, 2.1, 1.1, 16.38, y + 1.05, 0); path(P, 'gold', [V(16.44, y, -.6), V(16.44, y + 2.15, -.6), V(16.44, y + 2.15, .6), V(16.44, y, .6)], .05, 4); box(P, 'cabin', .08, 2.9, 2, 37.95, y + 1.45, 0);
    const pl = new THREE.TorusGeometry(.42, .07, 5, 14); pl.rotateY(Math.PI / 2); pl.translate(37.88, y + 1.6, 0); put(P, 'gold', pl); const pd = new THREE.CircleGeometry(.4, 14); pd.rotateY(-Math.PI / 2); pd.translate(37.89, y + 1.6, 0); put(P, 'house', pd); beam(P, 'night', V(37.86, y + 1.6, 0), V(37.86, y + 1.88, 0), .02, 4); beam(P, 'night', V(37.86, y + 1.6, 0), V(37.86, y + 1.68, .17), .025, 4); } // a clock at the end
  as('Walls', 'view'); wall('Cabins', 'cabin', 38, 1, 6.9, { inset: .2 }); wall('Cabins', 'cabin', -40.05, 1, 6.9, { inset: .2 });
}
