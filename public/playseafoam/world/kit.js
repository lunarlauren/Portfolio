// Small building set for low-poly models. Colours are plain hex; put "glow:" in front of one to make it light up.
import * as THREE from 'three';
import { mergeGeometries, mergeVertices } from './BufferGeometryUtils.js';
import { dress, piece } from './paint.js';
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const dice = s => () => (s = (s * 16807) % 2147483647) / 2147483647;
// sheet: the painting sheet these shapes belong to (see paint.js). as('Tent') names what is built next.
// wind a solid shape outward, so its normals (and the ink outline that follows them) point away from its middle. Returns true if it was turned
function outward(g) { const P = g.attributes.position, I = g.index.array, c = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3(), d = new THREE.Vector3(); for (let i = 0; i < P.count; i++) c.x += P.getX(i), c.y += P.getY(i), c.z += P.getZ(i); c.divideScalar(P.count || 1); let v = 0;
  for (let i = 0; i < I.length; i += 3) { a.fromBufferAttribute(P, I[i]).sub(c); b.fromBufferAttribute(P, I[i + 1]).sub(c); d.fromBufferAttribute(P, I[i + 2]).sub(c); v += a.dot(b.cross(d)); }
  if (v >= 0) return false; for (let i = 0; i < I.length; i += 3) { const t = I[i]; I[i] = I[i + 1]; I[i + 1] = t; } g.index.needsUpdate = true; return true; }
export function kit(sheet) {
  let label = 'Everything else', mode = 'net'; const named = {};
  const bins = { flat: [], glow: [], glass: [] }, Q = new THREE.Quaternion(), M = new THREE.Matrix4(), E = new THREE.Euler();
  const put = (col, g, smooth, brush) => {
    const [kind, hex] = col.includes(':') ? col.split(':') : ['flat', col], c = new THREE.Color(hex);
    if (!smooth && g.index) g = g.toNonIndexed(); if (smooth && !g.index) g = mergeVertices(g); g.deleteAttribute('uv'); if (smooth && outward(g)) g.deleteAttribute('normal'); if (!smooth || !g.attributes.normal) g.computeVertexNormals(); if (g.index) g = g.toNonIndexed();
    // inkW: 1 where the ink outline is drawn (solid shapes), 0 for flat painted marks such as eyes, strand lines and straps, which would leave stray lines
    { const w = new Float32Array(g.attributes.position.count).fill(smooth ? 1 : 0); g.setAttribute('inkW', new THREE.BufferAttribute(w, 1)); }
    const n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { if (brush) { const P = g.attributes.position, q = brush(P.getX(i), P.getY(i), P.getZ(i), c.clone()); a.set([q.r, q.g, q.b], i * 3); } else a.set([c.r, c.g, c.b], i * 3); } g.setAttribute('color', new THREE.BufferAttribute(a, 3)); if (kind === 'flat' && sheet) { const p = piece('#' + c.getHexString(), mode, g); if (brush) p.tint = a; if (globalThis.UVLOG) globalThis.UVLOG.push({ sheet, label, ...p }); (named[label] ||= []).push([p, g]); } else bins[kind].push(g);
  };
  const k = {
    put, as: (l, m = 'net') => { label = l; mode = m; },
    box: (c, w, h, d, x, y, z, ry = 0, rx = 0, rz = 0) => { const g = new THREE.BoxGeometry(w, h, d); g.applyMatrix4(M.compose(V(x, y, z), Q.setFromEuler(E.set(rx, ry, rz)), V(1, 1, 1))); put(c, g); },
    cyl: (c, r0, r1, h, x, y, z, seg = 8) => { const g = new THREE.CylinderGeometry(r0, r1, h, seg); g.translate(x, y, z); put(c, g); },
    ball: (c, r, x, y, z, sx = 1, sy = 1, sz = 1, d = 1, smooth) => { const g = new THREE.IcosahedronGeometry(r, d); g.scale(sx, sy, sz); g.translate(x, y, z); put(c, g, smooth); },
    beam: (c, a, b, r, seg = 5, r2 = r) => { const d = b.clone().sub(a), g = new THREE.CylinderGeometry(r2, r, d.length(), seg); g.applyQuaternion(Q.setFromUnitVectors(V(0, 1, 0), d.normalize())); g.translate((a.x + b.x) / 2, (a.y + b.y) / 2, (a.z + b.z) / 2); put(c, g); },
    path: (c, p, r, seg) => { for (let i = 1; i < p.length; i++) k.beam(c, p[i - 1], p[i], r, seg); },
    tris: (c, a) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); put(c, g); },
    quad: (c, a, b, d, e) => k.tris(c, [a, b, d, a, d, e].flatMap(p => [p.x, p.y, p.z])),
    // finish: one mesh for painted parts, one for glowing parts, one for glass
    done(name, mats) { const G = new THREE.Group(); G.name = name; for (const l in named) { const m = mats.painted?.[sheet] && dress(sheet, l, named[l].map(q => q[0]), mats.painted[sheet]); if (m) { m.name = name + '_' + m.name + '_flat'; m.castShadow = m.receiveShadow = true; G.add(m); } else bins.flat.push(...named[l].map(q => q[1])); delete named[l]; } for (const t in bins) if (bins[t].length) { const m = new THREE.Mesh(mergeGeometries(bins[t]), mats[t]); m.name = name + '_' + t; m.castShadow = m.receiveShadow = t === 'flat'; if (t === 'glass') m.renderOrder = 3; G.add(m); bins[t] = []; } return G; }
  };
  return k;
}
