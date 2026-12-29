// Pokrivac preko lika koji lezi: platno koje pada preko tijela i nogu.
import {THREE, V, S, clamp, sum, scene, IGRA} from './jezgro.js';
const NX = 34, NZ = 52, SIR = .98;
const KOSTI = [['spine_03', 'spine_01', .135], ['spine_01', 'pelvis', .172], ['hand_l', 'middle_02_l', .050], ['hand_r', 'middle_02_r', .050], ['pelvis', 'thigh_l', .165], ['pelvis', 'thigh_r', .165], ['thigh_l', 'calf_l', .118], ['thigh_r', 'calf_r', .118], ['calf_l', 'foot_l', .080], ['calf_r', 'foot_r', .080], ['foot_l', 'ball_l', .098], ['foot_r', 'ball_r', .098], ['lowerarm_l', 'hand_l', .062], ['lowerarm_r', 'hand_r', .062]];
/** Nabori se ne mijenjaju, pa se izracunaju jednom. */
const NAB = new Float32Array((NX + 1) * (NZ + 1)); for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) NAB[j * (NX + 1) + i] = .006 * sum(i * .33 + 3, 7) * Math.min(1, j / 6) + .005 * sum(j * .21 + i * .1, 12) + (j < 3 ? .012 * (3 - j) / 3 : 0);
let RED = 0;
export class Pokrivac {
 constructor(boja, tekstura) {
  const g = this.geo = new THREE.PlaneGeometry(1, 1, NX, NZ); const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * 2.2, uv.getY(i) * 3.4);
  this.m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({color: boja, roughness: .95, side: THREE.DoubleSide, map: tekstura || null})); this.m.castShadow = this.m.receiveShadow = true; this.m.frustumCulled = false; this.m.userData.lik = 1; this.m.visible = false; scene.add(this.m); this.h = new Float32Array((NX + 1) * (NZ + 1));
 }
 /** b: visina dusek, k: koliko je navucen (0 do nogu, 1 do grudi). */
 postavi(l, b, k, bol = false) {          // bol: bolnicki krevet je uzi, a na dnu mu stoji slozeno cebe
  this.m.visible = k > .02; this.boja0 ??= this.m.material.color.getHex(); this.m.material.color.setHex(bol ? 0xb9c9d2 : this.boja0); if (!this.m.visible) return; if (IGRA) { const kl = [b, k, l.g.position.x, l.g.position.z].map(x => x.toFixed(3)).join(); this.red ??= RED++ % 6; this.br = (this.br || 0) + 1; if (this.kl == kl && this.br % 12 != this.red * 2) return; this.kl = kl } /* u igri: dok lik mirno spava, platno se osvjezi svaku dvanaestu sliku */ const s = l.g.scale.x, a = l.g.rotation.y, d = V(Math.sin(a), 0, Math.cos(a)), o = V(d.z, 0, -d.x), P = l.gdje('pelvis'), vrh = l.gdje('spine_03').sub(P).dot(d), smj = vrh > 0 ? -1 : 1, nog = 1.10 * s, gore = Math.abs(vrh) * .92, p = this.geo.attributes.position, h = this.h;
  const K = KOSTI.filter(q => l.b[q[0]] && l.b[q[1]]).map(([x, y, r]) => { const A = l.gdje(x), B = l.gdje(y), u = v => [v.x * o.x + v.z * o.z, v.y, v.x * d.x + v.z * d.z]; const R = /spine/.test(x) ? Math.max(r, ...[x, y].map(q => l.dubina(q, 'z', 1, 0, 0, .04) + .008)) : r; return [...u(A), ...u(B), R * s] }), po = P.x * o.x + P.z * o.z, pd = P.x * d.x + P.z * d.z;
  const L0 = -gore + (gore + nog) * (1 - k) * .96, T = (i, j) => [po + (i / NX - .5) * (bol ? .87 : SIR) * (.55 + .45 * Math.min(1, s + .1)), pd + smj * (L0 + (nog - L0) * j / NZ)];
  for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) { const [x, z] = T(i, j), wz = o.z * x + d.z * z; let y = b + .038 + (bol && wz > 1.40 ? .068 * S(wz, 1.40, 1.54) * (1 - S(wz, 1.98, 2.10)) : 0); for (const [ax, ay, az, bx, by, bz, r] of K) { const ex = bx - ax, ez = bz - az, u = clamp(((x - ax) * ex + (z - az) * ez) / (ex * ex + ez * ez + 1e-9)), dd = Math.hypot(x - ax - ex * u, z - az - ez * u), q = .7 * r, f = ay + (by - ay) * u + .014 + (dd < q ? Math.sqrt(r * r - dd * dd) : .714 * r - (dd - q) * 1.15); if (f > y) y = f } h[j * (NX + 1) + i] = y }
  for (let n = 0; n < 3; n++) { const c = h.slice(); for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) { const w = (x, y) => c[clamp(y, 0, NZ) * (NX + 1) + clamp(x, 0, NX)]; h[j * (NX + 1) + i] = Math.max(.4 * w(i, j) + .15 * (w(i - 1, j) + w(i + 1, j) + w(i, j - 1) + w(i, j + 1)), c[j * (NX + 1) + i] - .006) } }
  for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) { const [x, z] = T(i, j), n = j * (NX + 1) + i, ry = Math.min(i, NX - i, NZ - j) / 3, nab = NAB[n]; p.setXYZ(n, o.x * x + d.x * z, h[n] + nab - .055 * Math.max(0, 1 - 3 * ry), o.z * x + d.z * z) }
  p.needsUpdate = true; this.geo.computeVertexNormals();
 }
}
