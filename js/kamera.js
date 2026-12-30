// Kamera iza Mame: prati je, izmice se ispred zidova i ne ulazi u namjestaj.
import {K, SV, M, pod, PRESJEK} from './motor.js'; import {VR_} from './zivot.js';
import * as MP from './mapa.js';
const {THREE, V, S, mix, clamp, PI} = K, D2 = 2 * PI, ug = (a, b) => { let d = (b - a) % D2; if (d > PI) d -= D2; if (d < -PI) d += D2; return d };
const vrati = g => { if (g._skr) { g.visible = true; g._skr = 0 } };
/** U kuci je kamera uvijek jednako daleko od Mame. Zid koji bi joj smetao se ne crta (PRESJEK), pa se ne primice i ne odmice stalno. U malim sobama se i ne okrece sama. */
const DALJINA = {kupatilo: 1.6, hodnik: 1.9, koliba: 1.8, spavaca: 2.1, dnevna: 2.15}, USKO = {kupatilo: 1, hodnik: 1, koliba: 1};
/** Ravni koje odsijecaju ono iza zida gdje je kamera, i ono sto je tik iza Mame (ormar, tus). */
function presjek(so, p, h, sm) {
 const b = M.sobe[so], L = [], C = [], e = .07, D = 24, y = pod(h.x, h.z), v = MP.VIS, R = (n, x, z) => L.push(new THREE.Plane().setFromNormalAndCoplanarPoint(n, V(x, 0, z))), kx = p.x < b[0] + e ? 0 : p.x > b[2] - e ? 2 : null, kz = p.z < b[1] + e ? 1 : p.z > b[3] - e ? 3 : null;
 const n = V(sm.x, 0, sm.z).normalize();
 const dodaj = (osa, k) => { const s = k < 2 ? -1 : 1, g = b[k], [q0, q1] = osa == 'x' ? [1, 3] : [0, 2], dr = osa == 'x' ? kz : kx, sr = (b[q0] + b[q1]) / 2, dno = b[k < 2 ? k + 2 : k - 2], [a, o, H, O] = osa == 'x' ? [n.x, n.z, h.x, h.z] : [n.z, n.x, h.z, h.x]; // sa strane, odozgo i odozdo
  /* ravan iza Mame sijece i bocni zid, pa crno mora da pocne tamo gdje je zid odsjecen, a ne tek na uglu sobe */ const od = q => { const c = Math.abs(a) < .05 ? g : H + (-.48 - o * (b[q] - O)) / a; return Math.min(Math.max(c, Math.min(g, dno)), Math.max(g, dno)) + s * D / 2 };
  for (const q of [q0, q1]) if (q !== dr) C.push(osa == 'x' ? {p: [od(q), y + v / 2, b[q]], r: [0, 0, 0], s: [D, v + 4]} : {p: [b[q], y + v / 2, od(q)], r: [0, PI / 2, 0], s: [D, v + 4]}); for (const w of [-.03, v + .03]) C.push({p: osa == 'x' ? [dno + s * D / 2, y + w, sr] : [sr, y + w, dno + s * D / 2], r: [PI / 2, 0, 0], s: osa == 'x' ? [D, 2 * D] : [2 * D, D]}) };
 if (kx != null) { R(V(kx ? -1 : 1, 0, 0), kx ? Math.max(b[2] - .035, h.x + .15) : Math.min(b[0] + .035, h.x - .15), 0); dodaj('x', kx) } if (kz != null) { R(V(0, 0, kz == 3 ? -1 : 1), 0, kz == 3 ? Math.max(b[3] - .035, h.z + .15) : Math.min(b[1] + .035, h.z - .15)); dodaj('z', kz) }
 L.push(new THREE.Plane().setFromNormalAndCoplanarPoint(n, V(h.x, 0, h.z).addScaledVector(n, -.48))); PRESJEK.C = C; return L;
}
/** Otvoreno krilo vrata koje bi zaklonilo Mamu se ne crta. */
function krila(p, c, PK) {
 const pr = (a, b, q, w) => { const o = (u, v, e) => (v[0] - u[0]) * (e[1] - u[1]) - (v[1] - u[1]) * (e[0] - u[0]); return o(a, b, q) * o(a, b, w) < 0 && o(q, w, a) * o(q, w, b) < 0 };
 for (const n in VR_) { const g = SV.dio['vrata_' + n]; if (!g) continue; const v = M.vrata[n], k = VR_[n].k * 1.5; if (MP.paket(v.sobe[0]) != PK) { g._skr = 0; continue } /* vrata bolnice, prodavnice i bake se ne diraju, inace lebde iza dvorista */ if (k < .02) { vrati(g); continue } const L = v.b - v.a + .06, h = v.sarka == 'a' ? v.a : v.b, d = v.sarka == 'a' ? 1 : -1, s = v.na + v.deb / 2, H = v.osa == 'x' ? [s, h] : [h, s], T = v.osa == 'x' ? [s + v.ka * L * Math.sin(k), h + d * L * Math.cos(k)] : [h + d * L * Math.cos(k), s + v.ka * L * Math.sin(k)];
  const x = T[0] - H[0], z = T[1] - H[1], u = clamp(((p.x - H[0]) * x + (p.z - H[1]) * z) / (x * x + z * z)), bl = Math.hypot(p.x - H[0] - x * u, p.z - H[1] - z * u) < .22; if (bl || pr([p.x, p.z], [c.x, c.z], H, T)) { if (g.visible) { g.visible = false; g._skr = 1 } } else vrati(g) }
}
export const svaKrila = PK => { for (const n in VR_) { const g = SV.dio['vrata_' + n]; if (g && MP.paket(M.vrata[n].sobe[0]) == PK) vrati(g) } };
export class Kamera {
 constructor() { Object.assign(this, {yaw: 0, nag: .16, d: 2, zd: 2, rame: .28, c: null, mir: 9, fov: 58, osjet: 1}) }
 iza(ry) { this.yaw = ry; this.nag = .14; this.c = null; this.mir = 9 }
 mis(dx, dy) { this.yaw -= dx * .0024 * this.osjet; this.nag = clamp(this.nag + dy * .0019 * this.osjet, -.45, 1.05); this.mir = 0 }
 /** h: Hodac, vrata: zatvorena vrata kao kutije */
 prati(h, l, dt, vrata) {
  this.mir += dt; const so = SV.GRAD ? h.soba || 'ulica' : MP.soba(h.x, h.z, this.so), uz = USKO[so]; this.so = so; if (!uz && this.mir > 1.1 && h.v > .25) { const r = ug(this.yaw, h.ry); if (Math.abs(r) < 1.9) this.yaw += r * Math.min(1, dt * 1.35 * clamp(h.v / 1.2) * S(this.mir, 1.1, 2.2)); this.nag += (.16 - this.nag) * Math.min(1, dt * .8) }
  const m = l.g.scale.x, vani = SV.GRAD ? MP.vani(so) : MP.vani(MP.soba(h.x, h.z)), y = pod(h.x, h.z), z = V(h.x, y + (1.30 - (h.nisko || 0)) * m, h.z); if (!this.c || this.c.distanceTo(z) > 1.5) this.c = z.clone(); else { const k = 1 - Math.exp(-dt * 14), ky = 1 - Math.exp(-dt * 6); this.c.x += (z.x - this.c.x) * k; this.c.z += (z.z - this.c.z) * k; this.c.y += (z.y - this.c.y) * ky }
  const si = Math.sin(this.yaw), co = Math.cos(this.yaw), cn = Math.cos(this.nag), sn = Math.sin(this.nag), des = V(-co, 0, si), P = this.c.clone(), dalj = DALJINA[so], o = V(-si * cn, sn, -co * cn);
  if (dalj) { this.zd += (dalj - this.zd) * Math.min(1, dt * 2.5); this.d = this.zd; this.rame += ((uz ? .14 : .26) - this.rame) * (1 - Math.exp(-dt * 4)); P.addScaledVector(des, this.rame) }
  else { const rame = MP.zrak([P.x, P.y, P.z], [des.x, 0, des.z], .34, .16, vrata) - .02; this.rame += (Math.max(0, Math.min(.28, rame)) - this.rame) * (1 - Math.exp(-dt * 5)); P.addScaledVector(des, Math.min(this.rame, Math.max(0, rame)));
   this.zd += ((vani ? 3.0 : 2.15) - this.zd) * Math.min(1, dt * 2.5); const s = MP.zrak([P.x, P.y, P.z], [o.x, o.y, o.z], this.zd, .15, vrata); this.d = s < this.d ? Math.max(s, this.d - Math.max(.02, (this.d - s) * Math.min(1, dt * 22))) : this.d + (s - this.d) * (1 - Math.exp(-dt * 3.2)); this.d = Math.min(this.d, s + .10) }
  const p = P.clone().addScaledVector(o, this.d); p.y = clamp(p.y, y + .12, vani ? 9 : h.x > 120 ? y + 2.38 : MP.VIS - .12); const c = P.clone().addScaledVector(o, -2); K.kamera(p, c, this.fov, Math.max(.6, this.d)); K.post.ap.value = 0; const sm = V(-o.x, 0, -o.z), zak = dalj && MP.zrak([P.x, P.y, P.z], [o.x, o.y, o.z], this.d, .1, vrata) < this.d - .02; PRESJEK.L = zak ? presjek(so, p, h, sm) : null;
  krila(p, this.c, MP.paket(so)); return this.d;
 }
}
