// Alex and Jack's room.
import * as THREE from 'three';
import { V, lerp, halfW } from '../ship-kit.js';
// The yields are breathing points: the game can build this room a little at a time while Alex walks.
export default function* build(T) {
  const { as, named, put, box, pillow, cyl, ball, path, wall } = T;
  { // Alex and Jack's room
    yield; as('Rug'); const P = 'CrewQuarters', y = 4.07, a = 20.64, b = 24.98, w = x => halfW(x, 4.1) - .35;
    box(P, 'chTrim', 2.6, .03, 2.6, 22.7, y + .01, 3.3); box(P, 'pink', 2.3, .034, 2.3, 22.7, y + .012, 3.3); box(P, 'chTrim', 2.1, .038, 2.1, 22.7, y + .014, 3.3);
    const bed = named('Beds', (x, z, c1, c2) => { box(P, 'wood', 1.05, .3, 2.2, x, y + .25, z); box(P, c1, .98, .22, 2.1, x, y + .5, z); box(P, c2, 1, .06, 1.4, x, y + .62, z - .34); pillow(P, 'cloth', .78, .27, .5, x, y + .7, z + .76, 0, .12); for (const k of [-1.08, 1.08]) box(P, 'wood', 1.05, .9, .08, x, y + .45, z + k); });
    bed(a + .7, 4.6, 'book3', 'book2'); bed(b - .7, 4.6, 'iron', 'bunk');
    // Alex's side: desk, sketches on the wall, luggage
    yield; as('Alexs desk'); box(P, 'wood', 1, .07, .7, a + .62, y + .78, 2); for (const k of [-.4, .4]) box(P, 'wood', .07, .78, .6, a + .62 + k, y + .39, 2); box(P, 'house', .32, .03, .4, a + .6, y + .83, 2, .2); box(P, 'tomato', .05, .05, .25, a + .9, y + .84, 2, .6); cyl(P, 'gold', .03, .1, .3, a + .3, y + .96, 1.85, 6); cyl(P, 'lamp', .08, .18, .18, a + .3, y + 1.18, 1.85, 7);
    yield; as('Alexs sketches'); [[.6, 1.7, 'book3'], [1.15, 1.95, 'pink'], [1.7, 1.6, 'butter'], [2.2, 2, 'book1']].forEach(([dz, h, c], i) => { box(P, 'house', .02, .42, .34, a + .1, y + h, 2.5 + dz, 0, i % 2 ? .06 : -.05); box(P, c, .025, .18, .16, a + .11, y + h, 2.5 + dz); });
    yield; as('Alexs suitcase'); box(P, 'cushion', .55, .7, .3, a + .5, y + .38, 2.9, .3); box(P, 'gold', .3, .05, .05, a + .5, y + .78, 2.9, .3);
    // Jack's side: screen and game console, posters, boots
    yield; as('Jacks TV and poster'); box(P, 'iron', .6, .5, 1.3, b - .45, y + .25, 2.2); box(P, 'night', .08, .62, 1, b - .5, y + .85, 2.2); box(P, 'book3', .02, .5, .86, b - .55, y + .86, 2.2); box(P, 'steel', .3, .08, .3, b - .85, y + .06, 2.2); box(P, 'iron', .22, .05, .12, b - 1.25, y + .05, 2.5, .5); box(P, 'night', .02, .9, .6, b - .1, y + 1.75, 3.3); { const g = new THREE.IcosahedronGeometry(.17, 1); g.scale(.12, 1.35, 1); g.translate(b - .12, y + 1.78, 3.3); put(P, 'cloth', g); for (const k of [-.06, .06]) box(P, 'night', .03, .09, .05, b - .145, y + 1.8, 3.3 + k, 0, k > 0 ? .4 : -.4); }
    yield; as('Jacks boots'); for (const k of [0, .2]) box(P, 'night', .3, .22, .12, b - 1.4, y + .12, 5.2 + k);
    // string of lights, and the port over the beds
    yield; as('String lights'); const pts = []; for (let i = 0; i <= 8; i++) pts.push(V(lerp(a + .1, b - .1, i / 8), y + 2.55 - Math.sin(i / 8 * Math.PI) * .25, 5.4)); path(P, 'rope', pts, .012, 3); pts.slice(1, -1).forEach((p, i) => ball(P, ['lamp', 'pink', 'book3'][i % 3], .06, p.x, p.y - .07, p.z, 1, 0));
    yield; as('Beam'); box(P, 'chTrim', 4.3, .1, .1, 22.8, y + 2.75, 1.1); }
}
