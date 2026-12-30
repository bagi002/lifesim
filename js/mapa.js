// Prostor za igru: u kojoj je sobi, kuda se moze proci, put oko namjestaja, sta zaklanja kameru. 
import {M} from './motor.js';
import {SV} from './motor.js'; const GRAD = SV.GRAD;
export const VIS = M.vis || 2.6, K = .1, X0 = GRAD ? 128 : -5, Z0 = GRAD ? -9 : -7, NX = GRAD ? 1201 : 1121, NZ = GRAD ? 1310 : 251;
const u = (b, x, z, r = 0) => x > b[0] - r && x < b[2] + r && z > b[1] - r && z < b[3] + r;
export const KUCNE = ['dnevna', 'hodnik', 'kupatilo', 'spavaca', 'koliba'];
/** Soba za tacku. Na pragu ostaje prethodna, da se svjetlo ne mijenja naprijed-nazad. */
export function soba(x, z, prije) {
 for (const n in M.sobe) if (!M.vani[n] && u(M.sobe[n], x, z, .06)) return n; if (prije && !M.vani[prije] && u(M.sobe[prije], x, z, .20)) return prije;
 for (const n in M.vani) if (n != 'dvoriste' && u(M.sobe[n], x, z, .06)) return n; if (x < 24) return 'dvoriste';
 /* daleko od kuce tacka izmedju dva mjesta pripada najblizem, nikad kucnom dvoristu: inace nestane sve oko nje */ let naj = 'dvoriste', nd = 1e9; for (const n in M.vani) { const b = M.sobe[n], d = Math.hypot(Math.max(b[0] - x, 0, x - b[2]), Math.max(b[1] - z, 0, z - b[3])); if (d < nd) { nd = d; naj = n } } return naj;
}
export const vani = s => !!M.vani[s], paket = s => M.paket[s];
// ---- krug (covjek) protiv pravougaonika: sve sto stoji u mjesta.json, i vrata dok su zatvorena
export const ZATVORENA = {};                 // ime vrata -> [x0, z0, x1, z1] dok su zatvorena
for (const n in M.vrata) { const v = M.vrata[n]; ZATVORENA[n] = v.osa == 'z' ? [v.a, v.na, v.b, v.na + v.deb, VIS] : [v.na, v.a, v.na + v.deb, v.b, VIS] }
const OGRADA = [[-9, 17.0, 30, 19], [-9, -9, -4.65, 19], [22.65, -9, 26, 19], [-9, -9, 26, -6.5], [46, 17, 64, 19], [44, 6, 46.9, 19], [62.7, 6, 65, 19], [44, 14.2, 65, 19], [80, 12.35, 105, 19], [80, 4, 82.9, 13], [103, 4, 105, 13],
 /* pored zgrada: bez ovoga se moglo proci iza bakine kuce, bolnice i prodavnice, gdje svijeta nema (307 j) */ [80, 4.2, 86.7, 4.65], [95, 4.2, 105, 4.65], [24, 5.6, 29.8, 6.05], [42.2, 5.6, 46.5, 6.05], [28, 16.9, 46.5, 19], [28, -0.5, 29.8, -0.02], [28, 3.52, 29.8, 4.2], [46, 5.8, 49.8, 6.25], [58.2, 5.8, 65, 6.25]];
