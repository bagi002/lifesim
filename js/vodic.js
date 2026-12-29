// Vodic do zadatka: tacke po podu pokazuju put, a natpis mjesto i koliko je daleko. Koji je zadatak, bira se na T.
import {K, M, pod} from './motor.js'; import * as MP from './mapa.js'; import {ispred} from './zivot.js';
const {THREE} = K, N = 16, G = new THREE.CircleGeometry(.05, 14).rotateX(-Math.PI / 2);
const MAT = new THREE.ShaderMaterial({transparent: true, depthWrite: false, uniforms: {j: {value: 1}}, vertexShader: 'varying float a;void main(){vec4 p=modelViewMatrix*instanceMatrix*vec4(position,1.);a=smoothstep(.9,1.6,-p.z)*(1.-smoothstep(6.,9.,-p.z));gl_Position=projectionMatrix*p;}', fragmentShader: 'uniform float j;varying float a;void main(){gl_FragColor=vec4(vec3(1.,.78,.42)*j,a*.8);}'});
const T = new THREE.InstancedMesh(G, MAT, N), m4 = new THREE.Matrix4(); T.frustumCulled = false; T.visible = false; T.count = 0; K.scene.add(T);
const pin = document.createElement('div'); pin.className = 'pin'; document.getElementById('hud').append(pin);
let cilj = '', put = null, kad = 0, dug = 0; const v = new THREE.Vector3();
export const ugasi = () => { T.visible = false; pin.style.display = 'none'; put = null; cilj = '' };
/** z: {ime, mj} ili null; m: Mama; t: vrijeme igre. */
export function vodi(z, m, t) {
 if (!z || !M.mjesta[z.mj] || MP.paket(M.mjesta[z.mj].soba) != MP.paket(m.soba)) return ugasi(); const [x, zz] = ispred(z.mj), d = Math.hypot(x - m.x, zz - m.z);
 if (cilj != z.mj || t > kad) { if (cilj != z.mj || !put || Math.hypot(put[0][0] - m.x, put[0][1] - m.z) > .5) put = MP.put([m.x, m.z], [x, zz]); cilj = z.mj; kad = t + .6; dug = MP.duzina(put) }
 let n = 0; if (d > 1.3 && put) { let s = 0, i = 1, uk = 0; for (s = .8; n < N && s < dug - .5; s += .5) { let o = s; i = 1; while (i < put.length - 1) { uk = Math.hypot(put[i][0] - put[i - 1][0], put[i][1] - put[i - 1][1]); if (o <= uk) break; o -= uk; i++ } uk = Math.hypot(put[i][0] - put[i - 1][0], put[i][1] - put[i - 1][1]) || 1; const k = Math.min(1, o / uk), px = put[i - 1][0] + (put[i][0] - put[i - 1][0]) * k, pz = put[i - 1][1] + (put[i][1] - put[i - 1][1]) * k; T.setMatrixAt(n++, m4.makeTranslation(px, pod(px, pz) + .015, pz)) } }
 T.count = n; T.visible = n > 0; T.instanceMatrix.needsUpdate = true; MAT.uniforms.j.value = .75 / Math.max(.05, K.post.exp.value);
 v.set(x, pod(x, zz) + (d < 1.3 ? 1.75 : 1.2), zz).project(K.cam); const iza = v.z > 1, w = Math.min(innerWidth, innerHeight * 16 / 9), h = w * 9 / 16; let a = iza ? -v.x : v.x, b = iza ? -1 : v.y; const van = iza || Math.abs(a) > .62 || Math.abs(b) > .7; if (van) { const k = Math.max(Math.abs(a) / .62, Math.abs(b) / .7, 1e-3); a /= k; b /= k } if (a > .1 && b < .3 && document.querySelector('.akcije div')) b = .3; /* da ne prekrije radnje */
 pin.style.display = 'block'; pin.style.transform = `translate(${(innerWidth / 2 + a * w / 2).toFixed(0)}px,${(innerHeight / 2 - b * h / 2).toFixed(0)}px) translate(-50%,-50%)`; const st = van ? (Math.abs(a) > .6 ? (a > 0 ? '▶' : '◀') : b > 0 ? '▲' : '▼') : '●', tx = d < 1.3 ? `<b>${z.ime}</b> tu si` : `${st} <b>${z.ime}</b> ${Math.round(dug)} m`; if (pin._t != tx) pin.innerHTML = pin._t = tx;
}
