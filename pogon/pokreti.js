// Snimljeni pokreti pravih ljudi: citanje, ponavljanje bez trzaja, mijesanje i dodavanje na drugu pozu.
import {THREE, V, S, mix, json, clamp} from './jezgro.js';
const P = await json('/w/pokreti/pokreti.json'), D = new Float32Array(await (async () => { const b = new Uint16Array(await (await fetch('/w/pokreti/pokreti.bin')).arrayBuffer()), o = new Float32Array(b.length); for (let i = 0; i < b.length; i++) o[i] = THREE.DataUtils.fromHalfFloat(b[i]); return o })());
export const KOSTI = P.kosti, FPS = P.fps, SNIMCI = P.snimci; const N = 3 + KOSTI.length * 4;
export const TRUP = ['spine_01', 'spine_02', 'spine_03', 'neck_01', 'head', 'clavicle_l', 'clavicle_r'], NOGE = ['thigh_l', 'calf_l', 'foot_l', 'thigh_r', 'calf_r', 'foot_r'], RUKE = ['upperarm_l', 'lowerarm_l', 'hand_l', 'upperarm_r', 'lowerarm_r', 'hand_r'];
const Qt = () => new THREE.Quaternion();
export const trajanje = ime => SNIMCI[ime].kadrova / FPS;
function kadar(ime, f, out) {
 const c = SNIMCI[ime]; f = clamp(f, 0, c.kadrova - 1); const i = Math.floor(f), j = Math.min(i + 1, c.kadrova - 1), k = f - i, a = (c.od + i) * N, b = (c.od + j) * N;
 out.p.set(mix(D[a], D[b], k), mix(D[a + 1], D[b + 1], k), mix(D[a + 2], D[b + 2], k));
 KOSTI.forEach((n, m) => { const q = 3 + m * 4, u = out.q[n]; u.set(D[a + q], D[a + q + 1], D[a + q + 2], D[a + q + 3]); if (k > 0) u.slerp(tmp.set(D[b + q], D[b + q + 1], D[b + q + 2], D[b + q + 3]), k) }); return out;
}
const tmp = Qt();
export const nova = () => ({p: V(), q: Object.fromEntries(KOSTI.map(n => [n, Qt()]))});
/** Snimak u sekundi t. nacin: 'jednom' stane na kraju, 'krug' se vrati (naprijed-nazad), 'petlja' pretopi kraj u pocetak. */
export function snimak(ime, t, nacin = 'jednom', o = {}) {
 const c = SNIMCI[ime], od = (o.od || 0) * FPS, d = (o.do ? o.do * FPS : c.kadrova - 1) - od, out = nova(); let f = t * FPS * (o.brzina || 1);
 if (nacin == 'jednom') return kadar(ime, od + clamp(f, 0, d), out);
 if (nacin == 'krug') { f = ((f % (2 * d)) + 2 * d) % (2 * d); if (f > d) f = 2 * d - f; return kadar(ime, od + f, out) }
 const pr = Math.min(o.pretop || 12, d / 3), T = d - pr; f = ((f % T) + T) % T; kadar(ime, od + f, out);
 if (f < pr) { const b = kadar(ime, od + T + f, nova()); pomijesaj(b, out, S(f, 0, pr)); return b } return out;
}
/** a postaje mjesavina: k=0 ostaje a, k=1 je b. */
export function pomijesaj(a, b, k, kosti = KOSTI) { if (k <= 0) return a; if (kosti === KOSTI) a.p.lerp(b.p, k); for (const n of kosti) a.q[n].slerp(b.q[n], k); return a }
const PROSJEK = {};
export function prosjek(ime, od = 0, doo = null) {
 const kl = ime + od + doo; if (PROSJEK[kl]) return PROSJEK[kl]; const c = SNIMCI[ime], o = nova(), t = nova(), a = Math.floor(od * FPS), b = doo ? Math.floor(doo * FPS) : c.kadrova - 1, z = Object.fromEntries(KOSTI.map(n => [n, [0, 0, 0, 0]])); let m = 0; o.p.set(0, 0, 0); let prvi = null;
 for (let f = a; f <= b; f += 3) { kadar(ime, f, t); prvi ??= Object.fromEntries(KOSTI.map(n => [n, t.q[n].clone()])); o.p.add(t.p); m++; for (const n of KOSTI) { const q = t.q[n], s = q.dot(prvi[n]) < 0 ? -1 : 1; z[n][0] += s * q.x; z[n][1] += s * q.y; z[n][2] += s * q.z; z[n][3] += s * q.w } }
 o.p.multiplyScalar(1 / m); for (const n of KOSTI) o.q[n].set(...z[n]).normalize(); return PROSJEK[kl] = o;
}
/** Dodaje samo ono sto se na snimku mijenja (jecaj, disanje, trzaj), preko bilo koje poze. */
export function naslojiti(poza, ime, t, k, kosti = TRUP, nacin = 'petlja', o = {}) {
 if (k <= 0) return; const s = snimak(ime, t, nacin, o), m = prosjek(ime, o.od || 0, o.do), I = Qt();
 for (const n of kosti) { const d = m.q[n].clone().invert().multiply(s.q[n]); poza.q[n].multiply(I.identity().slerp(d, k)) }
 return s.p.sub(m.p).multiplyScalar(k);
}
/** Upisuje pozu u kosti lika. Polozaj kukova se vraca u metrima lika. */
export function upisi(l, poza, kosti = KOSTI) { for (const n of kosti) l.b[n].quaternion.copy(poza.q[n]) }