if (GRAD) OGRADA.splice(0, OGRADA.length, ...M.ograda);
/** U zgrade ciji je ulaz napravljen moze da se udje: na mjestu vrata u bloku zgrade je prolaz. */ const PROLAZI = [...Object.keys(M.ulazi || {}).map(k => [M.pogled['ulaz_' + k][1], M.zgrade['zgrada_' + k], 1]), ...Object.entries(M.lokali || {}).map(([k, q]) => [q.u, M.zgrade[k], q.pol + .02])];
const saProlazom = b => { const p = PROLAZI.find(([x, [st, a, c]]) => b[0] == a && b[2] == c && (st == 's') == (b[1] < 0)); if (!p) return [b]; const [x, [st], w] = p, r = b.slice(4); return st == 's' ? [[b[0], b[1], x - w, b[3], ...r], [x + w, b[1], b[2], b[3], ...r], [x - w, b[1], x + w, -3, ...r]] : [[b[0], b[1], x - w, b[3], ...r], [x + w, b[1], b[2], b[3], ...r], [x - w, 31, x + w, b[3], ...r]] };
const BLOKOVI = GRAD ? M.ograda.slice(2, 2 + Object.keys(M.zgrade).length).flatMap(saProlazom) : []; if (GRAD) OGRADA.splice(0, OGRADA.length, ...OGRADA.flatMap(saProlazom));
const STALNO = [...M.prepreke, ...M.zidovi, ...OGRADA], CEL = new Map(), VC = 1;
for (const b of STALNO) for (let i = Math.floor((b[0] - .6) / VC); i <= Math.floor((b[2] + .6) / VC); i++) for (let j = Math.floor((b[1] - .6) / VC); j <= Math.floor((b[3] + .6) / VC); j++) { const k = i * 1000 + j; (CEL.get(k) || CEL.set(k, []).get(k)).push(b) }
const prazno = [], DODS = {}; let DOD = prazno; /** Prepreke koje postoje samo nekad (slavski sto, Snesko). ko: cije su. */ export const dodatno = (L, ko = 'sto') => { DODS[ko] = L; const S_ = Object.values(DODS).flat(); DOD = S_.length ? S_ : prazno };
const blizu = (x, z) => { const L = CEL.get(Math.floor(x / VC) * 1000 + Math.floor(z / VC)) || prazno; return DOD.length ? [...L, ...DOD] : L };
/** Pomjeri tacku tako da krug poluprecnika r ni u sta ne ulazi. ljudi: [{x, z, r}]. */
export function guraj(x, z, r = .19, ljudi = [], jos = []) {
 for (let k = 0; k < 4; k++) {
  let m = 0; for (const b of [...blizu(x, z), ...jos]) {
   const px = Math.min(Math.max(x, b[0]), b[2]), pz = Math.min(Math.max(z, b[1]), b[3]); let dx = x - px, dz = z - pz, d = Math.hypot(dx, dz); if (d >= r) continue; m = 1;
   if (d > 1e-5) { x = px + dx / d * r; z = pz + dz / d * r } else { const L = [[x - b[0], -1, 0], [b[2] - x, 1, 0], [z - b[1], 0, -1], [b[3] - z, 0, 1]].sort((p, q) => p[0] - q[0])[0]; x += L[1] * (L[0] + r); z += L[2] * (L[0] + r) }
  }
  for (const q of ljudi) { const R = r + (q.r || .20), dx = x - q.x, dz = z - q.z, d = Math.hypot(dx, dz) || 1e-4; if (d < R) { m = 1; x = q.x + dx / d * R; z = q.z + dz / d * R } }
  if (!m) break;
 } return [x, z];
}
// ---- put (A*) po istoj mrezi
const PUNO = new Uint8Array(NX * NZ), BLIZU = new Uint8Array(NX * NZ), id = (i, j) => i * NZ + j;
{ const kut = (b, r, A) => { for (let i = Math.max(0, Math.ceil((b[0] - r - X0) / K)); i <= Math.min(NX - 1, Math.floor((b[2] + r - X0) / K)); i++) for (let j = Math.max(0, Math.ceil((b[1] - r - Z0) / K)); j <= Math.min(NZ - 1, Math.floor((b[3] + r - Z0) / K)); j++) A[id(i, j)] = 1 };
 for (const b of M.zidovi) { kut(b, .10, PUNO); kut(b, .24, BLIZU) } for (const b of M.prepreke) { kut(b, .10, PUNO); kut(b, .26, BLIZU) } for (const b of OGRADA) kut(b, .1, PUNO); kut([-.25, -.45, 12.85, -.2], 0, PUNO) }
