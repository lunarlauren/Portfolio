// How the cast is drawn: flat colour with one hard shadow step, and one even ink line round the outside.
// The light comes from the camera's upper left, so every character is lit the same way in every room
// (Guilty Gear Xrd gives each character its own light for the same reason). Painted shadows and blush still show underneath.
// Change the look here:
//   SHADE      the colour multiplied into the shadow side. A soft lilac keeps shadows cool, like the 2D art
//   EDGE       where the shadow starts: -1 means almost never, 1 almost everywhere
//   FACE_EDGE  the same for faces, kept low so faces stay clean
//   HAIR_EDGE  the same for hair: a little shadow under each clump and at the back. HAIR_SHADE is its darker shadow colour
//   LIGHT      where the light comes from, seen from the camera: [left/right, up/down, toward the viewer]
import * as THREE from 'three';
export const SHADE = '#cdb2cc', EDGE = .3, FACE_EDGE = -.45, HAIR_EDGE = .05, HAIR_SHADE = '#a088ab', LIGHT = [-.5, .62, .6], INK = [.045, .03, .1];

export function cel(edge = EDGE, shade = SHADE) {
  const m = new THREE.MeshBasicMaterial({ vertexColors: true, side: 2 }), u = { celShade: { value: new THREE.Color(shade) }, celEdge: { value: edge }, celLight: { value: new THREE.Vector3(...LIGHT).normalize() } };
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, u);
    sh.vertexShader = 'varying vec3 vCelN;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n  vCelN = normalize(normalMatrix * normal);');
    sh.fragmentShader = 'uniform vec3 celShade; uniform float celEdge; uniform vec3 celLight; varying vec3 vCelN;\n' + sh.fragmentShader.replace('#include <color_fragment>',
      '#include <color_fragment>\n  { vec3 n = normalize(vCelN) * (gl_FrontFacing ? 1. : -1.); float l = dot(n, celLight), w = max(fwidth(l), .002); diffuseColor.rgb *= mix(celShade, vec3(1.), smoothstep(celEdge - w, celEdge + w, l)); }');
  };
  m.userData.cel = u; return m;
}

// The outline: the model drawn again, pushed out a little and inside out. It follows inkN, normals averaged where pieces meet (see people.js),
// so the line doesn't split at hard edges, and it widens with distance so it looks the same weight near and far. Flat painted marks (inkW 0) get no line.
export function ink() {
  return new THREE.ShaderMaterial({ side: THREE.BackSide,
    vertexShader: 'attribute vec3 inkN; attribute float inkW; void main(){if(inkW<.5){gl_Position=vec4(0.,0.,2.,1.);return;}vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*inkN);p.xyz+=n*(.0026+.00135*min(14.,-p.z));gl_Position=projectionMatrix*p;}',
    fragmentShader: `void main(){gl_FragColor=vec4(${INK.join(',')},1.);}` });
}