const cel = (x, z) => [Math.min(NX - 1, Math.max(0, Math.round((x - X0) / K))), Math.min(NZ - 1, Math.max(0, Math.round((z - Z0) / K)))];
const G = new Float32Array(NX * NZ), OD = new Int32Array(NX * NZ), PEC = new Uint32Array(NX * NZ); let pec = 0;
export function put(a, b, ljudi = []) {
 pec++; const [ai, aj] = cel(...a), [bi, bj] = cel(...b), A = id(ai, aj), B = id(bi, bj), Lj = ljudi.filter(q => Math.hypot(q.x - b[0], q.z - b[1]) > .3 && Math.hypot(q.x - a[0], q.z - a[1]) > .3);
 const C = (i, j) => { const k = id(i, j); let c = PUNO[k] ? 60 : BLIZU[k] ? 9 : 1; const x = X0 + K * i, z = Z0 + K * j; for (const b of DOD) if (u(b, x, z, .26)) c = Math.max(c, u(b, x, z, .10) ? 60 : 9); for (const q of Lj) if (Math.abs(q.x - x) < .42 && Math.abs(q.z - z) < .42) c += 25; if (Math.abs(i - ai) < 3 && Math.abs(j - aj) < 3 || Math.abs(i - bi) < 3 && Math.abs(j - bj) < 3) c = Math.min(c, 3); return c };
 const Q = [[0, A]], pop = () => { const r = Q[0], z = Q.pop(); if (Q.length) { let i = 0; for (;;) { let m = 2 * i + 1; if (m >= Q.length) break; if (m + 1 < Q.length && Q[m + 1][0] < Q[m][0]) m++; if (Q[m][0] >= z[0]) break; Q[i] = Q[m]; i = m } Q[i] = z } return r }, push = x => { let i = Q.length; Q.push(x); while (i) { const p = (i - 1) >> 1; if (Q[p][0] <= x[0]) break; Q[i] = Q[p]; i = p } Q[i] = x };
 G[A] = 0; PEC[A] = pec; OD[A] = -1; let n = 0; const h = (i, j) => Math.hypot(i - bi, j - bj);
 while (Q.length) { const [f, k] = pop(); if (k == B) break; const i = Math.floor(k / NZ), j = k - i * NZ, g = G[k]; if (f > g + h(i, j) + 1e-3) continue; if (++n > 90000) break; for (let dx = -1; dx <= 1; dx++) for (let dz = -1; dz <= 1; dz++) { if (!dx && !dz) continue; const p = i + dx, q = j + dz; if (p < 0 || q < 0 || p >= NX || q >= NZ) continue; const m = id(p, q), s = g + Math.hypot(dx, dz) * C(p, q); if (PEC[m] != pec || s < G[m] - 1e-4) { PEC[m] = pec; G[m] = s; OD[m] = k; push([s + h(p, q), m]) } } }
 if (PEC[B] != pec) return [a, b]; const L = [B]; while (L[L.length - 1] != A) L.push(OD[L[L.length - 1]]); L.reverse(); const T = L.map(k => [Math.floor(k / NZ), k % NZ]);
 const cisto = (p, q) => { const m = Math.max(1, Math.floor(Math.hypot(p[0] - q[0], p[1] - q[1]) * 2)), ug = T.length < 4 ? Math.max(C(...p), C(...q), 1) : 1; for (let i = 1; i < m; i++) if (C(Math.round(p[0] + (q[0] - p[0]) * i / m), Math.round(p[1] + (q[1] - p[1]) * i / m)) > ug) return false; return true };
 const o = [0]; let i = 0; while (i < T.length - 1) { let j = T.length - 1; while (j > i + 1 && !cisto(T[i], T[j])) j--; o.push(j); i = j } const P = o.map(i => [X0 + K * T[i][0], Z0 + K * T[i][1]]); if (P.length < 2) return [[...a], [...b]]; /* vec stoji tu */ P[0] = [...a]; P[P.length - 1] = [...b]; return P;
}
export const duzina = P => { let d = 0; for (let i = 1; i < P.length; i++) d += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); return d };
export const slobodno = (x, z) => !PUNO[id(...cel(x, z))];
/** Koliko daleko od p u pravcu d (jedinicni) moze kamera, prije nego udari u zid ili visok namjestaj. */
export function zrak(p, d, L, r = .14, jos = []) {
 let naj = L; const S = [...KUT, ...DOD, ...jos]; for (const b of S) {
  let a = 0, c = naj; const lo = [b[0] - r, b[5] ?? -.3, b[1] - r], hi = [b[2] + r, b[4] + (b[4] > 2.3 ? 1 : r * .6), b[3] + r]; let ok = true;
  for (let i = 0; i < 3; i++) { const q = p[i], v = d[i]; if (Math.abs(v) < 1e-7) { if (q < lo[i] || q > hi[i]) { ok = false; break } continue } let t0 = (lo[i] - q) / v, t1 = (hi[i] - q) / v; if (t0 > t1) [t0, t1] = [t1, t0]; a = Math.max(a, t0); c = Math.min(c, t1); if (a > c) { ok = false; break } }
  if (ok && a > 1e-4 && a < naj) naj = a;
 } return naj;
}
const KUT = [...(GRAD ? BLOKOVI.map(b => [...b, 20]).concat(M.zidovi.filter(b => b[1] > 40).map(b => [...b, VIS])) : M.zidovi.map(b => [...b, VIS])), ...M.prepreke, ...Object.values(ZATVORENA).map(b => [...b.slice(0, 4), VIS, 2.02])];          // iznad vrata je zid
